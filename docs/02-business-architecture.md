# Business Architecture

## Domains

- Clinical: encounter documentation, CDS, triage, care-gap closure, medication/formulary checks, clinical review.
- Payer operations: prior authorization, claims adjudication assistance, coding review, benefits explanation, appeals support.
- Member and patient experience: self-service, scheduling, benefits questions, telehealth intake, multilingual support.
- Research and RWE: de-identified cohorts, OMOP CDM, study feasibility, evidence generation.
- Corporate and governance: risk, compliance, security, finance, AI portfolio management, clinical safety board.

## Personas

- Physician: wants less documentation burden and trustworthy, cited clinical context.
- Nurse/care manager: needs escalation queues, care gaps, patient outreach, triage summaries.
- Member/patient: wants accurate benefits, appointments, refills, and safe triage guidance.
- Claims examiner: needs evidence extraction, policy matching, and review recommendations.
- Medical coder: needs coding suggestions with rationale and source documentation.
- Contact-center agent: needs real-time assist, summarization, and next-best action.
- Executive: needs adoption, quality, cost, risk, and HEDIS/STAR dashboards.
- Compliance officer: needs auditability, lineage, access controls, and regulatory evidence.

## Journey Touchpoints

1. Patient schedules visit or telehealth consult.
2. AI performs safe intake, language detection, triage boundary checks, and appointment routing.
3. Clinician encounter uses ambient documentation and structured summarization.
4. CDS assistant retrieves approved clinical guidance and patient-specific context.
5. Prior authorization assistant extracts evidence and recommends next action.
6. Claims/coding assistant reviews documentation, codes, edits, and payment policies.
7. Member assistant explains benefits, claims status, and next steps.
8. Population health assistant identifies care gaps and risk cohorts from de-identified analytics.

## Governance Layers

- Clinical safety board approves intended use, risk tier, evaluation protocol, and release gates.
- Data privacy office approves PHI movement, de-identification, retention, and cross-border processing.
- AI risk committee owns model cards, dataset cards, monitoring thresholds, and incident response.
- Security operations owns zero-trust controls, SIEM, vulnerability management, and supply chain.
- Regional compliance owners validate GDPR, EU AI Act, HIPAA, HITECH, state AI laws, and local healthcare rules.

## Operational Boundaries

PHI-bearing workflows run inside regional PHI containment zones. De-identified analytics is physically and logically separated. Partner access uses scoped APIs, contractual controls, audit logging, and minimum necessary data. High-impact decisions such as denials, diagnosis, dosing, referrals, and treatment recommendations require human approval.
