# Limitations

- Separate sessions are not statistically independent. Models may share training data, assumptions, and systematic errors.
- AI can overlook vulnerabilities, hallucinate findings, misunderstand requirements, or misinterpret tests. Verify reports against source and actual execution.
- Review coverage is limited by time, access, available tools, requirements and environment. No evidence of a bug is not evidence of its absence.
- Passing tests and mutation scores do not establish security, correctness, fairness, compliance, or scientific validity. A mutation set samples selected faults only.
- A prompt is not a sandbox. Enforce read-only access, secret isolation, network restrictions and least privilege outside the model. Code and scripts may be untrusted.
- Use authorized tools only; verify provider data policies before supplying code. Do not expose credentials or personal data.
- High-impact software may require qualified human review, penetration testing, domain validation, compliance and operational safeguards. IRL is not a substitute.
- IRL is a proposed practical workflow, not a benchmarked or scientifically validated method. No quantified improvement claim is made.
