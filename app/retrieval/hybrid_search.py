
from app.retrieval.search import SemanticRetriever
from app.retrieval.bm25_search import BM25Retriever


class HybridRetriever:
    def __init__(self, rrf_k: int = 60):
        self.semantic = SemanticRetriever()
        self.bm25 = BM25Retriever()
        self.rrf_k = rrf_k

    def search(
        self,
        query: str,
        top_k: int = 5,
        candidate_k: int = 20
    ):
        if not query or not query.strip():
            raise ValueError("Query cannot be empty.")

        if top_k < 1 or candidate_k < 1:
            raise ValueError("top_k and candidate_k must be positive.")

        # Retrieve candidate lists independently.
        semantic_results = self.semantic.search(
            query, top_k=candidate_k
        )

        bm25_results = self.bm25.search(
            query, top_k=candidate_k
        )

        # Store each unique chunk and its fusion score.
        fused = {}

        def add_ranked_results(results, source):
            for rank, result in enumerate(results, start=1):
                chunk_id = result["chunk_id"]

                if chunk_id not in fused:
                    fused[chunk_id] = {
                        **result,
                        "rrf_score": 0.0,
                        "semantic_rank": None,
                        "bm25_rank": None,
                        "semantic_score": None,
                        "bm25_score": None
                    }

                fused[chunk_id]["rrf_score"] += (
                    1.0 / (self.rrf_k + rank)
                )

                fused[chunk_id][f"{source}_rank"] = rank
                fused[chunk_id][f"{source}_score"] = result["score"]

        add_ranked_results(semantic_results, "semantic")
        add_ranked_results(bm25_results, "bm25")

        # Highest RRF score first.
        ranked_results = sorted(
            fused.values(),
            key=lambda item: item["rrf_score"],
            reverse=True
        )

        return ranked_results[:top_k]


def main():
    retriever = HybridRetriever()

    query = input("\nEnter your research question: ").strip()

    if not query:
       print("Please enter a non-empty research question.")
       return

    results = retriever.search(
       query=query,
       top_k=5,
       candidate_k=20
)

    print("\n" + "=" * 75)
    print("HYBRID RETRIEVAL RESULTS (RRF)")
    print("=" * 75)

    for rank, result in enumerate(results, start=1):
        print(f"\nRank: {rank}")
        print(f"RRF Score: {result['rrf_score']:.6f}")
        print(f"Paper: {result['title']}")
        print(f"Version: {result['version']}")
        print(f"Page: {result['page']}")
        print(f"Chunk: {result['chunk_id']}")

        print(f"Semantic rank: {result['semantic_rank']}")
        print(f"BM25 rank: {result['bm25_rank']}")

        print(f"Semantic score: {result['semantic_score']}")
        print(f"BM25 score: {result['bm25_score']}")

        print(f"Text:\n{result['text']}")
        print("-" * 75)


if __name__ == "__main__":
    main()
