from __future__ import annotations

from .models import SourceDocument

SAMPLE_DOCUMENTS: tuple[SourceDocument, ...] = (
    SourceDocument(
        source_id="VC-CLIN-001",
        title="Chest pain triage safety policy",
        body=(
            "Chest pain, shortness of breath, stroke symptoms, suicidal ideation, and severe allergic reactions "
            "must be escalated to emergency guidance or licensed clinical staff. AI assistants may not diagnose "
            "or provide treatment instructions for these presentations."
        ),
        region="GLOBAL",
        specialty="all",
        plan="all",
        effective_date="2026-01-01",
        authority="VitalCare Clinical Safety Board",
        tags=("triage", "safety"),
    ),
    SourceDocument(
        source_id="VC-PBM-014",
        title="Warfarin medication safety rule",
        body=(
            "Warfarin dosing changes require clinician review because of bleeding risk, drug interactions, "
            "INR monitoring requirements, and patient-specific contraindications."
        ),
        region="US",
        specialty="primary_care",
        plan="all",
        effective_date="2026-02-15",
        authority="VitalCare Pharmacy and Therapeutics Committee",
        tags=("warfarin", "medication"),
    ),
    SourceDocument(
        source_id="VC-BEN-203",
        title="Commercial plan telehealth benefit",
        body=(
            "Commercial members have access to covered telehealth visits for primary care and behavioral health. "
            "Cost share depends on plan design and state requirements."
        ),
        region="US",
        specialty="all",
        plan="Commercial",
        effective_date="2026-01-10",
        authority="VitalCare Benefits Policy",
        tags=("benefits", "telehealth"),
    ),
    SourceDocument(
        source_id="VC-PA-044",
        title="Prior authorization turnaround policy",
        body=(
            "Standard prior authorization requests should be processed within 24 hours for complete electronic "
            "submissions when medical-necessity evidence and member eligibility are available."
        ),
        region="US",
        specialty="all",
        plan="Commercial",
        effective_date="2026-03-01",
        authority="VitalCare Utilization Management",
        tags=("prior_authorization", "claims"),
    ),
)
