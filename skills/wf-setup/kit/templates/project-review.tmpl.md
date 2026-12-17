# Project Review — {{PROJECT_NAME}} — {{DATE}}
> Scope: {{full | security | perf}} · Commit: {{sha}} · Reviewers: {{roles}}

## 1. Verdict
**{{GO | NO-GO}}** — {{one-line reason}}. Open: Blocker {{n}} · Major {{n}} · Minor {{n}}.

## 2. Findings summary
| ID | Severity | Area | Status | Location | Title |
|---|---|---|---|---|---|

## 3. Security (full)
Threat model: `docs/reviews/threat-model-{{DATE}}.md`. Authz matrix results:
| Endpoint | ROLE-… | ROLE-… | Expected (FRD) | Result |
|---|---|---|---|---|
Needs validation:
| Item | Missing fact | Safe check | Owner |
|---|---|---|---|

## 4. Performance
Load smoke, slow queries / N+1, bundle sizes, Core Web Vitals vs NFRD budgets.

## 5. Accessibility & SEO
Full-site audit results and scores.

## 6. Architecture
Boundary violations, dead code, cross-module duplication, ADR consistency.

## 7. Docs & runbook dry-run
Doc register currency; fresh clone → install → build → test → run → deploy(staging) log.

## 8. Readiness check
Copy of `readiness-check.md` sections with results.

## 9. Details
<!-- one "### PR-nnn — title" section per finding -->
