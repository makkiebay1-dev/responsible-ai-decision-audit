import json
import tempfile
import unittest
from pathlib import Path

from decision_audit.audit import AuditValidationError, audit_decision, render_markdown
from decision_audit.cli import main


def complete_record(**overrides):
    record = {
        "decision_id": "TEST-1",
        "title": "Test decision",
        "context": {},
        "responses": {
            "human_oversight": 3,
            "transparency": 3,
            "fairness_testing": 3,
            "privacy_controls": 3,
            "evidence_quality": 3,
            "accountability": 3,
        },
    }
    record.update(overrides)
    return record


class AuditTests(unittest.TestCase):
    def test_weighted_score_and_band(self):
        report = audit_decision(complete_record())
        self.assertEqual(report["readiness_score"], 75.0)
        self.assertEqual(report["risk_band"], "moderate")

    def test_high_impact_fairness_gap_forces_critical_risk(self):
        record = complete_record(context={"high_impact": True})
        record["responses"]["fairness_testing"] = 1
        report = audit_decision(record)
        self.assertEqual(report["risk_band"], "critical")
        self.assertIn("High-impact use lacks adequate fairness testing.", report["safeguard_findings"])

    def test_automated_action_without_oversight_forces_critical_risk(self):
        record = complete_record(context={"automated_action": True})
        record["responses"]["human_oversight"] = 0
        self.assertEqual(audit_decision(record)["risk_band"], "critical")

    def test_rejects_out_of_range_score(self):
        record = complete_record()
        record["responses"]["transparency"] = 5
        with self.assertRaises(AuditValidationError):
            audit_decision(record)

    def test_rejects_missing_dimension(self):
        record = complete_record()
        del record["responses"]["accountability"]
        with self.assertRaises(AuditValidationError):
            audit_decision(record)

    def test_markdown_contains_key_results(self):
        markdown = render_markdown(audit_decision(complete_record()))
        self.assertIn("Governance readiness", markdown)
        self.assertIn("MODERATE", markdown)
        self.assertIn("Human oversight", markdown)

    def test_cli_writes_json_report(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "input.json"
            output = Path(directory) / "report.json"
            source.write_text(json.dumps(complete_record()), encoding="utf-8")
            self.assertEqual(main([str(source), "--format", "json", "--output", str(output)]), 0)
            report = json.loads(output.read_text(encoding="utf-8"))
            self.assertEqual(report["decision_id"], "TEST-1")


if __name__ == "__main__":
    unittest.main()
