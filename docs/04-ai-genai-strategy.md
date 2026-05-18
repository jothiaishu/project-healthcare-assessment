# AI And GenAI Platform Strategy

## RAG Design

Use separate retrieval collections for clinical guidelines, payer policies, formularies, benefit documents, patient education, and operational SOPs. Each document is versioned, jurisdiction-tagged, effective-dated, and tied to an owner.

Chunking strategy:

- Clinical guidelines: structural and hierarchical chunks by section, recommendation, evidence grade, and contraindication. Target 500-900 tokens with 80-120 token overlap.
- Formularies and benefits: table-aware chunks preserving plan, tier, prior-auth rule, effective date, and exception criteria. Target 300-700 tokens.
- Policies and SOPs: semantic chunks aligned to decision rules and escalation paths.
- Encounter notes: short-lived, encounter-scoped chunks with strict PHI zone controls and retention policy.

Embedding strategy:

- Use multilingual embeddings for member-service content across 14+ languages.
- Evaluate biomedical/clinical embeddings for guidelines and specialty content.
- Store model name, dimensionality, tokenizer, source version, and embedding timestamp.
- Refresh on guideline/formulary change, document owner approval, model upgrade, and scheduled drift checks.

Retrieval strategy:

- Hybrid retrieval is the default: BM25 for exact clinical/policy terms plus dense vectors for semantic recall.
- Rerank with a cross-encoder or LLM-based reranker only inside the PHI-approved zone.
- Filter by region, language, specialty, plan, effective date, source authority, and patient/member entitlement.
- For high-risk CDS, retrieval must return verified citations from approved sources or the system refuses/escalates.

Grounding contract:

- The model receives structured context blocks with source id, title, version, effective date, and allowed-use label.
- Output must cite only retrieved sources.
- Citation verifier checks that every citation maps to retrieved text and supports the claim.
- No citation, no clinical recommendation.

Hallucination mitigation:

- Retrieval confidence gates before generation.
- Groundedness score after generation.
- Citation verification and contradiction checks.
- Refusal templates for low evidence, stale policy, high clinical risk, or missing jurisdiction.
- Online monitoring of fabricated citation rate, unsupported-claim rate, and escalation accuracy.

## Model Strategy

Use a portfolio, not one model:

- Small local models: classification, routing, PHI detection, language detection, summarization of low-risk internal text.
- Medium self-hosted/open-weight models: PHI-bearing summarization, coding assistance drafts, deterministic tool orchestration where latency and residency matter.
- Frontier managed models: complex reasoning, multilingual support, low-volume high-value tasks, and scenarios where BAA/regional guarantees are approved.
- Healthcare-tuned models: clinical terminology, guideline summarization, coding/medical necessity evidence extraction, and specialty review support after validation.

Fine-tuning is not the default. Start with prompt engineering, RAG, tool contracts, and evaluation harnesses. Use LoRA/QLoRA or fine-tuning only when stable task examples exist, the output format is repetitive, and validation shows meaningful lift. Never fine-tune on PHI without explicit privacy, consent, retention, and model-isolation controls.

Latency and cost controls:

- Token streaming for clinician-facing UX.
- Speculative decoding for self-hosted inference where supported.
- Short context windows with retrieval compression.
- Semantic cache for non-PHI or de-identified repeated questions.
- Cheapest-fit model routing with frontier fallback for difficult cases.
- Batch embedding and offline refresh for large policy/guideline corpora.

## Responsible AI And Clinical Safety

Safeguards:

- Prompt injection: sanitize retrieved documents, isolate system instructions, strip tool-like instructions from content, and use allow-listed tools.
- Jailbreaks: classify user intent, enforce immutable policy layer, and log blocked attempts.
- Toxicity and abuse: language-specific classifiers and agent escalation.
- Unsafe clinical output: deny autonomous dosing/diagnosis/treatment decisions, require clinician review, and use specialty-specific safety policies.
- Copyright: retrieve from licensed/approved corpora and avoid reproducing long copyrighted text.
- Fabricated citations: citation verifier, retrieval-id binding, and post-generation claim checks.
- PHI leakage: redaction before logs, prompt stores, and analytics; encryption; strict role-scoped access.
- Bias/fairness: stratified evaluation across age, sex, race/ethnicity where legally allowed, language, region, disability, payer type, and socioeconomic proxies.

## Human In The Loop

- Triage: low-risk education can be automated; urgent symptoms route to nurse/clinician or emergency instructions.
- Prior auth: AI extracts evidence and suggests recommendation; denial or approval-impacting decisions require licensed/authorized reviewer.
- CDS: AI provides cited context; clinician decides and signs.
- Coding/claims: AI suggests edits; human approves changes with financial or compliance impact.
- Audit trail stores prompt id, model id, prompt version, retrieval index version, cited sources, output, confidence, reviewer, final action, and downstream system update.
