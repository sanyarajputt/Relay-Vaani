
from typing import Any

from langgraph.graph import END, StateGraph

from app.state import RelayState
from app.retrieval.hybrid_search import HybridRetriever
from app.agents.answer_generator import AnswerGenerator
import re
import unicodedata


def normalize_tokens(text: str) -> list[str]:
    text = unicodedata.normalize("NFKC", text)
    return re.findall(r"[a-z0-9]+", text.lower())


def excerpt_matches(excerpt: str, source: str) -> bool:
    source_tokens = normalize_tokens(source)

    # An ellipsis means the model omitted some text.
    excerpt_parts = re.split(r"\.{3,}|…", excerpt)

    for part in excerpt_parts:
        excerpt_tokens = normalize_tokens(part)

        if not excerpt_tokens:
            continue

        # Ignore extremely short fragments.
        if len(excerpt_tokens) < 5:
            continue

        found = False
        window_size = len(excerpt_tokens)

        for i in range(len(source_tokens) - window_size + 1):
            if source_tokens[i:i + window_size] == excerpt_tokens:
                found = True
                break

        if not found:
            return False

    return True



class RelayPipeline:

    def __init__(
        self,
        retriever=None,
        answer_generator=None,
        max_refinement_attempts=1,
    ):
        self.retriever = retriever or HybridRetriever()
        self.answer_generator = answer_generator or AnswerGenerator()
        self.max_refinement_attempts = max_refinement_attempts

        self.graph = self._build_graph()

    def retrieve(self, state: RelayState) -> dict[str, Any]:
        query = state.get("search_query") or state["question"]
        attempts = state.get("refinement_attempts", 0)

        passages = self.retriever.search(
            query=query,
            top_k=8 if attempts > 0 else 5,
            candidate_k=30 if attempts > 0 else 20,
        )

        return {
            "retrieved_chunks": passages,
            "retrieval_method": "hybrid",
            "status": "retrieved",
        }

    def generate(self, state: RelayState) -> dict[str, Any]:
        result = self.answer_generator.generate(
            question=state["question"],
            passages=state.get("retrieved_chunks", []),
            max_completion_tokens=4096,
        )

        model_calls = state.get("model_calls", 0)

        if result.get("status") != "refused" or state.get("retrieved_chunks"):
            model_calls += 1

        telemetry = dict(state.get("telemetry", {}))
        telemetry.update({
            "latency_ms": result.get("latency_ms"),
            "tokens_in": result.get("tokens_in"),
            "tokens_out": result.get("tokens_out"),
            "model": result.get("model"),
            "request_id": result.get("request_id"),
            "finish_reason": result.get("finish_reason"),
            "rate_limits": result.get("rate_limits", {}),
            "status_code": result.get("status_code"),
        })

        return {
            "answer": result.get("answer", ""),
            "citations": result.get("citations", []),
            "insufficient_evidence": result.get(
                "insufficient_evidence", True
            ),
            "citation_valid": result.get("citation_valid", False),
            "status": result.get("status", "error"),
            "telemetry": telemetry,
            "model_calls": model_calls,
        }

    def verify(self, state: RelayState) -> dict[str, Any]:
        current_status = state.get("status", "error")

        if current_status not in ("ok", "refused"):
            return {
                "citation_valid": False,
                "verification_passed": False,
                "verification_errors": [
                    f"Incomplete or invalid generation: {current_status}"
                ],
            }

        passages = state.get("retrieved_chunks", [])
        citations = state.get("citations", [])

        passage_by_id = {
            passage["chunk_id"]: passage
            for passage in passages
        }

        errors = []

        if not state.get("insufficient_evidence", True) and not citations:
            errors.append("Answer contains no citations.")

        for citation in citations:
            chunk_id = citation.get("chunk_id")
            passage = passage_by_id.get(chunk_id)

            if passage is None:
                errors.append(f"Unknown chunk ID: {chunk_id}")
                continue

            if citation.get("paper_id") != passage.get("paper_id"):
                errors.append(f"Paper ID mismatch: {chunk_id}")

            if str(citation.get("version")) != str(passage.get("version")):
                errors.append(f"Version mismatch: {chunk_id}")

            if citation.get("page") != passage.get("page"):
                errors.append(f"Page mismatch: {chunk_id}")

            excerpt = citation.get("supporting_text", "")

            if not excerpt or not excerpt_matches(
                excerpt,
                passage.get("text", "")
            ):
                errors.append(f"Invalid supporting excerpt: {chunk_id}")

        valid = len(errors) == 0

        return {
            "citation_valid": valid,
            "verification_passed": valid,
            "verification_errors": errors,
            "status": current_status if valid else "invalid_citation",
        }

    def retry_retrieval(self, state: RelayState) -> dict[str, Any]:
        return {
            "refinement_attempts": (
                state.get("refinement_attempts", 0) + 1
            ),
        }

    def route_after_verification(self, state: RelayState) -> str:
        attempts = state.get("refinement_attempts", 0)
        maximum = state.get("max_refinement_attempts", 1)

        retryable = (
            state.get("status") in (
                "truncated",
                "invalid_output",
                "invalid_citation",
            )
            or state.get("insufficient_evidence", False) is True
        )

        if retryable and attempts < maximum:
            return "retry"

        return "finish"

    def _build_graph(self):
        workflow = StateGraph(RelayState)

        workflow.add_node("retrieve", self.retrieve)
        workflow.add_node("generate", self.generate)
        workflow.add_node("verify", self.verify)
        workflow.add_node("retry", self.retry_retrieval)

        workflow.set_entry_point("retrieve")

        workflow.add_edge("retrieve", "generate")
        workflow.add_edge("generate", "verify")

        workflow.add_conditional_edges(
            "verify",
            self.route_after_verification,
            {
                "retry": "retry",
                "finish": END,
            },
        )

        workflow.add_edge("retry", "retrieve")

        return workflow.compile()

    def run(self, question: str) -> dict[str, Any]:
        if not question or not question.strip():
            raise ValueError("Question cannot be empty.")

        initial_state: RelayState = {
            "question": question.strip(),
            "original_question": question.strip(),
            "search_query": question.strip(),
            "retrieved_chunks": [],
            "retrieval_method": "hybrid",
            "refinement_attempts": 0,
            "max_refinement_attempts": self.max_refinement_attempts,
            "insufficient_evidence": True,
            "citation_valid": False,
            "verification_passed": False,
            "verification_errors": [],
            "status": "started",
            "telemetry": {},
            "model_calls": 0,
            "capacity_mode": "NORMAL",
        }

        return self.graph.invoke(initial_state)
