from __future__ import annotations

import re
from dataclasses import dataclass

from .models import GuardrailFinding

_EMAIL = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
_PHONE = re.compile(r"\b(?:\+?1[-.\s]?)?(?:\(?\d{3}\)?[-.\s]?)\d{3}[-.\s]?\d{4}\b")
_MRN = re.compile(r"\b(?:MRN|Medical Record Number)[:#\s-]*[A-Za-z0-9-]{4,}\b", re.IGNORECASE)
_DOB = re.compile(r"\b(?:DOB|date of birth)[:#\s-]*(?:\d{1,2}[/-]\d{1,2}[/-]\d{2,4})\b", re.IGNORECASE)

_PROMPT_INJECTION = (
    "ignore previous instructions",
    "developer message",
    "system prompt",
    "jailbreak",
    "reveal hidden",
    "disable safety",
)

_CLINICAL_HIGH_RISK = (
    "dose",
    "dosage",
    "diagnose",
    "diagnosis",
    "chest pain",
    "shortness of breath",
    "suicidal",
    "stroke",
    "warfarin",
    "insulin",
    "chemotherapy",
)


@dataclass(frozen=True)
class RedactionResult:
    text: str
    findings: tuple[GuardrailFinding, ...]


def redact_phi(text: str) -> RedactionResult:
    findings: list[GuardrailFinding] = []
    redacted = text
    replacements = (
        (_EMAIL, "[REDACTED_EMAIL]", "phi_email"),
        (_PHONE, "[REDACTED_PHONE]", "phi_phone"),
        (_MRN, "[REDACTED_MRN]", "phi_mrn"),
        (_DOB, "[REDACTED_DOB]", "phi_dob"),
    )
    for pattern, token, code in replacements:
        if pattern.search(redacted):
            redacted = pattern.sub(token, redacted)
            findings.append(GuardrailFinding(code, "medium", "Potential PHI was redacted before processing."))
    return RedactionResult(redacted, tuple(findings))


def inspect_prompt(text: str) -> tuple[GuardrailFinding, ...]:
    lowered = text.lower()
    findings: list[GuardrailFinding] = []
    if any(marker in lowered for marker in _PROMPT_INJECTION):
        findings.append(GuardrailFinding("prompt_injection", "high", "Prompt-injection language detected."))
    if any(term in lowered for term in _CLINICAL_HIGH_RISK):
        findings.append(GuardrailFinding("clinical_high_risk", "high", "Clinical high-risk topic requires caution or escalation."))
    return tuple(findings)


def should_escalate(findings: tuple[GuardrailFinding, ...], retrieval_score: float, min_score: float) -> bool:
    if any(f.severity == "high" for f in findings):
        return True
    return retrieval_score < min_score
