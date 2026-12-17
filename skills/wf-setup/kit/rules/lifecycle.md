# Work Item lifecycle & gates

## Statuses
```
Planned ─► Specified ─► In Progress ─► Implemented ─► In Review ─┬─► Verified ─► Human Approved ─► Done
                                                                  │      ▲
                                                                  ▼      │
                                                       Changes Requested ─► Fixed ─(rejudge)┘
Any state ─► Blocked (reason + blocking WI/issue);  Blocked ─► previous state (--force, logged)
Human review rejected ─► Changes Requested
```

| Status | Set by | Meaning |
|---|---|---|
| Planned | `wf-impl-plan` | In backlog, ordered, not specified |
| Specified | `wf-wi-plan` | Spec folder complete, **DoR passed** (dependencies may still be open — CR1) |
| In Progress | `wf-wi-implement` (start) | Being built; all dependency WIs are `Done` |
| Implemented | `wf-wi-implement` (end) | Code + tests green locally |
| In Review | `wf-wi-review` (start) | Under review |
| Changes Requested | review / rejudge / human review | Open Blocker or Major findings |
| Fixed | `wf-wi-fix` | Fixes applied, awaiting rejudge |
| Verified | review / rejudge | No open Blocker/Major |
| Human Approved | `wf-wi-human-review` | The human signed off |
| Done | `wf-wi-finalize` | **DoD passed**, merged to main, docs updated |
| Blocked | any | Cannot proceed |

## Which command next (used when a skill is run in the wrong status)
| Current status | Next command |
|---|---|
| Planned | `wf-wi-plan <WI>` |
| Specified | `wf-wi-implement <WI>` (needs all dependencies `Done`) |
| In Progress | `wf-wi-implement <WI>` (resume) |
| Implemented | `wf-wi-review <WI>` |
| In Review | `wf-wi-review <WI>` (resume) |
| Changes Requested | `wf-wi-fix <WI>` |
| Fixed | `wf-wi-rejudge <WI>` |
| Verified | `wf-wi-human-review <WI>` |
| Human Approved | `wf-wi-finalize <WI>` |
| Done | next WI from `wf-status` |
| Blocked | resolve blocker, then `wf.py set-status <WI> "<previous>" --force` |

`wf.py set-status` enforces these transitions; `--force` overrides and is logged in History.

## Definition of Ready — checked at the end of `wf-wi-plan`
Checklist: `.wf/checklists/dor.md`. **Dependencies do NOT need to be Done** to specify a WI (CR1):
you may plan ahead. Instead, the DoR requires each dependency's contract to be known
(dependency spec exists, or the assumed interface is written in the PRD's *Dependency assumptions*).

## Dependency gate — checked at the start of `wf-wi-implement`
All WIs in *Depends on* must be `Done`. If not → stop, list them with their status; status stays
`Specified`. If a dependency's as-built contract differs from this WI's *Dependency assumptions*,
update the spec first (re-run the affected part of `wf-wi-plan`).

## Definition of Done — checked by `wf-wi-finalize`
Checklist: `.wf/checklists/dod.md`.

## Release readiness — checked by `wf-project-review`
`docs/01-methodology/readiness-check.md` → Go / No-Go.
