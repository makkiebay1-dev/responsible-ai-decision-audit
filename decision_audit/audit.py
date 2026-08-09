"""Core audit calculation and reporting."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

from .rubric import DIMENSIONS, RISK_ORDER, SCORE_GUIDE


class AuditValidationError(ValueError):
    """Raised when an audit record does not follow the public schema."""


def _validate(record: dict[str, Any]) -> None:
    if not isinstance(record, dict):
        raise AuditValidationError("The audit record must be a JSON object.")

    for field in ("decision_id", "title", "responses"):
        if field not in record:
            raise AuditValidationError(f"Missing required field: {field}")

    responses = record["responses"]
    if not isinstance(responses, dict):
        raise AuditValidationError("responses must be a JSON object.")

    missing = [key for key in DIMENSIONS if key not in responses]
    unknown = [key for key in responses if key not in DIMENSIONS]
    if missing:
        raise AuditValidationError("Missing response dimensions: " + ", ".join(missing))
    if unknown:
        raise AuditValidationError("Unknown response dimensions: " + ", ".join(unknown))

    for key, value in responses.items():
        if isinstance(value, bool) or not isinstance(value, int) or not 0 <= value <= 4:
            raise AuditValidationError(f"{key} must be an integer from 0 to 4.")

    context = record.get("context", {})
    if not isinstance(context, dict):
        raise AuditValidationError("context must be a JSON object when provided.")
    for flag in ("high_impact", "uses_sensitive_data", "affects_external_people", "automated_action"):
        if flag in context and not isinstance(context[flag], bool):
            raise AuditValidationError(f"context.{flag} must be true or false.")


def _base_risk(readiness_score: float) -> str:
    if readiness_score >= 80:
        return "low"
    if readiness_score >= 60:
        return "moderate"
    if readiness_score >= 40:
        return "high"
    return "critical"


def _raise_risk(current: str, minimum: str) -> str:
    return minimum if RISK_ORDER[minimum] > RISK_ORDER[current] else current


def audit_decision(record: dict[str, Any]) -> dict[str, Any]:
    """Validate and audit one AI-assisted decision record.

    The readiness score is a weighted percentage. Risk safeguards can raise the
    final risk band when a serious control gap is present; they never lower it.
    """

    _validate(record)
    responses: dict[str, int] = record["responses"]
    context: dict[str, bool] = record.get("context", {})

    readiness_score = round(
        sum((responses[key] / 4) * config["weight"] for key, config in DIMENSIONS.items()) * 100,
        1,
    )
    risk = _base_risk(readiness_score)
    safeguards: list[str] = []

    if context.get("automated_action") and responses["human_oversight"] < 2:
        risk = _raise_risk(risk, "critical")
        safeguards.append("Automated action lacks adequate human oversight.")
    if context.get("high_impact") and responses["fairness_testing"] < 2:
        risk = _raise_risk(risk, "critical")
        safeguards.append("High-impact use lacks adequate fairness testing.")
    if context.get("uses_sensitive_data") and responses["privacy_controls"] < 2:
        risk = _raise_risk(risk, "critical")
        safeguards.append("Sensitive-data use lacks adequate privacy controls.")
    if context.get("affects_external_people") and responses["accountability"] < 2:
        risk = _raise_risk(risk, "high")
        safeguards.append("Externally affected people lack adequate accountability or appeal controls.")

    dimensions = []
    for key, config in DIMENSIONS.items():
        score = responses[key]
        dimensions.append(
            {
                "key": key,
                "label": config["label"],
                "score": score,
                "score_label": SCORE_GUIDE[score],
                "weight": config["weight"],
                "recommendation": config["recommendation"] if score < 3 else None,
            }
        )

    priority_actions = [
        item["recommendation"]
        for item in sorted(dimensions, key=lambda item: (item["score"], -item["weight"]))
        if item["recommendation"] is not None
    ][:3]

    return {
        "schema_version": "1.0",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "decision_id": str(record["decision_id"]),
        "title": str(record["title"]),
        "readiness_score": readiness_score,
        "risk_band": risk,
        "dimensions": dimensions,
        "safeguard_findings": safeguards,
        "priority_actions": priority_actions,
        "notice": (
            "This screening result supports structured discussion. It is not legal advice, "
            "a compliance certification, or a substitute for domain-expert review."
        ),
    }


def render_markdown(report: dict[str, Any]) -> str:
    """Render an audit result as a portable Markdown report."""

    rows = ["| Dimension | Score | Maturity |", "|---|---:|---|"]
    rows.extend(
        f"| {item['label']} | {item['score']}/4 | {item['score_label']} |"
        for item in report["dimensions"]
    )

    safeguards = report["safeguard_findings"] or ["No safeguard override was triggered."]
    actions = report["priority_actions"] or ["Maintain controls and schedule periodic reassessment."]

    return "\n".join(
        [
            f"# Decision audit: {report['title']}",
            "",
            f"- **Decision ID:** `{report['decision_id']}`",
            f"- **Governance readiness:** {report['readiness_score']}/100",
            f"- **Risk band:** **{report['risk_band'].upper()}**",
            "",
            "## Dimension results",
            "",
            *rows,
            "",
            "## Safeguard findings",
            "",
            *[f"- {finding}" for finding in safeguards],
            "",
            "## Priority actions",
            "",
            *[f"{number}. {action}" for number, action in enumerate(actions, 1)],
            "",
            f"> {report['notice']}",
            "",
        ]
    )
