from dataclasses import dataclass


@dataclass(frozen=True)
class RuntimeConfig:
    region: str = "US"
    default_plan: str = "Commercial"
    default_specialty: str = "primary_care"
    min_retrieval_score: float = 0.18
    max_context_docs: int = 3
    require_citations_for_clinical: bool = True


DEFAULT_CONFIG = RuntimeConfig()
