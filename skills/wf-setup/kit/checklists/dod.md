# Definition of Done (wf-wi-finalize)

Automated part: `python .wf/scripts/wf.py gate dod <WI>`.

- [ ] All tasks `Done`; every TC mapped to an automated test (`wf.py trace <WI> --code`) or marked manual-verified with evidence
- [ ] Unit + integration tests pass; coverage ≥ threshold (`config.json → quality.coverage_threshold`, from NFRD)
- [ ] Lint, format, type-check, static analysis clean
- [ ] No open Blocker/Major findings; Minor/Nit either Resolved or moved to Backlog tasks
- [ ] E2E happy paths for this WI in `e2e/` and passing (full suite green)
- [ ] Human approval recorded in `human-review.md`
- [ ] Docs updated: SDD/API spec as-built, doc-register, code-register, CHANGELOG, automation-test-cases; ADRs recorded
- [ ] Tracker updated; branch merged into main (direct merge)
