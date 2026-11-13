
from app.capacity.manager import CapacityManager
from app.services.groq_client import GroqRequestError


class MockGroqService:
    """Fake Groq service: makes no network requests."""

    def __init__(self, should_rate_limit=False):
        self.should_rate_limit = should_rate_limit
        self.call_count = 0

    def generate(self, messages, **kwargs):
        self.call_count += 1

        if self.should_rate_limit:
            # Construct a representative GroqRequestError.
            error = GroqRequestError.__new__(GroqRequestError)
            Exception.__init__(error, "Simulated HTTP 429")
            error.status_code = 429
            error.headers = {
                "retry-after": "5",
                "x-ratelimit-limit-tokens": "8000",
                "x-ratelimit-remaining-tokens": "0",
            }
            raise error

        return {
            "answer": "Mock response",
            "total_ms": 100,
            "tokens_in": 50,
            "tokens_out": 30,
            "model": "mock-model",
            "request_id": "mock-request-001",
            "finish_reason": "stop",
            "rate_limits": {
                "x-ratelimit-remaining-tokens": "7500"
            },
            "status_code": 200,
        }


def test_normal_request():
    print("\nTEST 1: Normal request")

    service = MockGroqService()
    manager = CapacityManager(
        service,
        local_tpm_limit=6500,
        local_rpm_limit=50,
    )

    result = manager.generate(
        messages=[
            {"role": "user", "content": "Explain self-attention."}
        ],
        max_completion_tokens=100,
    )

    assert result["answer"] == "Mock response"
    assert manager.mode == "NORMAL"
    assert service.call_count == 1

    print("PASS: Request succeeded.")
    print("Snapshot:", manager.snapshot())


def test_local_tpm_limit():
    print("\nTEST 2: Local TPM protection")

    service = MockGroqService()
    manager = CapacityManager(
        service,
        local_tpm_limit=10,
        local_rpm_limit=50,
    )

    try:
        manager.generate(
            messages=[
                {
                    "role": "user",
                    "content": "This message is deliberately long enough "
                               "to exceed the local token estimate."
                }
            ]
        )

        raise AssertionError("Expected local TPM protection.")

    except RuntimeError as exc:
        assert "token-per-minute" in str(exc)

    assert manager.mode == "DEGRADED"
    assert service.call_count == 0

    print("PASS: Oversized request blocked locally.")
    print("Snapshot:", manager.snapshot())


def test_provider_rate_limit():
    print("\nTEST 3: Provider HTTP 429")

    service = MockGroqService(should_rate_limit=True)
    manager = CapacityManager(
        service,
        local_tpm_limit=6500,
        local_rpm_limit=50,
    )

    try:
        manager.generate(
            messages=[
                {"role": "user", "content": "Test provider rate limit."}
            ],
            max_completion_tokens=100,
        )

        raise AssertionError("Expected simulated provider 429.")

    except GroqRequestError as exc:
        assert exc.status_code == 429

    assert manager.mode == "DEGRADED"
    assert manager.rate_limited_requests == 1
    assert service.call_count == 1

    print("PASS: Provider 429 captured and counted.")
    print("Snapshot:", manager.snapshot())


if __name__ == "__main__":
    test_normal_request()
    test_local_tpm_limit()
    test_provider_rate_limit()

    print("\n" + "=" * 55)
    print("ALL CAPACITY TESTS PASSED")
    print("=" * 55)
