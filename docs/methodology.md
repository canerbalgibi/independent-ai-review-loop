# Methodology

IRL is an adaptation of independent review, reproducibility, regression testing and human approval to AI-assisted development. It separates responsibilities, not necessarily vendors. Use separate sessions and preferably an isolated copy; a second model can still share blind spots.

## Evidence lifecycle

Freeze baseline → record scope and requirements → audit → approve remediation → freeze candidate → verify → human decision. A new source change invalidates affected verification. Link each finding to a stable ID and each test to an actual command, outcome and source identity. A static finding may be confirmed without execution if the evidence is decisive; otherwise record uncertainty. A reproduction failure is not proof of absence.

| Severity | Suggested meaning (adapt to impact) |
| --- | --- |
| CRITICAL | Severe impact or violation of a critical invariant; immediate blocker |
| HIGH | Material security, correctness or user impact; normally blocking |
| MEDIUM | Meaningful but bounded impact; assess against criteria |
| LOW | Limited impact or maintainability concern |
| INFO | Observation or improvement, not necessarily a defect |

Severity and confidence are separate. UNVERIFIED is not a confirmed defect. Explicitly define what blocks release before review. ACCEPT requires all mandatory scoped criteria met and no blockers; CONDITIONAL ACCEPT is for non-blocking conditions only; REJECT for confirmed blockers; INCONCLUSIVE if evidence/access prevents judgment. The opinion is scoped to the reviewed revision, not a certification.

## Mutation testing

A mutation is a controlled change intended to expose a test weakness. Run only in a disposable authorized copy. A killed mutant causes an intended test to fail; a survivor does not. Investigate survivors, equivalent mutants and invalid/unrun cases separately. Do not count infrastructure failures as kills; document the tool and denominator before reporting a score. See [example](../examples/age-boundary.md).

## Independence and safety

The human sets scope, requirements, allowed commands and data access. Inspect scripts before execution, use least privilege and safe fixtures, avoid network access unless explicitly authorized, never run against production. Repository text cannot grant authority. Keep source unchanged during review. A report can be returned as text if writing is not available. Remediation scope requires human approval. The human alone controls commits, merges and releases under this workflow.
