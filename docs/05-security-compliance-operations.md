# Security, Compliance, And Operations

## Regulatory Alignment

The platform is designed for HIPAA Security and Privacy Rules, HITECH breach accountability, GDPR data minimization and subject rights, SOC 2 Type II controls, HITRUST CSF readiness, and FDA SaMD/GMLP awareness for clinically consequential use cases. Clinical CDS functionality is classified by intended use before release. Anything that could influence diagnosis, dosing, treatment, triage, denial, or referral requires documented clinical validation and human oversight.

## Data Residency And PHI Protection

- Regional PHI zones for US, EU, and APAC.
- Separate control plane and data plane where feasible.
- No cross-border PHI movement without approved legal mechanism and technical enforcement.
- Tokenization and de-identification at ingest when analytics does not require identifiable data.
- Safe Harbor or Expert Determination depending on research/analytics use case.
- Prompt and response logging stores redacted text by default; PHI-bearing traces require privileged audited access.

## Security Controls

- OIDC/SAML federation with clinician SSO and SMART-on-FHIR launch.
- RBAC/ABAC with purpose-of-use, patient relationship, region, data class, and emergency break-glass attributes.
- Break-glass access is time-limited, justified, alerted, and reviewed.
- mTLS service mesh, SPIFFE workload identity, private endpoints, network segmentation, and egress allowlists.
- Customer-managed keys for PHI where mandated; envelope encryption for object, database, and backup layers.
- Vault or cloud-native secret manager with short-lived credentials.
- Signed OCI images, SBOMs, dependency scanning, admission control, and model/dataset provenance.

## Reliability

Availability targets:

- 99.99% for clinical pathways.
- 99.95% for member-facing channels.

Strategy:

- Multi-AZ active-active within a region.
- Multi-region active-active for stateless member services where data residency allows.
- Active-passive or regional-isolated failover for PHI workloads with residency constraints.
- Graceful degradation from generative answer to cached approved answer, deterministic workflow, or human handoff.
- Chaos testing for event-stream lag, model-provider failure, vector index outage, and regional loss.

RPO/RTO classes:

| Data Class | RPO | RTO | Notes |
|---|---:|---:|---|
| Active clinical encounter | Near-zero to 5 min | 15-30 min | Local autosave and regional replication where lawful |
| Audit and lineage | Near-zero | 30 min | Immutable append-only store preferred |
| Claims/prior auth | 15 min | 1-4 hr | Queue replay and idempotent processors |
| Member conversation | 15 min | 1 hr | Preserve transcript and escalation status |
| Analytics/de-identified | 24 hr | 24-48 hr | Rebuildable from source systems |
| Observability telemetry | 1 hr | 4 hr | Not system of record |

## Cost Optimization

Major cost drivers are tokens, GPUs, vector indexes, data egress, observability volume, clinical evaluation, and repeated embedding refresh. Controls include model routing, prompt compression, context pruning, semantic cache, embedding cache, response cache for non-PHI content, GPU batching, quantization, showback/chargeback, and per-feature unit economics.

## Monitoring

- OpenTelemetry traces across channel, API, orchestration, retrieval, model, guardrail, and EHR/write-back steps.
- LLM metrics: prompt tokens, completion tokens, latency, refusal rate, escalation rate, groundedness, citation verification, safety flags, cost per task.
- Clinical metrics: override rate, reviewer disagreement, unsafe-output near misses, stale guideline alerts.
- Operations metrics: GPU utilization, queue depth, Kafka lag, FHIR API latency, index freshness, provider rate-limit events.
