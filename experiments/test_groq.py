
from app.services.groq_client import GroqService


def main():
    groq = GroqService()

    print("Checking models available to your account...")
    models = groq.list_models()

    print(f"Models returned: {len(models)}")
    print("\nAvailable models:")
    for model in models:
        print(f"- {model}")

    if groq.model not in models:
        raise RuntimeError(
            f"Configured model '{groq.model}' "
            "was not returned by the models endpoint."
        )

    print(f"\nSelected model: {groq.model}")
    print("\nSending a test request...")

    result = groq.generate(
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a concise research assistant. "
                    "Answer accurately and directly."
                ),
            },
            {
                "role": "user",
                "content": (
                    "In one sentence, explain why the Transformer "
                    "architecture does not use recurrence."
                ),
            },
        ],
        max_completion_tokens=150,
    )

    print("\nResponse:")
    print(result["answer"])

    print("\nRequest metadata:")
    for key in (
        "model",
        "request_id",
        "finish_reason",
        "total_ms",
        "tokens_in",
        "tokens_out",
        "tokens_total",
    ):
        print(f"{key}: {result[key]}")


if __name__ == "__main__":
    main()
