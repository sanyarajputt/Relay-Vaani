
import os
import time
from typing import Any

from dotenv import load_dotenv
from groq import APIStatusError, Groq


class GroqRequestError(Exception):
    """API error with provider response metadata."""

    def __init__(
        self,
        message: str,
        status_code: int | None = None,
        headers: dict[str, str] | None = None,
    ):
        super().__init__(message)
        self.status_code = status_code
        self.headers = headers or {}


class GroqService:
    """Instrumented wrapper around the official Groq SDK."""

    RATE_LIMIT_HEADERS = [
        "retry-after",
        "x-ratelimit-limit-requests",
        "x-ratelimit-limit-tokens",
        "x-ratelimit-remaining-requests",
        "x-ratelimit-remaining-tokens",
        "x-ratelimit-reset-requests",
        "x-ratelimit-reset-tokens",
    ]

    def __init__(self):
        load_dotenv()

        api_key = os.getenv("GROQ_API_KEY")
        self.model = os.getenv(
            "GROQ_MODEL",
            "openai/gpt-oss-20b",
        )

        if not api_key:
            raise ValueError(
                "GROQ_API_KEY is missing. Add it to your .env file."
            )

        self.client = Groq(
            api_key=api_key,
            timeout=30.0,
            max_retries=0,
        )

    def list_models(self) -> list[str]:
        """Return model IDs available to the authenticated account."""

        response = self.client.models.list()
        return sorted(model.id for model in response.data)

    def generate(
        self,
        messages: list[dict[str, str]],
        max_completion_tokens: int = 512,
    ) -> dict[str, Any]:
        """Generate a non-streaming completion with provider telemetry."""

        start = time.perf_counter()

        try:
            raw_response = (
                self.client.chat.completions
                .with_raw_response.create(
                    model=self.model,
                    messages=messages,
                    temperature=0,
                    max_completion_tokens=max_completion_tokens,
                    stream=False,
                )
            )

            response_headers = {
                name: raw_response.headers.get(name)
                for name in self.RATE_LIMIT_HEADERS
            }

            response = raw_response.parse()
            total_ms = (time.perf_counter() - start) * 1000

        except APIStatusError as exc:
            error_headers = {
                name: exc.response.headers.get(name)
                for name in self.RATE_LIMIT_HEADERS
            }

            raise GroqRequestError(
                message=str(exc),
                status_code=exc.status_code,
                headers=error_headers,
            ) from exc

        choice = response.choices[0]
        usage = response.usage

        return {
            "answer": choice.message.content or "",
            "model": response.model,
            "request_id": response.id,
            "finish_reason": choice.finish_reason,
            "total_ms": round(total_ms, 2),
            "tokens_in": usage.prompt_tokens if usage else None,
            "tokens_out": usage.completion_tokens if usage else None,
            "tokens_total": usage.total_tokens if usage else None,
            "rate_limits": response_headers,
            "status_code": 200,
        }

    def generate_stream(
        self,
        messages: list[dict[str, str]],
        max_completion_tokens: int = 512,
    ) -> dict[str, Any]:
        """Generate a streamed completion and measure TTFT."""

        start = time.perf_counter()
        first_token_ms = None
        collected_text = []
        usage = None
        finish_reason = None
        request_id = None

        try:
            with (
                self.client.chat.completions
                .with_streaming_response.create(
                    model=self.model,
                    messages=messages,
                    temperature=0,
                    max_completion_tokens=max_completion_tokens,
                    stream=True,
                ) as raw_response
            ):
                response_headers = {
                    name: raw_response.headers.get(name)
                    for name in self.RATE_LIMIT_HEADERS
                }

                request_id = raw_response.headers.get("x-request-id")

                stream = raw_response.parse()

                for chunk in stream:
                    if chunk.usage is not None:
                        usage = chunk.usage

                    for choice in chunk.choices:
                        if choice.finish_reason is not None:
                            finish_reason = choice.finish_reason

                        content = choice.delta.content

                        if content:
                            if first_token_ms is None:
                                first_token_ms = (
                                    time.perf_counter() - start
                                ) * 1000

                            collected_text.append(content)

            total_ms = (time.perf_counter() - start) * 1000

        except APIStatusError as exc:
            error_headers = {
                name: exc.response.headers.get(name)
                for name in self.RATE_LIMIT_HEADERS
            }

            raise GroqRequestError(
                message=str(exc),
                status_code=exc.status_code,
                headers=error_headers,
            ) from exc

        return {
            "answer": "".join(collected_text),
            "model": self.model,
            "request_id": request_id,
            "finish_reason": finish_reason,
            "ttft_ms": (
                round(first_token_ms, 2)
                if first_token_ms is not None
                else None
            ),
            "total_ms": round(total_ms, 2),
            "tokens_in": usage.prompt_tokens if usage else None,
            "tokens_out": (
                usage.completion_tokens if usage else None
            ),
            "tokens_total": usage.total_tokens if usage else None,
            "rate_limits": response_headers,
            "status_code": 200,
        }
