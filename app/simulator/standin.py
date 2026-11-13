
import time
import threading
import random
import uuid
from collections import deque


class StandInRateLimitError(Exception):
    def __init__(
        self,
        message,
        headers=None,
        daily_budget_exhausted=False,
    ):
        super().__init__(message)
        self.status_code = 429
        self.headers = headers or {}
        self.daily_budget_exhausted = daily_budget_exhausted


class StandInService:
    def __init__(
        self,
        base_latency_ms=500,
        failure_rate=0.0,
        rpm_limit=60,
        tpm_limit=8000,
        daily_token_limit=None,
        slowdown_per_request_ms=100,
        random_seed=42,
    ):
        self.base_latency_ms = base_latency_ms
        self.failure_rate = failure_rate
        self.rpm_limit = rpm_limit
        self.tpm_limit = tpm_limit
        self.daily_token_limit = daily_token_limit
        self.slowdown_per_request_ms = slowdown_per_request_ms

        self.lock = threading.Lock()
        self.request_history = deque()
        self.token_history = deque()
        self.daily_token_history = deque()

        self.total_requests = 0
        self.total_tokens = 0
        self.random = random.Random(random_seed)

    @staticmethod
    def estimate_tokens(messages):
        text = " ".join(
            str(message.get("content", ""))
            for message in messages
        )
        return max(1, len(text) // 4)

    def _clean_history(self, now):
        cutoff_minute = now - 60
        cutoff_day = now - 86400

        while (
            self.request_history
            and self.request_history[0] < cutoff_minute
        ):
            self.request_history.popleft()

        while (
            self.token_history
            and self.token_history[0][0] < cutoff_minute
        ):
            self.token_history.popleft()

        while (
            self.daily_token_history
            and self.daily_token_history[0][0] < cutoff_day
        ):
            self.daily_token_history.popleft()

    def generate(self, messages, **kwargs):
        now = time.monotonic()

        tokens_in = self.estimate_tokens(messages)
        tokens_out = min(
            max(1, int(kwargs.get("max_completion_tokens", 150))),
            150,
        )
        requested_tokens = tokens_in + tokens_out

        with self.lock:
            self._clean_history(now)

            used_tokens = sum(
                tokens for _, tokens in self.token_history
            )

            daily_used = sum(
                tokens for _, tokens in self.daily_token_history
            )

            # Daily budget check: this is a hard stop.
            if (
                self.daily_token_limit is not None
                and daily_used + requested_tokens
                > self.daily_token_limit
            ):
                raise StandInRateLimitError(
                    "Stand-in daily token budget exhausted.",
                    {
                        "x-ratelimit-limit-tokens-daily": str(
                            self.daily_token_limit
                        ),
                        "x-ratelimit-remaining-tokens-daily": str(
                            max(
                                0,
                                self.daily_token_limit - daily_used,
                            )
                        ),
                    },
                    daily_budget_exhausted=True,
                )

            # Requests-per-minute check.
            if len(self.request_history) >= self.rpm_limit:
                raise StandInRateLimitError(
                    "Stand-in request-per-minute limit reached.",
                    {
                        "x-ratelimit-limit-requests": str(
                            self.rpm_limit
                        ),
                        "retry-after": "5",
                    },
                )

            # Tokens-per-minute check.
            if used_tokens + requested_tokens > self.tpm_limit:
                raise StandInRateLimitError(
                    "Stand-in token-per-minute limit reached.",
                    {
                        "x-ratelimit-limit-tokens": str(
                            self.tpm_limit
                        ),
                        "x-ratelimit-remaining-tokens": str(
                            max(0, self.tpm_limit - used_tokens)
                        ),
                        "retry-after": "5",
                    },
                )

            self.request_history.append(now)
            self.token_history.append(
                (now, requested_tokens)
            )
            self.daily_token_history.append(
                (now, requested_tokens)
            )

            self.total_requests += 1
            active_load = len(self.request_history)

            # Configured random failure.
            if self.random.random() < self.failure_rate:
                raise RuntimeError(
                    "Simulated stand-in service failure."
                )

        # Load-dependent latency.
        latency_ms = (
            self.base_latency_ms
            + max(0, active_load - 1)
            * self.slowdown_per_request_ms
        )

        time.sleep(latency_ms / 1000)

        with self.lock:
            self.total_tokens += requested_tokens

            used_tokens = sum(
                tokens for _, tokens in self.token_history
            )
            daily_used = sum(
                tokens for _, tokens in self.daily_token_history
            )

            remaining_requests = max(
                0,
                self.rpm_limit - len(self.request_history),
            )

        headers = {
            "x-ratelimit-limit-requests": str(self.rpm_limit),
            "x-ratelimit-limit-tokens": str(self.tpm_limit),
            "x-ratelimit-remaining-requests": str(
                remaining_requests
            ),
            "x-ratelimit-remaining-tokens": str(
                max(0, self.tpm_limit - used_tokens)
            ),
        }

        if self.daily_token_limit is not None:
            headers["x-ratelimit-limit-tokens-daily"] = str(
                self.daily_token_limit
            )
            headers["x-ratelimit-remaining-tokens-daily"] = str(
                max(0, self.daily_token_limit - daily_used)
            )

        return {
            "answer": (
                "This is a simulated response from the "
                "Relay stand-in model service."
            ),
            "total_ms": latency_ms,
            "tokens_in": tokens_in,
            "tokens_out": tokens_out,
            "model": "relay-standin-v1",
            "request_id": str(uuid.uuid4()),
            "finish_reason": "stop",
            "rate_limits": headers,
            "status_code": 200,
        }

    def snapshot(self):
        with self.lock:
            now = time.monotonic()
            self._clean_history(now)

            return {
                "requests_last_minute": len(
                    self.request_history
                ),
                "total_requests": self.total_requests,
                "total_tokens": self.total_tokens,
                "tokens_last_minute": sum(
                    tokens for _, tokens in self.token_history
                ),
                "tokens_last_24_hours": sum(
                    tokens
                    for _, tokens in self.daily_token_history
                ),
                "rpm_limit": self.rpm_limit,
                "tpm_limit": self.tpm_limit,
                "daily_token_limit": self.daily_token_limit,
            }
