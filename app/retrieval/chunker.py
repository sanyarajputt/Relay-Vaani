
import json
import logging
from dataclasses import dataclass
from pathlib import Path

from transformers import AutoTokenizer


ROOT_DIR = Path(__file__).resolve().parents[2]

INPUT_FILE = ROOT_DIR / "data" / "processed" / "papers.jsonl"
OUTPUT_FILE = ROOT_DIR / "data" / "processed" / "chunks.jsonl"

TOKENIZER_NAME = "sentence-transformers/all-MiniLM-L6-v2"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)

logger = logging.getLogger(__name__)


@dataclass
class ChunkConfig:
    chunk_size: int = 192
    overlap: int = 32

    def __post_init__(self):
        if self.chunk_size <= 0:
            raise ValueError("Chunk size must be positive.")

        if self.overlap < 0:
            raise ValueError("Overlap cannot be negative.")

        if self.overlap >= self.chunk_size:
            raise ValueError("Overlap must be smaller than chunk size.")


class PaperChunker:
    def __init__(self, config: ChunkConfig):
        self.config = config

        logger.info("Loading tokenizer: %s", TOKENIZER_NAME)

        self.tokenizer = AutoTokenizer.from_pretrained(
            TOKENIZER_NAME
        )

        max_length = self.tokenizer.model_max_length

        if self.config.chunk_size > max_length:
            raise ValueError(
                f"Chunk size {self.config.chunk_size} exceeds "
                f"tokenizer maximum length {max_length}."
            )

        logger.info(
            "Tokenizer loaded | Maximum length: %d",
            max_length,
        )

    def chunk_page(self, page: dict) -> list[dict]:
        """Split one page into overlapping token-based chunks."""

        text = page["text"].strip()

        if not text:
            return []

        token_ids = self.tokenizer.encode(
            text,
            add_special_tokens=False,
        )

        if not token_ids:
            return []

        chunks = []

        chunk_size = self.config.chunk_size
        overlap = self.config.overlap
        stride = chunk_size - overlap

        start = 0
        chunk_number = 0

        while start < len(token_ids):

            end = min(start + chunk_size, len(token_ids))

            current_tokens = token_ids[start:end]

            chunk_text = self.tokenizer.decode(
                current_tokens,
                skip_special_tokens=True,
                clean_up_tokenization_spaces=False,
            ).strip()

            if chunk_text:
                chunk_number += 1

                chunk_id = (
                    f"{page['paper_id']}"
                    f"_v{page['version']}"
                    f"_p{page['page']}"
                    f"_c{chunk_number}"
                )

                chunks.append({
                    "chunk_id": chunk_id,
                    "paper_id": page["paper_id"],
                    "version": page["version"],
                    "title": page["title"],
                    "page": page["page"],
                    "start_token": start,
                    "end_token": end,
                    "token_count": len(current_tokens),
                    "text": chunk_text,
                    "source": page["source"],
                })

            if end == len(token_ids):
                break

            start += stride

        return chunks

    def chunk_documents(self, pages: list[dict]) -> list[dict]:
        """Chunk all extracted page records."""

        all_chunks = []

        for page in pages:
            page_chunks = self.chunk_page(page)
            all_chunks.extend(page_chunks)

        return all_chunks


def load_pages() -> list[dict]:
    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"Input file not found: {INPUT_FILE}"
        )

    pages = []

    with INPUT_FILE.open("r", encoding="utf-8") as file:
        for line in file:
            pages.append(json.loads(line))

    return pages


def save_chunks(chunks: list[dict]) -> None:
    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    with OUTPUT_FILE.open("w", encoding="utf-8") as file:
        for chunk in chunks:
            file.write(
                json.dumps(chunk, ensure_ascii=False) + "\n"
            )


def main():
    # Initial experimental configuration
    config = ChunkConfig(
        chunk_size=192,
        overlap=32,
    )

    pages = load_pages()

    logger.info("Loaded %d page records", len(pages))

    chunker = PaperChunker(config)

    chunks = chunker.chunk_documents(pages)

    save_chunks(chunks)

    logger.info("Chunking complete.")
    logger.info("Total chunks: %d", len(chunks))
    logger.info(
        "Average tokens per chunk: %.2f",
        sum(c["token_count"] for c in chunks) / len(chunks)
        if chunks else 0,
    )
    logger.info("Output: %s", OUTPUT_FILE)


if __name__ == "__main__":
    main()
