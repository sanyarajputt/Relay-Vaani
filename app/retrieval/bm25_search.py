
import json
import re
from pathlib import Path

from rank_bm25 import BM25Okapi

ROOT_DIR = Path(__file__).resolve().parents[2]

METADATA_FILE = ROOT_DIR / "data" / "index" / "chunk_metadata.json"


def tokenize(text: str) -> list[str]:
    """Normalize text into lowercase word and number tokens."""
    return re.findall(r"\b[a-z0-9]+\b", text.lower())


class BM25Retriever:
    def __init__(self):
        if not METADATA_FILE.exists():
            raise FileNotFoundError(
                f"Metadata file not found: {METADATA_FILE}"
            )

        with open(METADATA_FILE, "r", encoding="utf-8") as file:
            self.metadata = json.load(file)

        if not self.metadata:
            raise ValueError("No chunk metadata found.")

        print(f"Building BM25 index for {len(self.metadata)} chunks...")

        self.tokenized_corpus = [
            tokenize(chunk["text"])
            for chunk in self.metadata
        ]

        self.bm25 = BM25Okapi(self.tokenized_corpus)

        print("BM25 index ready.")

    def search(self, query: str, top_k: int = 5):
        if not query or not query.strip():
            raise ValueError("Query cannot be empty.")

        if top_k < 1:
            raise ValueError("top_k must be at least 1.")

        query_tokens = tokenize(query)

        if not query_tokens:
            return []

        scores = self.bm25.get_scores(query_tokens)

        # Sort by descending BM25 score.
        ranked_indices = sorted(
            range(len(scores)),
            key=lambda idx: scores[idx],
            reverse=True
        )[:top_k]

        results = []

        for idx in ranked_indices:
            chunk = self.metadata[idx]

            results.append({
                "score": float(scores[idx]),
                "chunk_id": chunk["chunk_id"],
                "paper_id": chunk["paper_id"],
                "version": chunk["version"],
                "title": chunk["title"],
                "page": chunk["page"],
                "text": chunk["text"],
                "source": chunk["source"]
            })

        return results


def main():
    retriever = BM25Retriever()

    query = input("\nEnter your research question: ")
    results = retriever.search(query, top_k=5)

    print("\n" + "=" * 70)
    print("BM25 RETRIEVAL RESULTS")
    print("=" * 70)

    for rank, result in enumerate(results, start=1):
        print(f"\nRank: {rank}")
        print(f"Score: {result['score']:.4f}")
        print(f"Paper: {result['title']}")
        print(f"Version: {result['version']}")
        print(f"Page: {result['page']}")
        print(f"Chunk: {result['chunk_id']}")
        print(f"Text:\n{result['text']}")
        print("-" * 70)


if __name__ == "__main__":
    main()
