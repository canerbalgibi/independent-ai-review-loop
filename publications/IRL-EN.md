# I let AI write my code. I don't let it approve its own work.

## The missing step in vibe coding: Independent AI Review Loop

AI can build an app, write its tests, run them and tell you everything works. But working software and reliable software are not the same thing. What if the tests are too weak? What if the AI made a wrong assumption at the start and carried that assumption into its own review?

While developing my own apps, I started separating two roles: the AI that builds and the AI that reviews. The final decision remains human.

I call this workflow Independent AI Review Loop (IRL). It adapts familiar engineering practices to AI-assisted development, rather than claiming a new scientific method.

![The review loop](../assets/review-loop.svg)

## The workflow

First, freeze the exact code revision and write down what the application is supposed to do. A separate reviewer needs the requirements, source, and safe test environment — not just a developer's claim that everything works.

Second, have an independent AI session inspect the code. Ask it to show evidence: which file, which line, what expected behavior, what observed behavior, what conditions and impact. Require actual test results and label uncertainty. A second model can help challenge assumptions but cannot guarantee independence.

Third, return the findings to the developer AI. Don't blindly accept every finding. Evaluate the evidence, approve a minimal fix plan, and add regression tests. Then freeze the corrected revision and send it back for independent verification. Repeat while blockers remain.

Finally, a human decides. An AI opinion is scoped to the reviewed revision and is not release authorization.

## Passing tests aren't enough

Suppose an app should accept people aged 18 or above. The intended condition is `age >= 18`. A controlled mutation changes it to `age > 18`. If your tests still pass, they may be missing the exact boundary. Mutation testing asks whether tests detect selected incorrect behavior, not just whether they pass. Run mutations only in an authorized disposable environment, and distinguish survivors, equivalent and invalid mutations. This is an illustrative example, not an actual executed finding.

## What I learned from Ally

In my sports performance app, Ally, we applied independent review to the foundation and performance engine. The process considered business logic, safety rules, data handling and test strength. Re-verification and mutation analysis were part of the approach.

Engineering acceptance is not scientific validation or permission to release. Those are separate decisions, especially when an app handles sensitive data or gives performance guidance. I am not publishing unverified audit counts or private findings here.

## Try it on your own project

Use two separate AI sessions with authorized source access. No specific AI provider or paid platform is required by the workflow. Choose a [Quick Audit](../workflows/quick-audit.md) for low-impact projects or a [Full Independent Audit](../workflows/full-independent-audit.md) for more complex work.

Copy the four prompts into the appropriate sessions:

1. [P01 — Audit preparation](../prompts/en/01-audit-preparation.md): developer prepares a reproducible baseline and handoff.
2. [P02 — Independent code audit](../prompts/en/02-independent-audit.md): reviewer examines the code and reports evidence.
3. [P03 — Finding remediation](../prompts/en/03-remediation.md): developer evaluates and fixes approved findings.
4. [P04 — Independent verification](../prompts/en/04-verification.md): reviewer verifies closure and checks regressions.

Do not give the reviewer production credentials or real user data. A prompt is not a security boundary: enforce actual permissions, isolate source copies, and inspect scripts before running them.

<!-- insert:prompts -->

<!-- insert:checklist -->

<!-- pagebreak -->

## Limits

Two AI systems can miss the same bug. Passing tests cannot prove correctness or security. Independent AI review cannot replace qualified human security or domain review where needed. IRL is intended to reduce reliance on a single self-evaluation and make review more traceable, not to guarantee a bug-free app.

Vibe coding makes building easier. As that gets easier, verification discipline matters more, not less.

**AI writes. AI reviews. Evidence informs. Humans approve.**
