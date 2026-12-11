# Full Independent Audit

For complex or higher-impact products. AI review alone is insufficient for high-risk domains; arrange qualified human and domain review as applicable.

Use all four prompts ([P01](../prompts/en/01-audit-preparation.md), [P02](../prompts/en/02-independent-audit.md), [P03](../prompts/en/03-remediation.md), [P04](../prompts/en/04-verification.md)) and all report templates. Before execution define a scope matrix by module, threat model, data category, critical invariant and acceptance criterion. Record versioned requirements from the human; challenge assumptions rather than inventing product intent.

## Review plan

- Architecture and trust boundaries: entry points, authorization, privilege changes, external integrations, storage, data lifecycle and failure modes.
- Critical correctness: invariants, invalid input, numeric bounds, concurrency, retries, time/date handling and state transitions.
- Dependencies: review lockfiles, pinned versions and known vulnerabilities when authorized; do not treat an offline check as a current vulnerability scan.
- Verification: independent test execution, negative/boundary cases, integration checks and controlled mutations where suitable. Report coverage gaps and skipped checks. Avoid real production credentials or data.
- Separate engineering, security, privacy, domain validation, legal and operational release criteria as applicable. Record owner, evidence, status and blocker for each. Passing engineering tests cannot substitute for domain validation.

Iterate remediation and verification by finding ID; new findings receive new IDs. Freeze each candidate, inspect all relevant diffs and rerun impacted checks. The human resolves remaining risks and decides release using the [checklist](../templates/en/RELEASE_CHECKLIST.md). Do not approve when mandatory criteria are unverified or unmet.
