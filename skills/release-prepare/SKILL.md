---
name: release-prepare
description: Prepare release notes, rollout and rollback for a candidate revision. Use for جهز الإصدار or خطة النشر. Complements wf-project-review. Does not deploy, tag, publish or grant approval.
---

# Release Prepare

Identify the target environment, release label, previous deployed revision and candidate SHA. Resolve refs safely to commits. Verify ancestry, branch, dirty state and included work. A tag alone does not establish what is deployed. If the base is unknown provide a provisional packet and state what is missing.

Compare git log and diff --stat for the verified range with completed WIs, migration files, API contracts, config examples, dependency changes and changelog. Highlight breaking changes and user-visible impact. Separate client-safe notes from internal operations.

For dev-workflow inspect docs/reviews/project-review-*.md, readiness-check.md and the tracker. Require evidence of a full GO for the candidate, completed release WIs, resolved blocking findings and passing required checks. A later docs-only review commit is acceptable only after verifying the exact diff. A partial review, stale SHA, dirty candidate or missing results means readiness is unverified. Honor NO-GO. Recommend wf-project-review when needed. Never turn a draft into release authorization. For other repositories use documented local gates and mark missing evidence.

Produce a draft in chat unless a file is requested. For files use docs/releases/<safe-version>.md, preserve existing human content and register it when applicable. Include:
- Candidate, range, date, environment, evidence links, checks passed/failed/not run, blockers and responsible roles.
- User-facing changes, compatibility, known limitations and upgrade actions.
- Ordered rollout with prerequisites, secrets by variable name only, backup verification, migration order, smoke tests, monitored signals and stop conditions drawn from the runbook.
- Rollback trigger, prior artifact, data compatibility, restore or forward-fix choice, verification and approval owner. Flag irreversible migrations explicitly. Never invent rollback commands or run changes against live infrastructure.
