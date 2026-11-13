import json
from typing import Any

from pydantic import BaseModel, Field, ValidationError, field_validator

from app.services.groq_client import GroqService, GroqRequestError


class Citation(BaseModel):
    chunk_id: str
    paper_id: str
    version: str
    page: int
    supporting_text: str = Field(
        description="A short verbatim excerpt copied from the cited passage."
    )

    @field_validator("version", mode="before")
    @classmethod
    def normalize_version(cls, value):
        return str(value)


class GroundedAnswer(BaseModel):
    answer: str
    citations: list[Citation]
    insufficient_evidence: bool


class AnswerGenerator:
    """Generate concise answers grounded only in retrieved research passages."""

    def __init__(self, groq_service=None):
        self.groq = groq_service or GroqService()

    @staticmethod
    def _format_passages(passages: list[dict[str, Any]]) -> str:
        formatted = []
        for passage in passages:
            formatted.append({
                "chunk_id": passage["chunk_id"],
                "paper_id": passage["paper_id"],
                "version": passage["version"],
                "title": passage["title"],
                "page": passage["page"],
                "text": passage["text"],
            })
        return json.dumps(formatted, ensure_ascii=False)

    def generate(
        self,
        question: str,
        passages: list[dict[str, Any]],
        max_completion_tokens: int = 1200,
    ) -> dict[str, Any]:
        if not question.strip():
            raise ValueError("Question cannot be empty.")

        if not passages:
            return {
                "answer": "I don't have enough retrieved evidence to answer this question.",
                "citations": [],
                "insufficient_evidence": True,
                "citation_valid": True,
                "invalid_citations": [],
                "latency_ms": None,
                "tokens_in": None,
                "tokens_out": None,
                "model": None,
                "request_id": None,
                "finish_reason": None,
                "rate_limits": {},
                "status_code": None,
                "status": "refused",
            }

        allowed_chunk_ids = {p["chunk_id"] for p in passages}

        system_prompt = """You are a concise research-paper question-answering system.
Use ONLY the supplied retrieved passages. Do not use outside knowledge.

OUTPUT RULES (follow exactly):
- Return one valid JSON object only. No markdown, preamble, or explanation outside JSON.
- The answer must be 2-4 short sentences and no more than 90 words.
- Answer only the specific question. Do not add background, a conclusion, or repeated claims.
- Use at most 2 citations, and cite every factual claim.
- Each supporting_text must be a verbatim, contiguous excerpt copied from its cited passage, no more than 18 words.
- Copy chunk_id, paper_id, version, and page exactly from the passage.
- Do not paraphrase supporting_text. Do not combine text from separate parts of a passage.
- If the passages do not directly support the answer, return a brief refusal with insufficient_evidence=true and citations=[].
- Do not invent facts or citations.

Required JSON schema:
{"answer":"...","citations":[{"chunk_id":"...","paper_id":"...","version":"...","page":1,"supporting_text":"..."}],"insufficient_evidence":false}

For a refusal, use the same keys, with citations=[] and insufficient_evidence=true.
"""

        user_prompt = (
            f"QUESTION:\n{question}\n\n"
            f"RETRIEVED PASSAGES:\n{self._format_passages(passages)}\n\n"
            "Answer in at most 90 words. Return JSON only."
        )

        try:
            result = self.groq.generate(
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
                max_completion_tokens=max_completion_tokens,
            )
        except GroqRequestError as exc:
            status_code = getattr(exc, "status_code", None)
            return {
                "answer": (
                    "The research service is temporarily rate-limited. "
                    "Please retry after the provider reset interval."
                    if status_code == 429
                    else "The research service encountered an error."
                ),
                "citations": [],
                "insufficient_evidence": None,
                "citation_valid": False,
                "invalid_citations": [],
                "status": "rate_limited" if status_code == 429 else "error",
                "latency_ms": None,
                "tokens_in": None,
                "tokens_out": None,
                "model": None,
                "request_id": None,
                "finish_reason": None,
                "rate_limits": getattr(exc, "headers", {}) or {},
                "status_code": status_code,
            }

        raw_answer = result["answer"]
        telemetry = {
            "latency_ms": result["total_ms"],
            "tokens_in": result["tokens_in"],
            "tokens_out": result["tokens_out"],
            "model": result["model"],
            "request_id": result["request_id"],
            "finish_reason": result["finish_reason"],
            "rate_limits": result["rate_limits"],
            "status_code": result["status_code"],
        }

        if result["finish_reason"] == "length":
            return {
                "answer": raw_answer,
                "citations": [],
                "insufficient_evidence": None,
                "citation_valid": False,
                "invalid_citations": [],
                "status": "truncated",
                **telemetry,
            }

        try:
            parsed = GroundedAnswer.model_validate_json(raw_answer)
        except ValidationError as exc:
            return {
                "answer": raw_answer,
                "citations": [],
                "insufficient_evidence": None,
                "citation_valid": False,
                "invalid_citations": [],
                "validation_error": str(exc),
                "status": "invalid_output",
                **telemetry,
            }

        invalid_citations = [
            citation.chunk_id
            for citation in parsed.citations
            if citation.chunk_id not in allowed_chunk_ids
        ]

        # A substantive answer without citations is not grounded.
        if not parsed.insufficient_evidence and not parsed.citations:
            invalid_citations.append("missing_citations")

        citation_valid = not invalid_citations
        if not citation_valid:
            status = "invalid_citation"
        elif parsed.insufficient_evidence:
            status = "refused"
        else:
            status = "ok"

        return {
            "answer": parsed.answer,
            "citations": [citation.model_dump() for citation in parsed.citations],
            "insufficient_evidence": parsed.insufficient_evidence,
            "citation_valid": citation_valid,
            "invalid_citations": invalid_citations,
            "status": status,
            **telemetry,
        }
