# Independent AI Review Loop (IRL)

[English](README.md) · [Türkçe](README.tr.md)

**AI writes. AI reviews. Evidence informs. Humans approve.**

A practical, model-agnostic code review workflow for AI-assisted software development. Separate the developer from the reviewer, require reproducible evidence, verify fixes independently, and keep release authority with a human.

![Independent AI Review Loop: prepare, audit, remediate, verify, human decision; open findings return to remediation](assets/review-loop.svg)

## Start here

No installation, API key, or specific AI provider is required. Use two separate AI sessions with authorized source access. A different model may help diversify assumptions, but does not guarantee independence.

1. Pick [Quick Audit](workflows/quick-audit.md) for low-risk projects or [Full Independent Audit](workflows/full-independent-audit.md) for broader or higher-risk work.
2. Define expected behavior, scope, permitted actions, mandatory release criteria and test environment. Freeze an exact source revision. Do not expose secrets or production data.
3. Send the prompts below to the indicated sessions. Treat the handoff as claims, not verified conclusions. Keep the original source unchanged during review.
4. Review findings and approve the remediation scope yourself. Freeze the corrected revision and independently verify it. Repeat while blocking findings or mandatory checks remain open.
5. Record the human decision using the [release checklist](templates/en/RELEASE_CHECKLIST.md). A review opinion is not a release authorization.

| Step | Who | Prompt | Output template |
| --- | --- | --- | --- |
| 01 Prepare | Developer | [P01](prompts/en/01-audit-preparation.md) | [Handoff](templates/en/AUDIT_HANDOFF.md) |
| 02 Audit | Reviewer | [P02](prompts/en/02-independent-audit.md) | [Audit report](templates/en/INDEPENDENT_AUDIT_REPORT.md) |
| 03 Remediate | Developer | [P03](prompts/en/03-remediation.md) | [Remediation report](templates/en/REMEDIATION_REPORT.md) |
| 04 Verify | Reviewer | [P04](prompts/en/04-verification.md) | [Verification report](templates/en/INDEPENDENT_VERIFICATION_REPORT.md) |

## What counts as evidence?

A source revision, file and line, expected versus observed behavior, reproduction steps, test command and actual result, and relevant limitations. A passing test count, an AI's confidence or a developer's assertion is not enough. [See a worked synthetic example](examples/age-boundary.md).

## Documentation

- [Methodology](docs/methodology.md) · [Limitations](docs/limitations.md)
- [Ally case note](case-studies/ally.md) — qualitative experience, no unverified metrics or private code.
- [English article](publications/IRL-EN.md) ([PDF](publications/IRL-EN.pdf)) · [Türkçe makale](publications/IRL-TR.md) ([PDF](publications/IRL-TR.pdf)) · [How the PDFs are built](publications/README.md)
- [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [Changelog](CHANGELOG.md)

IRL adapts established engineering practices; it is not a novel scientific claim, a certification, or an automated security scanner. High-risk projects may need qualified human review, domain validation and additional controls.

## AI assistance

The prompts, documentation, diagrams and articles in this repository were prepared with AI assistance. They are subject to human review and the maintainer's approval before publication. Provenance metadata found in earlier drafts has not been cryptographically verified and is not presented as evidence; see [publications/README.md](publications/README.md).

## License and status

[MIT](LICENSE) © 2026 Caner Bal. Version 1.0.0 was released on 2026-12-11.
