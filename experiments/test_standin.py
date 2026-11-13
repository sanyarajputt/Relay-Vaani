
from app.simulator.standin import (
    StandInService,
    StandInRateLimitError,
)


def main():
    print("TEST 1: Successful generation")

    service = StandInService(base_latency_ms=10)

    result = service.generate(
        [{"role": "user", "content": "Explain attention."}],
        max_completion_tokens=100,
    )

    assert result["status_code"] == 200
    assert result["tokens_in"] > 0

    print("PASS:", result)

    print("\nTEST 2: Token limit")

    limited_service = StandInService(
        base_latency_ms=10,
        tpm_limit=20,
    )

    try:
        limited_service.generate(
            [{"role": "user", "content": "A " * 100}],
            max_completion_tokens=100,
        )
        raise AssertionError("Expected token limit.")

    except StandInRateLimitError as exc:
        assert exc.status_code == 429
        print("PASS:", exc)

    print("\nTEST 3: Configured failure")

    failing_service = StandInService(
        base_latency_ms=10,
        failure_rate=1.0,
    )

    try:
        failing_service.generate(
            [{"role": "user", "content": "Test failure."}]
        )
        raise AssertionError("Expected simulated failure.")

    except RuntimeError:
        print("PASS: Simulated failure captured.")

    print("\nALL STAND-IN TESTS PASSED")


if __name__ == "__main__":
    main()
