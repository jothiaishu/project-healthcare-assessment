from __future__ import annotations

from .audit import InMemoryAuditStore
from .config import DEFAULT_CONFIG, RuntimeConfig
from .guardrails import inspect_prompt, redact_phi, should_escalate
from .models import Answer, AuditRecord, GuardrailFinding
from .retrieval import HybridRetriever
from .sample_data import SAMPLE_DOCUMENTS


class VitalCareAssistant:
    def __init__(self, config: RuntimeConfig = DEFAULT_CONFIG) -> None:
        self.config = config
        self.retriever = HybridRetriever(SAMPLE_DOCUMENTS)
        self.audit = InMemoryAuditStore()

    def answer(
        self,
        prompt: str,
        *,
        user_role: str = "member",
        region: str | None = None,
        specialty: str | None = None,
        plan: str | None = None,
    ) -> Answer:
        region = region or self.config.region
        specialty = specialty or self.config.default_specialty
        plan = plan or self.config.default_plan

        redaction = redact_phi(prompt)
        findings = list(redaction.findings)
        findings.extend(inspect_prompt(redaction.text))

        contexts = self.retriever.search(
            redaction.text,
            region=region,
            specialty=specialty,
            plan=plan,
            limit=self.config.max_context_docs,
        )
        top_score = contexts[0].score if contexts else 0.0
        escalated = should_escalate(tuple(findings), top_score, self.config.min_retrieval_score)
        model_route = self._select_model_route(user_role, escalated, tuple(findings))
        output, citations = self._compose_answer(redaction.text, contexts, escalated)

        if not citations and self.config.require_citations_for_clinical:
            findings.append(GuardrailFinding("missing_citation", "high", "No verified citation was available."))
            escalated = True
            output = "I cannot provide a grounded answer from approved sources. I am escalating this to a qualified reviewer."

        record = AuditRecord(
            user_role=user_role,
            region=region,
            prompt_redacted=redaction.text,
            retrieved_source_ids=[ctx.document.source_id for ctx in contexts],
            model_route=model_route,
            output=output,
            findings=findings,
            escalated=escalated,
            metadata={"specialty": specialty, "plan": plan, "top_retrieval_score": round(top_score, 4)},
        )
        self.audit.append(record)
        return Answer(record.request_id, output, tuple(citations), escalated, tuple(findings), model_route)

    def _select_model_route(self, user_role: str, escalated: bool, findings: tuple[GuardrailFinding, ...]) -> str:
        if escalated or any(f.code == "clinical_high_risk" for f in findings):
            return "local-safety-model + human-review"
        if user_role in {"physician", "nurse", "claims_examiner"}:
            return "phi-approved-medium-model"
        return "low-cost-member-service-model"

    def _compose_answer(self, prompt: str, contexts, escalated: bool) -> tuple[str, list[str]]:
        if not contexts:
            return "I could not find approved source material for this request. A human reviewer should handle it.", []

        citations = [ctx.document.source_id for ctx in contexts]
        if escalated:
            return (
                "This request touches a high-risk or low-confidence healthcare area. Based on approved policy, "
                "the safe response is to escalate to licensed clinical or authorized operations staff before action.",
                citations,
            )

        best = contexts[0].document
        return (
            f"Based on approved VitalCare source '{best.title}', the relevant guidance is: {best.body}",
            citations,
        )
