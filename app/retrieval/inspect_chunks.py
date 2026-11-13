
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FILE = ROOT / "data" / "processed" / "chunks.jsonl"


def main():
    with FILE.open(encoding="utf-8") as f:
        chunks = [json.loads(line) for line in f]

    print(f"Total chunks: {len(chunks)}")

    for chunk in chunks[:5]:
        print("\n" + "=" * 65)
        print("Chunk ID:", chunk["chunk_id"])
        print("Paper:", chunk["title"])
        print("Page:", chunk["page"])
        print(
            "Token range:",
            chunk["start_token"],
            "-",
            chunk["end_token"],
        )
        print("Token count:", chunk["token_count"])
        print("Text:\n", chunk["text"][:600])


if __name__ == "__main__":
    main()
