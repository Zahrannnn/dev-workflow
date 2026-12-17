# Git Conventions — {{PROJECT_NAME}}
> Fixed document (from boilerplate). The *Rules* section changes only via ADR; the *Lessons* section
> is appended by `wf-wi-finalize`.

## Rules
- Main branch: `main`. Branch per Work Item: `wi/<WI-ID>`.
- Conventional Commits with the task/WI ID: `feat(auth): login form [WI-03.T02]`, `fix(auth): … [RV-WI03-005]`, `docs(wf): … [WI-03]`.
- Commit per task during implement; per finding (or small group) during fix.
- Finalize: **direct merge** of `wi/<WI-ID>` into `main` (squash by default), branch deleted after merge.
- Never commit secrets, `.env`, generated trackers, or `.wf/state/`.

## Lessons
<!-- Appended by wf-wi-finalize when a finding category recurs in ≥ 2 WIs.
Format: - **L-<nn>** (<date>, from RV-… in WI-…, WI-…): <rule in one sentence>. Check: <how a reviewer verifies it>. -->
