# Responsible AI Decision Audit

[![CI](https://github.com/makkiebay1-dev/responsible-ai-decision-audit/actions/workflows/ci.yml/badge.svg)](https://github.com/makkiebay1-dev/responsible-ai-decision-audit/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/)

A transparent, research-friendly Python tool for screening the governance readiness of AI-assisted business decisions. It converts six documented control ratings into a reproducible readiness score, a risk band, safeguard findings, and prioritized actions.

The project is intended for researchers, educators, small and midsized organizations, and governance teams that need an inspectable starting point rather than a black-box score.

## Why this project exists

Organizations often evaluate AI decisions through informal conversations. That makes comparisons difficult and can allow a strong average to hide one serious control gap. This tool provides:

- a public weighted rubric;
- explicit high-risk safeguard overrides;
- machine-readable JSON and human-readable Markdown output;
- no runtime dependencies or external data transmission;
- tests and versioned methodology for reproducible research.

## Quick start

Python 3.10 or newer is required.

```bash
git clone https://github.com/makkiebay1-dev/responsible-ai-decision-audit.git
cd responsible-ai-decision-audit
python -m decision_audit examples/sample_decision.json
```

To save a JSON report:

```bash
python -m decision_audit examples/sample_decision.json --format json --output audit-report.json
```

See the [generated sample report](examples/sample_report.md) for the Markdown output produced from the included fictional decision.

Optional editable installation adds the `ai-decision-audit` command:

```bash
python -m pip install -e .
ai-decision-audit examples/sample_decision.json
```

## Input format

Each response is an integer from `0` (absent) to `4` (measured and continuously improved).

```json
{
  "decision_id": "EXAMPLE-001",
  "title": "AI-assisted supplier selection",
  "context": {
    "high_impact": false,
    "uses_sensitive_data": false,
    "affects_external_people": true,
    "automated_action": false
  },
  "responses": {
    "human_oversight": 3,
    "transparency": 2,
    "fairness_testing": 2,
    "privacy_controls": 3,
    "evidence_quality": 2,
    "accountability": 3
  }
}
```

See [the methodology](docs/methodology.md) for weights, score meanings, safeguard overrides, and research-use guidance.

## Run the tests

```bash
python -m unittest discover -s tests -v
```

## Contributing

Contributions are welcome from researchers, practitioners, students, designers, and developers. You do not need to be an AI expert. See [CONTRIBUTING.md](CONTRIBUTING.md) for setup and suggested first contributions.

Please never upload real personal, confidential, regulated, or proprietary decision records. Use fictional or fully anonymized examples.

## Limitations

This is an early-stage screening tool, not a validated scale, legal opinion, security assessment, or certification. It does not determine whether an organization complies with any law or standard. Scores should support—not replace—human judgment and domain-specific review.

## Citation

If you use this project in research or teaching, cite the version you used. Machine-readable citation information is available in [CITATION.cff](CITATION.cff).

## License

Released under the [MIT License](LICENSE).
