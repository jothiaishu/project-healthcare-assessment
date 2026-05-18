from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any
from uuid import uuid4


@dataclass(frozen=True)
class SourceDocument:
    source_id: str
    title: str
    body: str
    region: str
    specialty: str
    plan: str
    effective_date: str
    authority: str
    tags: tuple[str, ...] = ()


@dataclass(frozen=True)
class RetrievedContext:
    document: SourceDocument
    score: float
    matched_terms: tuple[str, ...]


@dataclass(frozen=True)
class GuardrailFinding:
    code: str
    severity: str
    message: str


@dataclass
class AuditRecord:
    request_id: str = field(default_factory=lambda: str(uuid4()))
    created_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    user_role: str = "unknown"
    region: str = "US"
    prompt_redacted: str = ""
    retrieved_source_ids: list[str] = field(default_factory=list)
    model_route: str = "not_selected"
    output: str = ""
    findings: list[GuardrailFinding] = field(default_factory=list)
    escalated: bool = False
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class Answer:
    request_id: str
    text: str
    citations: tuple[str, ...]
    escalated: bool
    findings: tuple[GuardrailFinding, ...]
    model_route: str
