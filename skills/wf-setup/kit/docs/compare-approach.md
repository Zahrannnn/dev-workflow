# Compare Approach — decision factors
> Fixed document. Used whenever a task's technical approach is non-trivial; the result is recorded as an ADR.

Score each option 1–5 per factor; multiply by weight; pick the highest unless a **hard constraint** fails.

| Factor | Weight | Question |
|---|---|---|
| Fit with SAD & conventions | 5 | Does it stay inside our architecture and patterns? (deviation ⇒ ADR) |
| Correctness & simplicity | 5 | Fewest moving parts that fully meet the ACs? |
| Security | 5 | New attack surface? Mature, maintained? |
| Reversibility | 4 | Cost to change our mind later? |
| Performance vs NFRD budgets | 3 | Meets budgets with margin? |
| Testability | 4 | Easy to unit/integration test? |
| Operability | 3 | Logging, monitoring, deploy impact? |
| Dependency cost | 3 | New dependency? licence, size, maintenance, CVE history |
| Team familiarity | 2 | Can any agent/dev maintain it? |
| Time to deliver | 2 | Effort within the WI size? |

Hard constraints (any failure eliminates the option): licence incompatible · violates NFRD security
requirement · unmaintained (no release in 12 months) for a core dependency · breaks a fixed doc without ADR.

Output format:
| Option | Score | Hard constraint issues | Notes |
|---|---|---|---|
