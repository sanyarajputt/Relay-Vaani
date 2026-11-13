
from app.graph.pipeline import RelayPipeline


def main():
    pipeline = RelayPipeline()

    question = (
        "How does self-attention work in the "
        "Transformer architecture?"
    )

    print("\nRunning Relay pipeline...\n")

    result = pipeline.run(question)

    print("=" * 65)
    print("RELAY PIPELINE RESULT")
    print("=" * 65)

    print("\nQuestion:")
    print(question)

    print("\nAnswer:")
    print(result.get("answer"))

    print("\nStatus:")
    print(result.get("status"))

    print("\nInsufficient evidence:")
    print(result.get("insufficient_evidence"))

    print("\nCitation valid:")
    print(result.get("citation_valid"))

    print("\nVerification passed:")
    print(result.get("verification_passed"))

    print("\nVerification errors:")
    print(result.get("verification_errors"))

    print("\nCitations:")
    for citation in result.get("citations", []):
        print(citation)

    print("\nRefinement attempts:")
    print(result.get("refinement_attempts"))

    print("\nModel calls:")
    print(result.get("model_calls"))

    print("\nTelemetry:")
    print(result.get("telemetry"))

    print("\nGeneration error:")
    print(result.get("generation_error"))


if __name__ == "__main__":
    main()
