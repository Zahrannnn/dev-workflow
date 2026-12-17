# Attribution

Ideas below were read, distilled and rewritten into this plugin (design §14); none is called at
runtime. The local copies in `~/.agents/skills` had no licence files, so **check each source's
licence before sharing this plugin outside your team**, and keep this file with the plugin.

| Source (local copy) | What we took | Where it landed |
|---|---|---|
| `grilling` + `domain-modeling` (`grill-with-docs`) | Frontier-based question rounds with recommended answers; sharpening fuzzy terms into a glossary; ADR bar (hard to reverse, surprising, real trade-off) | `wf-project-plan`, `questionnaire.md`, `rules/docs-policy.md`, `wf-adr` |
| `code-review` | Two separate axes (Spec vs Standards); smell baseline (Fowler, *Refactoring* ch. 3); repo standards override the baseline | `*-reviewer` roles, `code-review-checklist.md` |
| `to-tickets` | Tracer-bullet vertical slices with blocking edges; expand–migrate–contract for wide refactors | `wf-impl-plan` |
| `implement` | Orchestrator delegation rules: brief contents, verify artifacts before advancing, retry once then escalate | `rules/delegation.md`, `wf-wi-implement` |
| `impeccable` (shape, polish, audit, craft floor) | UX shaping brief; polish = refinement not redesign; audit dimensions & 0–4 scoring; quality floor and anti-patterns | `wf-wi-plan` step 4a, `ui-judge`, `ui-review-checklist.md`, `a11y-checklist.md`, `design-direction.tmpl.md` |
| `security-audit` (Cloudflare) | Boundary + result rule for findings; bounded local evidence; needs-validation vs severity; severity anchors; smallest effective fix; execution safety | `pen-tester`, `rules/severity.md`, security checklists |
| GitHub Spec Kit (not in the local folder — general method only) | Constitution check; specify → clarify → plan → tasks → analyze sequence | `wf-project-plan` step 4, `wf-wi-plan` |
