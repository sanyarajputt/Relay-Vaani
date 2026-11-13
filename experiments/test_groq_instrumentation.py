
from app.services.groq_client import GroqService


def main():
    groq = GroqService()

    print("Sending instrumentation test request...")

    result = groq.generate(
        messages=[
            {
                "role": "user",
                "content": "Explain self-attention in one sentence.",
            }
        ],
        max_completion_tokens=256,
    )

    for key, value in result.items():
        if key != "answer":
            print(f"{key}: {value}")

    print("\nAnswer:")
    print(result["answer"])


if __name__ == "__main__":
    main()
