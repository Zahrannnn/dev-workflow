# Attribution

Ideas below were read, distilled and rewritten into this plugin (design §14); none is called at
runtime — except one explicitly vendored file (see **Vendored** below). Upstream licences are now
known: mattpocock/skills is MIT, impeccable and caveman are Apache-2.0. Keep this file with the
plugin.

The 14 client-lifecycle skills (`wf-freelance`, `wf-discovery`, `wf-intake`, `wf-estimate`,
`wf-proposal`, `wf-change`, `wf-update`, `wf-uat`, `wf-release`, `wf-handover`, `wf-onboard`,
`wf-context`, `wf-memory`, `wf-start`) are the author's own work — 13 adopted from
`Zahrannnn/starter-packages` (`skills/`, original bare names: `freelance`, `client-discovery`,
`project-estimate`, `client-proposal`, `change-request`, `client-update`, `client-uat`,
`release-prepare`, `project-handover`, `project-onboard`, `project-context`, `project-memory`,
`start-project`) and renamed into the `wf-` family per ADR-0001; `wf-intake` is new, authored
for this plugin in the same style.

| Source (local copy) | What we took | Where it landed |
|---|---|---|
| `grilling` + `domain-modeling` (`grill-with-docs`) | Frontier-based question rounds with recommended answers; sharpening fuzzy terms into a glossary; ADR bar (hard to reverse, surprising, real trade-off) | `wf-project-plan`, `questionnaire.md`, `rules/docs-policy.md`, `wf-adr` |
| `code-review` | Two separate axes (Spec vs Standards); smell baseline (Fowler, *Refactoring* ch. 3); repo standards override the baseline | `*-reviewer` roles, `code-review-checklist.md` |
| `to-tickets` | Tracer-bullet vertical slices with blocking edges; expand–migrate–contract for wide refactors | `wf-impl-plan` |
| `implement` | Orchestrator delegation rules: brief contents, verify artifacts before advancing, retry once then escalate | `rules/delegation.md`, `wf-wi-implement` |
| `impeccable` (shape, polish, audit, craft floor) | UX shaping brief; polish = refinement not redesign; audit dimensions & 0–4 scoring; quality floor and anti-patterns | `wf-wi-plan` step 4a, `ui-judge`, `ui-review-checklist.md`, `a11y-checklist.md`, `design-direction.tmpl.md` |
| `security-audit` (Cloudflare) | Boundary + result rule for findings; bounded local evidence; needs-validation vs severity; severity anchors; smallest effective fix; execution safety | `pen-tester`, `rules/severity.md`, security checklists |
| GitHub Spec Kit (not in the local folder — general method only) | Constitution check; specify → clarify → plan → tasks → analyze sequence | `wf-project-plan` step 4, `wf-wi-plan` |

## Round 2 injections (from upstream HEAD, 2026-12)

| Source | What we took | Where it landed |
|---|---|---|
| `wayfinder` (mattpocock/skills, MIT) | Fog-of-war for chunks too undecided to slice: ticket-vs-fog test ("can you state the question sharply now?"), decision entries, Not-yet-specified / Out-of-scope sections, one decision per session, graduate on replan | `wf-impl-plan` 4b + `--replan`, Backlog sections |
| `tdd` (mattpocock/skills, MIT) | Seams agreed before the first test (what it catches / misses); anti-patterns: implementation-coupled, tautological, mock drift, bulk beyond spec; tests named in glossary terms | `wf-wi-implement` step 4, `checklists/test-quality-checklist.md` |
| `grill-with-docs` — deepen | WI-level clarify: frontier-first batching, never ask what the context pack answers, record each resolution immediately (glossary / ADR / assumption) | `wf-wi-plan` step 5 |
| `domain-modeling` — deepen | Qualify generic nouns with the owning concept; challenge new terms against the glossary; glossary holds vocabulary only; WI-introduced terms get canonical definitions at spec time | `wf-project-plan` step 2, `wf-wi-plan` step 4 |
| `wizard` (mattpocock/skills, MIT) | Stage-based scripts for human-only setup steps (open URL → capture → write env/secret → confirm), ephemeral by default, never invent unverifiable UI steps | `wf-setup` step 7, `templates/wizard.tmpl.sh` (vendored) |
| `impeccable` — deepen | Refinement preserves / redesign replaces; the brief wins over personal taste | `wf-wi-plan` step 4a, `wf-wi-implement` step 5 |
| `caveman` (JuliusBrussee, Apache-2.0) | Answer-first, zero-ceremony chat voice; payload verbatim; bounded tool narration; opt-in brief mode | `rules/communication.md`, `wf-status` step 5 |

## Vendored

| File | Source | Licence |
|---|---|---|
| `skills/wf-setup/kit/templates/wizard.tmpl.sh` | [mattpocock/skills](https://github.com/mattpocock/skills) `skills/engineering/wizard/template.sh` | MIT © Matt Pocock — notice kept in the file header |
