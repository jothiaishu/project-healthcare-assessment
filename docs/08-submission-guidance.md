# Submission Guidance

## How To Present This Assessment

Lead with business judgment, then architecture, then tradeoffs. The reviewer wants to see that you can make decisions under ambiguity in a regulated healthcare environment.

Recommended submission order:

1. Executive summary
2. Business architecture diagram and explanation
3. Logical architecture diagram and explanation
4. Deployment architecture diagram and platform stack table
5. AI/GenAI strategy with RAG, model routing, responsible AI, and HITL
6. Security, privacy, compliance, and operations
7. Roadmap and risk register
8. Mandatory critical-thinking responses

## Speaking Notes

Use this framing:

"My design treats AI as a governed clinical and operational capability, not just a model integration. The architecture is cloud-agnostic at the control points that matter: FHIR, Kafka, OCI/Kubernetes, OpenTelemetry, SQL, open table formats, OIDC/SAML, SMART-on-FHIR, and model-router APIs. I still use managed services where they reduce regulated operational risk, but every managed choice sits behind an interface that gives VitalCare an exit path."

## Avoid These Mistakes

- Do not say one LLM handles all workflows.
- Do not allow autonomous denials, dosing, diagnosis, or treatment changes.
- Do not ignore data residency or PHI logging.
- Do not make vector search sound perfect; discuss recall, drift, and staleness.
- Do not present cloud agnostic as anti-managed-service. The right stance is pragmatic portability.

## Personalization Tips

Before submission, add 2-3 sentences in your own voice about your architecture leadership style. For example, mention how you would run clinical validation workshops, build trust with clinicians, or partner with security/compliance teams. That small human layer helps the deliverable feel like your work.
