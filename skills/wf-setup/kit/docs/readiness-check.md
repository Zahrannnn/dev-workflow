# Readiness Check
> Fixed document. Filled by `wf-project-review` → Go / No-Go. Each item: ✔ / ✘ / N/A + evidence.

## Business
- [ ] All Must FRs are `Done`; Should/Could status agreed with product owner
- [ ] KPIs instrumented (analytics/events) per project overview
- [ ] Legal/compliance sign-offs (privacy policy, terms, data processing)

## Technical
- [ ] Main branch green: lint, types, unit, integration, E2E, build
- [ ] Coverage ≥ NFRD threshold
- [ ] No open Blocker/Major findings (WI or project)
- [ ] All ADRs Accepted or Superseded; doc register current

## Functional
- [ ] Every FR traced to passing tests; automation-test-cases all Passing
- [ ] Roles matrix verified (authz matrix test)

## Non-functional
- [ ] Performance budgets met (load smoke, Core Web Vitals, bundle size)
- [ ] Accessibility target met (full-site audit)
- [ ] SEO basics on public pages

## Security
- [ ] Full security checklist complete; no High/Critical CVEs without ADR
- [ ] Secrets managed; headers/CSP; rate limits; security logging

## Operations
- [ ] Runbook dry-run from a fresh clone succeeded
- [ ] Backups configured and a restore tested
- [ ] Monitoring & alerting in place
- [ ] Rollback procedure documented and tested

**Verdict:** GO / NO-GO — reason:
