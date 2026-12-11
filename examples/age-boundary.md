# Worked example — age boundary (synthetic)

This example is fictional and illustrates the report lifecycle, not an actual vulnerability or executed audit.

Requirement REQ-01: accept age 18 and above. Intended logic: `age >= 18`. Candidate bug: `age > 18`. A test covering only 17 and 19 cannot distinguish the two.

| Age | Expected | Buggy candidate |
| --- | --- | --- |
| 17 | Reject | Reject |
| 18 | Accept | Reject |
| 19 | Accept | Accept |

**P02 / IRL-001:** CONFIRMED by static comparison of the illustrated expressions; severity depends on product impact (illustratively MEDIUM). Evidence: age 18 gives false with `>`, true with `>=`. Real repo/file/line: not applicable. Test execution: NOT_RUN. Fix: use `>=`; add exact boundary assertion.

**P03 / IRL-001:** ACCEPTED; illustrative fix and test below. Execution: NOT_RUN; do not claim closure.

**P04 / IRL-001:** UNVERIFIED in this document because no independent execution or real source revision exists. In a real audit, verify candidate identity, inspect the diff, run regression tests independently, and only then close with sufficient evidence.

```python
def eligible(age):
    return age >= 18

assert not eligible(17)
assert eligible(18)
assert eligible(19)
```

Controlled mutation: replace `>=` with `>` in a disposable copy. The middle assertion is expected to fail; this is a prediction, not a test run. No real user or legal eligibility rule is implied.
