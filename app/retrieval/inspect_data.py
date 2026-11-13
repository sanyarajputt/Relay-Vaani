
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA_FILE = ROOT / "data" / "processed" / "papers.jsonl"


def inspect_papers():
    records = []

    with DATA_FILE.open(encoding="utf-8") as file:
        for line in file:
            records.append(json.loads(line))

    print(f"Total records: {len(records)}")

    for paper_id in ["1706.03762", "2410.00037", "2507.07955"]:
        paper_pages = [
            r for r in records if r["paper_id"] == paper_id
        ]

        print("\n" + "=" * 70)
        print(paper_pages[0]["title"])
        print("=" * 70)

        for page in paper_pages[:2]:
            print(f"\nPage {page['page']}")
            print(page["text"][:1500])


if __name__ == "__main__":
    inspect_papers()
