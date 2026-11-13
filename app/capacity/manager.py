
import threading
import time
from collections import deque
from typing import Any


class CapacityManager:
    """
    Lightweight, process-local capacity manager.

    Provider rate-limit responses take precedence over local estimates.
    Local counters are advisory, not authoritative.
    """

    def __init__(
        self,
        service,
        max_concurrent: int = 2,
        local_tpm_limit: int = 6500,
        local_rpm_limit: int = 50,
    ):
        self.service = service
        self.local_tpm_limit = local_tpm_limit
        self.local_rpm_limit = local_rpm_limit

        self.semaphore = threading.BoundedSemaphore(max_concurrent)
        self.lock = threading.Lock()

        self.request_history = deque()
        self.token_history = deque()

        self.total_requests = 0
        self.total_tokens = 0
        self.rate_limited_requests = 0

        self.mode = "NORMAL"
        self.last_provider_headers = {}

    @staticmethod
    def estimate_tokens(messages: list[dict[str, Any]]) -> int:
        text = " ".join(
            str(message.get("content", ""))
            for message in messages
        )
        return max(1, len(text) // 4)

    def _clean_history(self, now: float):
        cutoff = now - 60

        while self.request_history and self.request_history[0] < cutoff:
            self.request_history.popleft()

        while self.token_history and self.token_history[0][0] < cutoff:
            self.token_history.popleft()

    def snapshot(self) -> dict[str, Any]:
        with self.lock:
            now = time.monotonic()
            self._clean_history(now)

            recent_tokens = sum(
                tokens for _, tokens in self.token_history
            )

            return {
                "mode": self.mode,
                "requests_last_minute": len(self.request_history),
                "estimated_tokens_last_minute": recent_tokens,
                "total_requests": self.total_requests,
                "total_tokens": self.total_tokens,
                "rate_limited_requests": self.rate_limited_requests,
                "provider_headers": dict(self.last_provider_headers),
            }

    def generate(self, messages, **kwargs):
        estimated_input = self.estimate_tokens(messages)
        estimated_output = min(
            max(1, int(kwargs.get("max_completion_tokens", 150))),
            150,
        )
        estimated_total = estimated_input + estimated_output
        now = time.monotonic()

        with self.lock:
            self._clean_history(now)

            recent_tokens = sum(
                tokens for _, tokens in self.token_history
            )

            if self.mode == "UNAVAILABLE":
                raise RuntimeError(
                    "Model service unavailable: capacity exhausted."
                )

            if len(self.request_history) >= self.local_rpm_limit:
                self.mode = "DEGRADED"
                raise RuntimeError(
                    "Local request-per-minute safety limit reached."
                )

            if recent_tokens + estimated_total > self.local_tpm_limit:
                self.mode = "DEGRADED"
                raise RuntimeError(
                    "Local estimated token-per-minute safety limit reached."
                )

            self.request_history.append(now)
            self.token_history.append((now, estimated_total))
            self.total_requests += 1

        with self.semaphore:
            try:
                result = self.service.generate(
                    messages=messages,
                    **kwargs,
                )

                actual_tokens = (
                    (result.get("tokens_in") or 0)
                    + (result.get("tokens_out") or 0)
                )

                headers = result.get("rate_limits", {})

                with self.lock:
                    self.total_tokens += actual_tokens
                    self.last_provider_headers = dict(headers)

                    remaining = headers.get(
                        "x-ratelimit-remaining-tokens"
                    )

                    if remaining is not None:
                        try:
                            if int(remaining) < 1000:
                                self.mode = "DEGRADED"
                        except (TypeError, ValueError):
                            pass

                return result

            except Exception as exc:
                status_code = getattr(exc, "status_code", None)
                headers = getattr(exc, "headers", {}) or {}

                with self.lock:
                 if getattr(exc, "daily_budget_exhausted", False):
                      self.mode = "UNAVAILABLE"
                 elif status_code == 429:
                   self.rate_limited_requests += 1
                   self.mode = "DEGRADED"

                 if status_code == 429 and getattr(
                     exc, "daily_budget_exhausted", False
                 ):
                      self.rate_limited_requests += 1

                 if headers:
                  self.last_provider_headers = dict(headers)

                raise
