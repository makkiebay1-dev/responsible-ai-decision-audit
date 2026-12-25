# Why a small purchase can trigger a high risk band

In this fictional example, a community arts group needs 50 posters for a single exhibition. A tool ranks print shops by published price, paper size and turnaround. A buyer checks the full list and can invite any shop to quote.

## Context flags

| Flag | Value | Reason |
|---|---|---|
| `high_impact` | `false` | This small order has no bearing on eligibility for future contracts. |
| `uses_sensitive_data` | `false` | The tool reads public catalog entries without contact details or customer records. |
| `affects_external_people` | `true` | Independent printers may miss the chance to bid if the buyer follows the shortlist. |
| `automated_action` | `false` | Only the buyer can send invitations or place the order. |

## Reading the result

The group documents buyer review, ranking criteria, catalog retention and checks against past quotes. It has compared rankings by shop size but has yet to investigate differences. Nobody owns complaints, so a printer whose price was misread has no clear way to request a correction.

The [input](procurement_decision.json) scores 62.5, which falls in the moderate range. The [report](procurement_report.md) shows **high** risk because external people are affected and accountability scores only 1. The [safeguard](../docs/methodology.md#safeguard-overrides) raises the band without changing the score.

To reproduce the report, run this command from the repository root.

```sh
python -m decision_audit examples/procurement_decision.json --output examples/procurement_report.md
```
