# Severity & review-loop rules

| Severity | Definition | Blocks progress? |
|---|---|---|
| **Blocker** | Broken acceptance criterion, security vulnerability, data loss, crash, build/test failure | Yes |
| **Major** | Wrong behaviour in an edge case, convention/architecture violation, missing test for an AC, WCAG A/AA failure, NFR budget miss | Yes |
| **Minor** | Code smell, small UI inconsistency, non-critical perf | No — fix, or log as backlog at finalize |
| **Nit** | Style / preference | No |

Rules
- Exit to Human Review only when **open Blocker = 0 and open Major = 0**.
- **Max fix → rejudge rounds** = `config.json → quality.max_review_rounds` (default 3). When the
  last allowed rejudge still has open Blocker/Major → status `Blocked`, escalate to the user with a
  root-cause summary (usually a spec gap → re-run `wf-wi-plan` for that part).
- Reviewers run in a **fresh context**; they receive the spec folder + diff, never the
  implementer's reasoning.
- A finding is closed only by **Resolved** (verified by a rejudge) or **Won't Fix** approved by the human.
- Severity must match demonstrated impact. "Possible" smells are Minor/Nit judgement calls, never
  Blocker. A documented repo convention overrides generic best practice.
- Security severity anchors (pen-tester): unauthenticated RCE / full data access / account takeover
  → Blocker; full defeat of an explicit control (auth bypass, cross-tenant access, stored XSS) →
  Blocker; real boundary violation with limited blast radius → Major; non-secret disclosure → Minor;
  missing best practice with no reachable violation → Nit (or a hardening backlog item).
