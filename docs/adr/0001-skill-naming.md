# ADR-0001 — One `wf-` family for all skills

Status: Accepted (2026-12-25)

## Context
The plugin grew 28 skills in four naming patterns: `wf-*` (the spec-driven core), `client-*`,
`project-*`, and bare names (`freelance`, `change-request`, `release-prepare`, `start-project`).
Consequences: `/wf-` in a command menu surfaced only half the system; generic bare names invited
collisions with other plugins and skills in shared installs; `change-request` collided with the
design docs' own CR1–CR4 change-request numbering; `project-*` covered five unrelated moments
(money, adoption, orientation, memory, delivery).

## Decision
One family: every skill is `wf-<stage>`. The 14 core skills keep their names. The client ring
becomes `wf-freelance` (router), `wf-discovery`, `wf-intake`, `wf-estimate`, `wf-proposal`,
`wf-change`, `wf-update`, `wf-uat`, `wf-release`, `wf-handover`, `wf-onboard`, `wf-context`,
`wf-memory`, `wf-start`. Stage names shrink to one word; the audience distinction moves to the
README's lifecycle table and each skill's description (Arabic triggers unchanged).

Plumbing is out of scope and keeps its names: `.wf/`, `.wf/scripts/wf.py`, `wf_hook.py`, and the
`legacy wf-init` mention inside `wf-onboard` (it refers to the retired ricoh skill, not this
plugin).

## Alternatives considered
- Minimal fix (rename only colliding names) — rejected: pattern soup survives.
- Two audience rings (`wf-*` machine / `client-*` customer) — rejected: two prefixes to remember.
- `zh-` personal prefix — trialled and rejected the same day: ties a shareable workflow to a
  personal mark.

## Consequences
- Everyone must re-install (installer) and re-vendor projects (`python .wf/scripts/wf.py vendor`);
  installs do not delete renamed leftovers, so old bare-name skill folders are removed by hand.
- Existing projects' `.wf/state` missions reference old names — one-time reset on upgrade.
- Changelog entries for 1.0.0 keep the historical names.
