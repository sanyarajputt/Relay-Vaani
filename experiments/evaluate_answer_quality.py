"""Evaluate answer quality for Semantic, BM25, and Hybrid retrieval.

Run from the project root:
    python -u -m experiments.evaluate_answer_quality --limit 1
    python -u -m experiments.evaluate_answer_quality --all

Rows are appended immediately. Failed, rate-limited, timed-out, and truncated
runs remain retryable; successful/refusal outputs are treated as completed.
"""

import argparse
import csv
import json
import re
import time
from pathlib import Path

from app.retrieval.search import SemanticRetriever
from app.retrieval.bm25_search import BM25Retriever
from app.retrieval.hybrid_search import HybridRetriever
from app.agents.answer_generator import AnswerGenerator
from app.services.groq_client import GroqService
from app.capacity.manager import CapacityManager


ROOT = Path(__file__).resolve().parents[1]
QUESTIONS_PATH = ROOT / "data" / "evaluation" / "questions.json"
OUTPUT_PATH = ROOT / "experiments" / "answer_quality_results.csv"

TOP_K = 5
CANDIDATE_K = 20
DEFAULT_MAX_COMPLETION_TOKENS = 1600
METHODS = ("Semantic", "BM25", "Hybrid")
RETRYABLE_STATUSES = {"error", "rate_limited", "timeout", "truncated", "unknown"}

FIELDS = [
    "question_id", "question", "support_criteria", "expected_paper",
    "expected_version", "retrieval_method", "retrieved_chunk_ids",
    "retrieved_papers", "answer", "citations", "insufficient_evidence",
    "citation_valid", "exact_excerpt_valid", "status", "latency_ms",
    "tokens_in", "tokens_out", "model", "answer_grade",
]


def normalize_text(value):
    """Normalize punctuation, casing, and hyphen variants for quote checks."""
    return re.findall(r"[a-z0-9]+", str(value or "").lower())


def exact_excerpt_exists(excerpt, passage):
    excerpt_tokens = normalize_text(excerpt)
    passage_tokens = normalize_text(passage)
    if not excerpt_tokens or len(excerpt_tokens) > len(passage_tokens):
        return False
    width = len(excerpt_tokens)
    return any(
        passage_tokens[index:index + width] == excerpt_tokens
        for index in range(len(passage_tokens) - width + 1)
    )


def validate_citation_metadata(citations, passages, refusal=False):
    """Check citation presence and source identity; quote text is checked separately."""
    if refusal:
        return None  # Not applicable: a refusal need not cite evidence.
    if not isinstance(citations, list) or not citations:
        return False

    passage_map = {p.get("chunk_id"): p for p in passages}
    for citation in citations:
        if not isinstance(citation, dict):
            return False
        chunk_id = citation.get("chunk_id")
        passage = passage_map.get(chunk_id)
        if passage is None:
            return False
        if str(citation.get("paper_id", "")) != str(passage.get("paper_id", "")):
            return False
        if str(citation.get("version", "")) != str(passage.get("version", "")):
            return False
        try:
            if int(citation.get("page")) != int(passage.get("page")):
                return False
        except (TypeError, ValueError):
            return False
    return True


def validate_exact_excerpts(citations, passages, refusal=False):
    """Check that every supporting_text is an exact contiguous passage excerpt."""
    if refusal:
        return None
    if not isinstance(citations, list) or not citations:
        return False
    passage_map = {p.get("chunk_id"): p for p in passages}
    for citation in citations:
        if not isinstance(citation, dict):
            return False
        passage = passage_map.get(citation.get("chunk_id"))
        if passage is None:
            return False
        if not exact_excerpt_exists(citation.get("supporting_text", ""), passage.get("text", "")):
            return False
    return True


def load_questions():
    if not QUESTIONS_PATH.exists():
        raise FileNotFoundError(f"Question bank not found: {QUESTIONS_PATH}")
    with QUESTIONS_PATH.open("r", encoding="utf-8") as file:
        questions = json.load(file)
    if not isinstance(questions, list):
        raise ValueError("questions.json must contain a JSON list")
    if len(questions) != 15:
        print(f"WARNING: Expected 15 questions; found {len(questions)}.")
    required = {"id", "question", "support_criteria", "expected_paper", "expected_version"}
    for index, question in enumerate(questions):
        missing = required - set(question)
        if missing:
            raise ValueError(f"Question at index {index} is missing: {sorted(missing)}")
    return questions


def load_latest_statuses():
    """Use the latest appended row for each pair; retry transient failures/truncation."""
    latest = {}
    if OUTPUT_PATH.exists():
        with OUTPUT_PATH.open("r", newline="", encoding="utf-8-sig") as file:
            for row in csv.DictReader(file):
                key = (row.get("question_id", ""), row.get("retrieval_method", ""))
                latest[key] = row.get("status", "unknown").strip().lower()
    return latest


def append_result(row):
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    file_exists = OUTPUT_PATH.exists() and OUTPUT_PATH.stat().st_size > 0
    if file_exists:
        with OUTPUT_PATH.open("r", newline="", encoding="utf-8-sig") as existing:
            existing_header = next(csv.reader(existing), [])
        if existing_header != FIELDS:
            raise ValueError(
                "Existing answer-quality CSV has a different schema. Rename it before rerunning: "
                f"{OUTPUT_PATH}"
            )
    with OUTPUT_PATH.open("a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS, extrasaction="ignore")
        if not file_exists:
            writer.writeheader()
        writer.writerow({field: row.get(field, "") for field in FIELDS})


def build_retrievers():
    print("Initializing retrieval systems...")
    return {
        "Semantic": SemanticRetriever(),
        "BM25": BM25Retriever(),
        "Hybrid": HybridRetriever(),
    }


def classify_exception(exc):
    status_code = getattr(exc, "status_code", None)
    message = str(exc).lower()
    if status_code == 429 or "rate limit" in message or "rate_limit" in message:
        return "rate_limited"
    if "timeout" in message or "timed out" in message:
        return "timeout"
    return "error"


def make_row(question, method, passages, result):
    citations = result.get("citations") or []
    refusal = bool(result.get("insufficient_evidence"))
    status = str(result.get("status", "unknown")).lower()

    # Truncated output is incomplete: do not score its citations or correctness.
    if status == "truncated":
        citation_valid = False
        excerpt_valid = False
        note = "Incomplete generation (finish reason indicates token-limit truncation)."
    elif refusal:
        citation_valid = "N/A"
        excerpt_valid = "N/A"
        note = "Refusal; assess whether the supplied evidence was genuinely insufficient."
    else:
        citation_valid = validate_citation_metadata(citations, passages)
        excerpt_valid = validate_exact_excerpts(citations, passages)
        note = "Human review required against support_criteria and cited source passages."

    return {
        "question_id": question["id"],
        "question": question["question"],
        "support_criteria": question["support_criteria"],
        "expected_paper": question["expected_paper"],
        "expected_version": question["expected_version"],
        "retrieval_method": method,
        "retrieved_chunk_ids": json.dumps([p.get("chunk_id") for p in passages]),
        "retrieved_papers": json.dumps([
            {"paper_id": p.get("paper_id"), "version": p.get("version"), "page": p.get("page")}
            for p in passages
        ]),
        "answer": result.get("answer", ""),
        "citations": json.dumps(citations, ensure_ascii=False),
        "insufficient_evidence": refusal,
        "citation_valid": citation_valid,
        "exact_excerpt_valid": excerpt_valid,
        "status": status,
        "latency_ms": result.get("latency_ms", ""),
        "tokens_in": result.get("tokens_in", ""),
        "tokens_out": result.get("tokens_out", ""),
        "model": result.get("model", ""),
        "answer_grade": "",  # Human grading only; never infer correctness from citation checks.
    }


def make_error_row(question, method, exc, passages=None):
    status = classify_exception(exc)
    passages = passages or []
    return {
        "question_id": question["id"],
        "question": question["question"],
        "support_criteria": question["support_criteria"],
        "expected_paper": question["expected_paper"],
        "expected_version": question["expected_version"],
        "retrieval_method": method,
        "retrieved_chunk_ids": json.dumps([p.get("chunk_id") for p in passages]),
        "retrieved_papers": json.dumps([
            {"paper_id": p.get("paper_id"), "version": p.get("version"), "page": p.get("page")}
            for p in passages
        ]),
        "answer": f"{type(exc).__name__}: {exc}",
        "citations": "[]",
        "insufficient_evidence": "",
        "citation_valid": False,
        "exact_excerpt_valid": False,
        "status": status,
        "latency_ms": "",
        "tokens_in": "",
        "tokens_out": "",
        "model": "",
        "answer_grade": "",
    }


def main():
    parser = argparse.ArgumentParser(description="Evaluate grounded answers across retrieval methods.")
    parser.add_argument("--limit", type=int, default=1, help="Questions to process in this batch (default: 1).")
    parser.add_argument("--delay", type=float, default=8.0, help="Seconds between model calls (default: 8).")
    parser.add_argument("--all", action="store_true", help="Process every remaining question.")
    parser.add_argument("--max-completion-tokens", type=int, default=DEFAULT_MAX_COMPLETION_TOKENS,
                        help=f"Generation cap (default: {DEFAULT_MAX_COMPLETION_TOKENS}).")
    args = parser.parse_args()

    if args.limit < 1 or args.delay < 0 or args.max_completion_tokens < 1:
        parser.error("--limit and --max-completion-tokens must be positive; --delay cannot be negative")

    questions = load_questions()
    latest = load_latest_statuses()
    completed = {
        key for key, status in latest.items()
        if status not in RETRYABLE_STATUSES
    }
    pending_questions = [
        q for q in questions
        if any((q["id"], method) not in completed for method in METHODS)
    ]
    if not pending_questions:
        print("All question-method combinations have a non-retryable result.")
        return

    selected = pending_questions if args.all else pending_questions[:args.limit]
    print(f"Questions in this batch: {len(selected)}")
    print(f"Previously completed combinations: {len(completed)}")
    print(f"Generation cap: {args.max_completion_tokens} tokens; delay: {args.delay}s")

    retrievers = build_retrievers()
    capacity = CapacityManager(
        service=GroqService(),
        max_concurrent=1,
        local_tpm_limit=6500,
        local_rpm_limit=30,
    )
    generator = AnswerGenerator(groq_service=capacity)

    attempted = 0
    total_pending = sum(
        1 for q in selected for method in METHODS
        if (q["id"], method) not in completed
    )

    for question in selected:
        print(f"\nQuestion: {question['id']}")
        for method in METHODS:
            key = (question["id"], method)
            if key in completed:
                print(f"  {method}: already completed, skipping")
                continue

            print(f"  Running {method}...")
            passages = []
            try:
                search_kwargs = {"top_k": TOP_K}
                if method == "Hybrid":
                    search_kwargs["candidate_k"] = CANDIDATE_K
                passages = retrievers[method].search(question["question"], **search_kwargs)
                result = generator.generate(
                    question["question"],
                    passages,
                    max_completion_tokens=args.max_completion_tokens,
                )
                row = make_row(question, method, passages, result)
            except Exception as exc:
                print(f"  {type(exc).__name__}: {exc}")
                row = make_error_row(question, method, exc, passages)

            append_result(row)
            attempted += 1
            print(
                f"  Saved {method}: {row['status']} | citation metadata={row['citation_valid']} "
                f"| exact excerpt={row['exact_excerpt_valid']} "
                f"| tokens={row['tokens_in']}/{row['tokens_out']}"
            )

            # Stop the batch on provider/local capacity errors instead of cascading failures.
            if row["status"] in {"rate_limited", "timeout", "error"}:
                print("Stopping this batch after an operational failure; this row remains retryable.")
                print("Capacity snapshot:", capacity.snapshot())
                print(f"Results saved to: {OUTPUT_PATH}")
                return

            if attempted < total_pending and args.delay:
                time.sleep(args.delay)

    latest_after = load_latest_statuses()
    completed_after = sum(status not in RETRYABLE_STATUSES for status in latest_after.values())
    print("\nBatch completed.")
    print(f"New combinations attempted: {attempted}")
    print(f"Non-retryable combinations recorded: {completed_after}")
    print(f"Results saved to: {OUTPUT_PATH}")
    print("Capacity snapshot:", capacity.snapshot())


if __name__ == "__main__":
    main()
