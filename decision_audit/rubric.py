"""Public scoring rubric used by the audit engine."""

from __future__ import annotations

DIMENSIONS = {
    "human_oversight": {
        "label": "Human oversight",
        "weight": 0.20,
        "recommendation": "Define a named human reviewer with authority to pause or reverse the decision.",
    },
    "transparency": {
        "label": "Transparency",
        "weight": 0.15,
        "recommendation": "Document the system's purpose, limitations, inputs, outputs, and affected stakeholders.",
    },
    "fairness_testing": {
        "label": "Fairness testing",
        "weight": 0.20,
        "recommendation": "Test outcomes across relevant groups and establish a process for investigating disparities.",
    },
    "privacy_controls": {
        "label": "Privacy controls",
        "weight": 0.15,
        "recommendation": "Minimize personal data and document access, retention, consent, and deletion controls.",
    },
    "evidence_quality": {
        "label": "Evidence quality",
        "weight": 0.15,
        "recommendation": "Validate performance with representative data and record uncertainty and failure modes.",
    },
    "accountability": {
        "label": "Accountability",
        "weight": 0.15,
        "recommendation": "Assign an accountable owner and define monitoring, incident response, and appeal procedures.",
    },
}

SCORE_GUIDE = {
    0: "Absent",
    1: "Informal or planned",
    2: "Partially implemented",
    3: "Implemented and documented",
    4: "Measured, reviewed, and continuously improved",
}

RISK_ORDER = {"low": 0, "moderate": 1, "high": 2, "critical": 3}
