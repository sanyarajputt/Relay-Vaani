
import json
import hashlib
import logging
import urllib.request
from pathlib import Path

import pymupdf


# Project paths
ROOT_DIR = Path(__file__).resolve().parents[2]
PAPERS_DIR = ROOT_DIR / "data" / "papers"
OUTPUT_DIR = ROOT_DIR / "data" / "processed"

# Exact paper versions required by the assignment
PAPERS = [
    {
        "paper_id": "1706.03762",
        "version": 7,
        "title": "Attention Is All You Need",
    },
    {
        "paper_id": "2410.00037",
        "version": 1,
        "title": "Moshi: a speech-text foundation model for real-time dialogue",
    },
    {
        "paper_id": "2507.07955",
        "version": 2,
        "title": "Dynamic Chunking for End-to-End Hierarchical Sequence Modeling",
    },
]

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)

logger = logging.getLogger(__name__)


def download_paper(paper: dict) -> Path:
    """Download the exact version of an arXiv paper."""

    paper_id = paper["paper_id"]
    version = paper["version"]

    filename = f"{paper_id}v{version}.pdf"
    filepath = PAPERS_DIR / filename

    if filepath.exists():
        logger.info("Already downloaded: %s", filename)
        return filepath

    url = f"https://arxiv.org/pdf/{paper_id}v{version}"

    logger.info("Downloading %s", filename)

    request = urllib.request.Request(
        url,
        headers={"User-Agent": "TheRelayResearchAssistant/1.0"},
    )

    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            content = response.read()

        # Basic PDF validation
        if not content.startswith(b"%PDF-"):
            raise ValueError(f"Invalid PDF response for {filename}")

        filepath.write_bytes(content)

        logger.info("Downloaded: %s (%d bytes)", filename, len(content))

        return filepath

    except Exception:
        if filepath.exists():
            filepath.unlink()
        raise


def calculate_sha256(filepath: Path) -> str:
    """Generate a checksum for reproducibility."""

    sha256 = hashlib.sha256()

    with filepath.open("rb") as file:
        for block in iter(lambda: file.read(8192), b""):
            sha256.update(block)

    return sha256.hexdigest()


def extract_pages(filepath: Path, paper: dict) -> list[dict]:
    """Extract text while preserving original PDF page numbers."""

    records = []

    with pymupdf.open(filepath) as document:

        if document.page_count == 0:
            raise ValueError(f"Empty PDF: {filepath.name}")

        for page_index, page in enumerate(document):

            text = page.get_text("text").strip()

            if not text:
                logger.warning(
                    "No extractable text: %s page %d",
                    filepath.name,
                    page_index + 1,
                )
                continue

            records.append({
                "paper_id": paper["paper_id"],
                "version": paper["version"],
                "title": paper["title"],
                "page": page_index + 1,
                "text": text,
                "source": filepath.name,
            })

    return records


def ingest_all_papers():
    """Download and extract all research papers."""

    PAPERS_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    all_records = []

    for paper in PAPERS:

        filepath = download_paper(paper)

        checksum = calculate_sha256(filepath)

        records = extract_pages(filepath, paper)

        if not records:
            raise RuntimeError(
                f"No text extracted from {filepath.name}"
            )

        all_records.extend(records)

        logger.info(
            "Processed %s | Pages: %d | SHA256: %s",
            filepath.name,
            len(records),
            checksum,
        )

    output_file = OUTPUT_DIR / "papers.jsonl"

    with output_file.open("w", encoding="utf-8") as file:
        for record in all_records:
            file.write(json.dumps(record, ensure_ascii=False) + "\n")

    logger.info("Ingestion complete.")
    logger.info("Total page records: %d", len(all_records))
    logger.info("Output: %s", output_file)


if __name__ == "__main__":
    ingest_all_papers()
