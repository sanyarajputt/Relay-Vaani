
from app.agents.answer_generator import AnswerGenerator
from app.retrieval.hybrid_search import HybridRetriever


def main():
    question = (
        "How does self-attention allow a position to incorporate "
        "information from other positions?"
    )

    print("Loading hybrid retriever...")
    retriever = HybridRetriever()

    print("Retrieving evidence...")
    passages = retriever.search(question, top_k=5)

    print(f"Retrieved {len(passages)} passages.")

    for passage in passages:
        print(
            f"- {passage['chunk_id']} | "
            f"{passage['paper_id']} | "
            f"page {passage['page']}"
        )

    print("\nGenerating grounded answer...")
    generator = AnswerGenerator()
    result = generator.generate(question, passages)

    print("\n" + "=" * 60)
    print("ANSWER")
    print("=" * 60)
    print(result["answer"])

    print("\nCITATIONS")
    for citation in result["citations"]:
        print(
            f"- {citation['paper_id']} "
            f"v{citation['version']}, "
            f"page {citation['page']}, "
            f"chunk {citation['chunk_id']}"
        )
        print(f"  Evidence: {citation['supporting_text']}")

    print("\nVALIDATION AND METRICS")
    for key, value in result.items():
        if key not in ("answer", "citations"):
            print(f"{key}: {value}")


if __name__ == "__main__":
    main()
