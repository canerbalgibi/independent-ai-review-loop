# Quick Audit

For small, low-impact projects without sensitive or high-stakes behavior. Escalate to Full Audit if the review reveals authentication, payment, sensitive data, privileged operations, safety-critical logic, or other material risk.

1. Human: define expected behavior, mandatory criteria, authorized commands and exact source snapshot. Developer: prepare the handoff with [P01](../prompts/en/01-audit-preparation.md).
2. Reviewer: open a separate session, review source and requirements using [P02](../prompts/en/02-independent-audit.md). Prioritize critical user flows, input validation, permissions, storage, errors, dependencies and existing tests. Record omissions; use safe synthetic fixtures.
3. Developer: evaluate findings and obtain scope approval; use [P03](../prompts/en/03-remediation.md) for minimal fixes and targeted tests.
4. Reviewer: use [P04](../prompts/en/04-verification.md) against the frozen candidate. Reopen unproven fixes, investigate regressions, repeat if needed.
5. Human: complete [release checklist](../templates/en/RELEASE_CHECKLIST.md). Never skip verification just because the project is small.

Quick means reduced scope, not relaxed evidence or security boundaries. No fixed time promise; assess actual complexity.
