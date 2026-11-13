
import json
from pathlib import Path

import faiss
from sentence_transformers import SentenceTransformer

ROOT_DIR = Path(__file__).resolve().parents[2]

INDEX_FILE = ROOT_DIR / "data" / "index" / "papers.index"
METADATA_FILE = ROOT_DIR / "data" / "index" / "chunk_metadata.json"

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


class SemanticRetriever:
    def __init__(self):
        if not INDEX_FILE.exists() or not METADATA_FILE.exists():
            raise FileNotFoundError("FAISS index or metadata not found.")

        print("Loading embedding model...")
        self.model = SentenceTransformer(MODEL_NAME)

        print("Loading FAISS index...")
        self.index = faiss.read_index(str(INDEX_FILE))

        with open(METADATA_FILE, "r", encoding="utf-8") as file:
            self.metadata = json.load(file)

        if self.index.ntotal != len(self.metadata):
            raise ValueError("Index and metadata sizes do not match.")

        print(f"Retriever ready: {self.index.ntotal} chunks")

    def search(self, query: str, top_k: int = 5):
        if not query or not query.strip():
            raise ValueError("Query cannot be empty.")

        if top_k < 1:
            raise ValueError("top_k must be at least 1.")

        top_k = 5

        query_vector = self.model.encode(
            [query],
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        query_vector = query_vector.astype("float32")

        scores, indices = self.index.search(query_vector, top_k)

        results = []

        for score, idx in zip(scores[0], indices[0]):
            if idx < 0:
                continue

            chunk = self.metadata[int(idx)]

            results.append({
                "score": float(score),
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
    retriever = SemanticRetriever()

    query = input("\nEnter your research question: ")
    results = retriever.search(query, top_k=5)

    print("\n" + "=" * 70)
    print("RETRIEVAL RESULTS")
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
