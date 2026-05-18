# Platform Capability Stack

| Capability | Primary Portable Choice | Managed Alternatives | Portability Interface | Why Selected | Why Not Only Managed |
|---|---|---|---|---|---|
| Foundation model access | LiteLLM + OpenAI-compatible gateway + vLLM for self-hosted models | AWS Bedrock, Azure AI Foundry/OpenAI, Google Vertex AI | REST/OpenAI-compatible API, model router contract | Supports managed, self-hosted, and open-weight routing | One provider cannot satisfy all PHI, cost, latency, and residency needs |
| Agent orchestration | LlamaIndex or LangGraph-style workflow service | Azure AI Agent Service, Vertex Agent Builder, Bedrock Agents | Tool contract, MCP, JSON schema, OpenAPI | Explicit graph nodes make safety gates auditable | Fully managed agents can obscure evaluation and rollback boundaries |
| FHIR and interoperability | HAPI FHIR, NextGen Connect, X12 gateway | AWS HealthLake, Azure Health Data Services, Google Cloud Healthcare API | FHIR R4, HL7 v2, CDA, X12 278/837/835 | Healthcare standards first | Managed FHIR stores help compliance but may create cloud coupling |
| Search and retrieval | OpenSearch/Elasticsearch + pgvector or Qdrant | AWS OpenSearch, Azure AI Search, Vertex AI Search | SQL, REST, vector API, BM25+dense contract | Hybrid search handles policies and clinical text better than dense-only | Managed vector services vary in filtering, reranking, and export behavior |
| Compute | Kubernetes with OCI images | EKS/AKS/GKE, Cloud Run, Azure Container Apps | OCI, Kubernetes API, Helm/Kustomize | Stable for long-running APIs, GPU, service mesh | Serverless is great for bursts but weaker for GPU/session workloads |
| AI inference | vLLM, Triton, TGI, Ray Serve | Bedrock, Azure OpenAI, Vertex AI endpoints | OpenAI-compatible API, model registry | Enables small/medium/local healthcare-tuned models | Frontier APIs are expensive and may not meet all data controls |
| Data lakehouse | Iceberg or Delta on S3-compatible object storage | AWS S3+Glue/Athena, ADLS+Fabric/Synapse, GCS+BigQuery/Dataproc | Parquet, Iceberg/Delta, Trino/Spark SQL | Keeps analytics portable and research-friendly | Proprietary warehouses can trap data/model features |
| Transactional data | PostgreSQL plus selective NewSQL | Aurora, Azure PostgreSQL, AlloyDB, Spanner, CockroachDB | SQL, FHIR API layer | PostgreSQL is operationally familiar and supports pgvector | Distributed NoSQL is not ideal for transactional healthcare consistency by default |
| Streaming | Kafka/Redpanda + schema registry + Debezium | MSK, Confluent Cloud, Event Hubs Kafka, Pub/Sub bridge | Kafka protocol, Avro/JSON Schema | Healthcare events need durable replay and contracts | Native queues alone can fragment event semantics |
| ML platform | MLflow + Kubeflow + Feast | SageMaker, Azure ML, Vertex AI | MLflow model format, OCI images, feature contracts | Portable lifecycle and registry | Managed ML helps productivity but can hide lifecycle evidence |
| Governance and lineage | DataHub/OpenMetadata + OPA + model cards | Purview, Dataplex, DataZone | OpenLineage, OPA policies, metadata APIs | Evidence pack for audits and clinical review | Governance cannot be tied to one cloud if platform is global |
| Identity | OIDC/SAML, SMART-on-FHIR, SPIFFE/SPIRE | Entra ID, AWS IAM Identity Center, Google Cloud Identity | OIDC, SAML, OAuth2, SMART launch | Standards match healthcare SSO needs | Native IAM alone does not cover clinical app launch patterns |
| Observability | OpenTelemetry, Prometheus, Grafana, Langfuse/Arize/WhyLabs | CloudWatch, Azure Monitor, Google Cloud Operations | OTLP, Prometheus metrics | Unified traces from channel to model to retrieval | Cloud-only telemetry weakens portability and cross-cloud operations |
| Security | Vault, service mesh mTLS, OPA, cosign, SBOM | KMS/HSM, Secrets Manager/Key Vault/Secret Manager, Defender/Security Command Center | KMIP where possible, SPIFFE, OPA, Sigstore | Portable controls with cloud crypto integration | Security must map to regional compliance and enterprise SOC tooling |

## Scaling, HA, And Monitoring By Component

- APIs and orchestration: horizontal pod autoscaling, multi-AZ, p95/p99 latency and error budget monitoring.
- Inference: GPU node pools, queue-depth autoscaling, batching, fallback models, token/cost dashboards.
- Retrieval: replicated indexes, freshness SLA, recall monitoring, citation verification, stale-document alerts.
- Eventing: partition planning, consumer lag alerts, replay runbooks, schema compatibility gates.
- Data stores: regional replicas, PITR, encrypted backups, RPO/RTO class per data type.
- Governance: release gates, clinical sign-off, model registry lineage, policy-as-code enforcement.
