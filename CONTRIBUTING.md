# Contributing

Thank you for helping improve Responsible AI Decision Audit. Contributions from non-programmers are welcome, including clearer language, documented examples, translations, accessibility improvements, research protocols, and validation results.

## Before contributing

- Search existing issues to avoid duplicate work.
- Open an issue before making a large methodological or scoring change.
- Use fictional or fully anonymized data only.
- Explain evidence and assumptions behind proposed rubric changes.

## Development setup

```bash
git clone https://github.com/makkiebay1-dev/responsible-ai-decision-audit.git
cd responsible-ai-decision-audit
python -m unittest discover -s tests -v
```

The project has no runtime dependencies. Make a focused branch, add tests when behavior changes, and open a pull request describing what changed and why.

## Good first contributions

- Add a fictional decision example from a new business function.
- Improve error messages for first-time users.
- Add tests for unusual but valid inputs.
- Review the rubric language for plain-language clarity.
- Propose an accessible HTML report renderer.
- Translate the README while preserving the English original.

## Pull-request checklist

- [ ] The change is focused and documented.
- [ ] Tests pass locally.
- [ ] New behavior has tests.
- [ ] Examples contain no sensitive or proprietary information.
- [ ] Methodology changes include a clear rationale and supporting sources.

By participating, you agree to follow the [Code of Conduct](CODE_OF_CONDUCT.md).
