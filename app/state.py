
from typing import Any, TypedDict


class RelayState(TypedDict, total=False):
    # Incoming request
    question: str
    original_question: str

    # Retrieval
    search_query: str
    retrieved_chunks: list[dict[str, Any]]
    retrieval_method: str

    # Evidence assessment and refinement
    evidence_sufficient: bool
    refinement_attempts: int
    max_refinement_attempts: int
    decision: str

    # Generated answer
    answer: str
    citations: list[dict[str, Any]]
    insufficient_evidence: bool

    # Verification
    citation_valid: bool
    verification_passed: bool
    verification_errors: list[str]

    # Execution status
    status: str
    error: str | None

    # Instrumentation
    telemetry: dict[str, Any]
    model_calls: int
    capacity_mode: str
