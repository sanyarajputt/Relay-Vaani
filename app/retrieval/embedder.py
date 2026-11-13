
import json
import logging
from pathlib import Path

import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

ROOT_DIR = Path(__file__).resolve().parents[2]

CHUNKS_FILE = ROOT_DIR / "data" / "processed" / "chunks.jsonl"
INDEX_DIR = ROOT_DIR / "data" / "index"

INDEX_FILE = INDEX_DIR / "papers.index"
METADATA_FILE = INDEX_DIR / "chunk_metadata.json"

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
BATCH_SIZE = 32

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)
logger = logging.getLogger(__name__)


def load_chunks():
    chunks = []

    with open(CHUNKS_FILE, "r", encoding="utf-8") as file:
        for line in file:
            if line.strip():
                chunks.append(json.loads(line))

    if not chunks:
        raise ValueError("No chunks found.")

    return chunks


def generate_embeddings(chunks, model):
    texts = [chunk["text"] for chunk in chunks]

    logger.info("Generating embeddings for %d chunks", len(texts))
    logger.info("Embedding model max sequence length: %d", model.max_seq_length)

    embeddings = model.encode(
        texts,
        batch_size=BATCH_SIZE,
        show_progress_bar=True,
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    embeddings = np.asarray(embeddings, dtype="float32")

    if not np.isfinite(embeddings).all():
        raise ValueError("Embeddings contain NaN or infinite values.")

    return embeddings


def build_faiss_index(embeddings):
    dimension = embeddings.shape[1]

    # Inner product on normalized vectors = cosine similarity.
    index = faiss.IndexFlatIP(dimension)
    index.add(embeddings)

    return index


def save_artifacts(index, chunks):
    INDEX_DIR.mkdir(parents=True, exist_ok=True)

    faiss.write_index(index, str(INDEX_FILE))

    with open(METADATA_FILE, "w", encoding="utf-8") as file:
        json.dump(chunks, file, ensure_ascii=False, indent=2)

    logger.info("FAISS index saved: %s", INDEX_FILE)
    logger.info("Metadata saved: %s", METADATA_FILE)


def main():
    chunks = load_chunks()
    logger.info("Loaded %d chunks", len(chunks))

    model = SentenceTransformer(MODEL_NAME)

    # The chunker currently creates 192-token chunks.
    # Confirm they fit within the embedding model's limit.
    oversized = [
        chunk["chunk_id"]
        for chunk in chunks
        if chunk["token_count"] > model.max_seq_length - 2
    ]

    if oversized:
        raise ValueError(
            f"{len(oversized)} chunks may exceed the model's "
            "effective input limit. Review chunk size."
        )

    embeddings = generate_embeddings(chunks, model)
    index = build_faiss_index(embeddings)

    save_artifacts(index, chunks)

    logger.info("Indexing complete.")
    logger.info("Vectors: %d", index.ntotal)
    logger.info("Dimensions: %d", embeddings.shape[1])


if __name__ == "__main__":
    main()
