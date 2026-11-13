
import json
from datetime import datetime
from pathlib import Path

from app.retrieval.search import SemanticRetriever
from app.retrieval.bm25_search import BM25Retriever
from app.retrieval.hybrid_search import HybridRetriever


ROOT_DIR = Path(__file__).resolve().parents[2]
QUESTIONS_PATH = ROOT_DIR / "data" / "evaluation" / "questions.json"
REPORT_PATH = ROOT_DIR / "experiments" / "retrieval_evaluation.md"

TOP_K = 5
CANDIDATE_K = 20

METHODS = ("Semantic", "BM25", "Hybrid")


def load_questions():
    """Load and validate the evaluation question bank."""
    if not QUESTIONS_PATH.exists():
        raise FileNotFoundError(
            f"Question bank not found: {QUESTIONS_PATH}"
        )

    with QUESTIONS_PATH.open("r", encoding="utf-8") as file:
        questions = json.load(file)

    if not isinstance(questions, list) or not questions:
        raise ValueError("Question bank must be a non-empty JSON list.")

    required_fields = {
        "id",
        "question",
        "expected_paper",
        "expected_version",
        "support_criteria",
    }

    seen_ids = set()

    for question in questions:
        missing = required_fields - question.keys()

        if missing:
            raise ValueError(
                f"Question {question.get('id', '<unknown>')} "
                f"is missing fields: {missing}"
            )

        if question["id"] in seen_ids:
            raise ValueError(f"Duplicate question ID: {question['id']}")

        seen_ids.add(question["id"])

    return questions


def is_expected_paper(result, question):
    """Check whether a retrieved passage belongs to the expected paper/version."""
    return (
        str(result.get("paper_id")) == str(question["expected_paper"])
        and int(result.get("version", -1)) == int(question["expected_version"])
    )


def reciprocal_rank(results, question):
    """Return reciprocal rank of the first expected-paper result."""
    for rank, result in enumerate(results, start=1):
        if is_expected_paper(result, question):
            return 1 / rank

    return 0.0


def calculate_metrics(question_results):
    """Calculate paper-level retrieval metrics for one method."""
    total = len(question_results)

    if total == 0:
        return {
            "hit_at_1": 0,
            "hit_at_5": 0,
            "mrr": 0,
        }

    hit_at_1 = 0
    hit_at_5 = 0
    reciprocal_ranks = []

    for item in question_results:
        results = item["results"]
        question = item["question"]

        if results and is_expected_paper(results[0], question):
            hit_at_1 += 1

        if any(
            is_expected_paper(result, question)
            for result in results[:TOP_K]
        ):
            hit_at_5 += 1

        reciprocal_ranks.append(
            reciprocal_rank(results, question)
        )

    return {
        "hit_at_1": hit_at_1 / total,
        "hit_at_5": hit_at_5 / total,
        "mrr": sum(reciprocal_ranks) / total,
    }


def run_retrieval(semantic, bm25, hybrid, question):
    """Run one question through all three retrieval methods."""
    query = question["question"]

    semantic_results = semantic.search(query, top_k=TOP_K)
    bm25_results = bm25.search(query, top_k=TOP_K)
    hybrid_results = hybrid.search(
        query,
        top_k=TOP_K,
        candidate_k=CANDIDATE_K,
    )

    return {
        "Semantic": semantic_results,
        "BM25": bm25_results,
        "Hybrid": hybrid_results,
    }


def format_score(result, method):
    """Use the method's relevant score field."""
    if method == "Hybrid":
        return result.get("rrf_score", result.get("score", "N/A"))

    return result.get("score", "N/A")


def format_report(questions, all_results):
    """Build the consolidated Markdown evaluation report."""
    lines = []

    lines.append("# Retrieval Evaluation Report")
    lines.append("")
    lines.append(f"- Generated: {datetime.now().astimezone().isoformat(timespec='seconds')}")
    lines.append(f"- Questions: {len(questions)}")
    lines.append(f"- Retrieval methods: {', '.join(METHODS)}")
    lines.append(f"- Results per method: {TOP_K}")
    lines.append(f"- Hybrid candidate pool: {CANDIDATE_K}")
    lines.append(
        "- Ground truth: expected paper ID and exact version from questions.json"
    )
    lines.append("")
    lines.append(
        "> Important: These are paper-level retrieval metrics. "
        "A passage from the expected paper is not automatically "
        "considered relevant evidence."
    )
    lines.append("")

    # Overall comparison
    lines.append("## 1. Overall comparison")
    lines.append("")
    lines.append(
        "| Method | Hit@1 | Hit@5 | MRR |"
    )
    lines.append("|---|---:|---:|---:|")

    for method in METHODS:
        metrics = calculate_metrics(all_results[method])

        lines.append(
            f"| {method} "
            f"| {metrics['hit_at_1']:.2%} "
            f"| {metrics['hit_at_5']:.2%} "
            f"| {metrics['mrr']:.3f} |"
        )

    lines.append("")
    lines.append(
        "Hit@1: expected paper/version appears first. "
        "Hit@5: expected paper/version appears within the first five results. "
        "MRR: mean reciprocal rank of the first expected-paper result."
    )
    lines.append("")

    # Per-question results
    lines.append("## 2. Individual question results")
    lines.append("")

    for question in questions:
        question_id = question["id"]

        lines.append(f"### {question_id}")
        lines.append("")
        lines.append(f"**Question:** {question['question']}")
        lines.append("")
        lines.append(
            f"**Expected source:** {question['expected_paper']} "
            f"(version {question['expected_version']})"
        )
        lines.append("")
        lines.append(
            f"**Support criteria:** {question['support_criteria']}"
        )
        lines.append("")

        for method in METHODS:
            results = next(
                item["results"]
                for item in all_results[method]
                if item["question"]["id"] == question_id
            )

            lines.append(f"#### {method}")
            lines.append("")

            if not results:
                lines.append("No results returned.")
                lines.append("")
                continue

            for rank, result in enumerate(results[:TOP_K], start=1):
                paper_id = result.get("paper_id", "unknown")
                version = result.get("version", "unknown")
                page = result.get("page", "unknown")
                chunk_id = result.get("chunk_id", "unknown")
                score = format_score(result, method)

                expected = is_expected_paper(result, question)
                relevance_label = (
                    "Expected paper/version"
                    if expected
                    else "Other paper/version"
                )

                passage = str(result.get("text", ""))
                passage = " ".join(passage.split())

                if len(passage) > 650:
                    passage = passage[:650] + "..."

                lines.append(
                    f"{rank}. **{paper_id} v{version}, "
                    f"page {page}, chunk {chunk_id}**"
                )
                lines.append(
                    f"   - Score: `{score}`"
                )
                lines.append(
                    f"   - Paper match: {relevance_label}"
                )
                lines.append(
                    f"   - Passage: {passage}"
                )
                lines.append("")

        lines.append("---")
        lines.append("")

    # Per-paper comparison
    lines.append("## 3. Per-paper comparison")
    lines.append("")
    lines.append(
        "Hit@1 and Hit@5 are calculated separately for each expected paper."
    )
    lines.append("")

    paper_ids = sorted({
        str(question["expected_paper"])
        for question in questions
    })

    lines.append(
        "| Expected paper | Method | Questions | Hit@1 | Hit@5 |"
    )
    lines.append("|---|---|---:|---:|---:|")

    for paper_id in paper_ids:
        paper_questions = [
            question for question in questions
            if str(question["expected_paper"]) == paper_id
        ]

        for method in METHODS:
            method_items = [
                item for item in all_results[method]
                if str(item["question"]["expected_paper"]) == paper_id
            ]

            metrics = calculate_metrics(method_items)

            lines.append(
                f"| {paper_id} | {method} | {len(paper_questions)} "
                f"| {metrics['hit_at_1']:.2%} "
                f"| {metrics['hit_at_5']:.2%} |"
            )

    lines.append("")

    # Configuration
    lines.append("## 4. Evaluation configuration")
    lines.append("")
    lines.append(f"- Semantic top_k: {TOP_K}")
    lines.append(f"- BM25 top_k: {TOP_K}")
    lines.append(f"- Hybrid top_k: {TOP_K}")
    lines.append(f"- Hybrid candidate_k: {CANDIDATE_K}")
    lines.append("- Semantic embedding model: all-MiniLM-L6-v2")
    lines.append("- Hybrid fusion: Reciprocal Rank Fusion")
    lines.append("- RRF constant: 60 (configured in HybridRetriever)")
    lines.append("- Chunk size: 192 tokens")
    lines.append("- Chunk overlap: 32 tokens")
    lines.append("")
    lines.append("## 5. Evidence relevance review")
    lines.append("")
    lines.append(
        "The report records expected-paper matches, but does not "
        "automatically grade whether a passage directly supports the "
        "question. That assessment requires checking the retrieved "
        "passage against the support criteria and the original paper."
    )
    lines.append("")

    return "\n".join(lines)


def main():
    print("Loading evaluation questions...")
    questions = load_questions()

    print(f"Loaded {len(questions)} questions.")

    print("\nInitializing retrievers...")
    semantic = SemanticRetriever()
    bm25 = BM25Retriever()
    hybrid = HybridRetriever()

    all_results = {
        method: []
        for method in METHODS
    }

    total_runs = len(questions) * len(METHODS)
    completed_runs = 0

    print("\nStarting evaluation...\n")

    for question in questions:
        print(f"[{question['id']}] {question['question']}")

        results_by_method = run_retrieval(
            semantic,
            bm25,
            hybrid,
            question,
        )

        for method in METHODS:
            all_results[method].append({
                "question": question,
                "results": results_by_method[method],
            })

            completed_runs += 1

        print(
            f"Completed {completed_runs}/{total_runs} retrieval runs.\n"
        )

    print("Generating consolidated report...")

    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)

    report = format_report(questions, all_results)

    REPORT_PATH.write_text(report, encoding="utf-8")

    print("\nEvaluation complete.")
    print(f"Questions evaluated: {len(questions)}")
    print(f"Retrieval runs: {total_runs}")
    print(f"Report saved to: {REPORT_PATH}")


if __name__ == "__main__":
    main()
