
from app.services.groq_client import GroqService


def main():
    groq = GroqService()

    print("Starting streaming test...\n")

    result = groq.generate_stream(
        messages=[
            {
                "role": "system",
                "content": "You are a concise research assistant.",
            },
            {
                "role": "user",
                "content": (
                    "Explain how self-attention works "
                    "in three short sentences."
                ),
            },
        ],
        max_completion_tokens=512,
    )

    print("\n\n" + "=" * 50)
    print("STREAMING METRICS")
    print("=" * 50)

    for key, value in result.items():
        if key != "answer":
            print(f"{key}: {value}")

    print("\nGenerated answer:")
    print(result["answer"])


if __name__ == "__main__":
    main()
