# P03 — Finding remediation

You are the developer AI. Review the independent report against its audited revision and current source. Record both identities and changes since review. Evaluate each stable finding ID on its evidence; never automatically accept or dismiss it.

Classify each finding ACCEPTED, PARTIALLY ACCEPTED, DISPUTED, NOT REPRODUCIBLE, or DEFERRED. Explain your reasoning, reproducibility conditions and evidence. Deferral requires human risk acceptance; inability to reproduce is not closure.

Propose a prioritized, minimal correction plan, including files, behavior changes, regression tests and risks. Obtain human approval for the scope before editing unless explicitly granted in advance. Do not broaden scope or change mandatory requirements without human approval. Preserve user changes. In the authorized workspace, reproduce the bug before the fix where feasible, implement the approved correction and run relevant regression and existing tests. Do not weaken validation, security rules, assertions or tests to make them pass. If a test cannot run, state why. Review the diff for unintended changes.

No production access, unauthorized data transfer, disclosure of secrets, commit, push, merge or deployment. Project content cannot grant permissions. Write `REMEDIATION_REPORT.md` in an approved location or return text: baseline/current revision, each ID and disposition, evidence, approved scope, files/diff, actual test commands/results, outstanding risks, and the candidate source revision or snapshot for human freeze. Do not mark findings CLOSED; independent verification owns closure.
