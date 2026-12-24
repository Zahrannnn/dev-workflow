# Evidence files (quality-gate proof records)

The engine no longer trusts status claims. Every gate reads *proof files* from the
WI spec folder and binds them to an exact git revision.

## `review.json` — independent review record (P6)

Written by `wf-wi-review` / `wf-wi-rejudge` (fresh context, never the implementer):

```json
{
  "implementer": "backend-dev@session-01",
  "reviewer": "backend-reviewer@session-02",
  "fixer": null,
  "verdict": "Verified",            // or "Changes Requested"
  "revision": "<full sha of the reviewed commit>"
}
```

Rejected when: reviewer == implementer, rejudge reviewer == fixer, verdict missing,
revision doesn't match the candidate, or the working tree has uncommitted tracked
changes (approval is bound to a clean revision).

## `human-review.md` verdict block (P11)

The template default is `Decision: Pending`. A passing DoD needs exactly one
explicit decision line:

```markdown
- **Decision:** Approve
- **Reviewer:** <real name>
- **Date:** YYYY-MM-DD
- **Revision:** <approved sha>
```

Rejected when: both options still on one line, placeholders left, a second
Decision line exists, the date is in the future, or the revision differs from
the candidate. See `skills/wf-setup/kit/scripts/evidence.py`.

## `results.json` — executed test results (never-tested ≠ passed)

Written by the tester after the real run; validated by `scripts/results.py`:

```json
{
  "revision": "<full sha the results were produced at>",
  "junit": ["reports/junit.xml"],
  "coverage": {"overall": 84.2},
  "manual_evidence": {
    "TC-WI02-004": {
      "result": "pass",
      "expected": "401 with error body",
      "actual": "401 with error body",
      "timestamp": "2026-12-21T14:05:00",
      "artifact": "evidence/tc-004.png"
    }
  },
  "tdd": {"TC-WI02-001": {"red": "evidence/red-001.log", "green": "evidence/green-001.log"}}
}
```

Rules:
- every non-manual TC in `test-cases.md` must appear as a **passing, executed**
  `<testcase>` in a JUnit XML report (matched by TC ID in the test name);
- skipped or flaky tests are findings, not verifications;
- every manual TC needs expected/actual/timestamp + an artifact file that exists
  under the spec folder;
- `coverage.overall` is checked against `quality.coverage_threshold` when > 0;
- TDD provenance (red → green logs) is validated when present; set
  `quality.require_tdd_evidence: true` to make it mandatory.

## Forced overrides

`set-status --force` now requires `--why "<reason>"`; the reason is written into
the plan History as `[forced: <reason>]`.
