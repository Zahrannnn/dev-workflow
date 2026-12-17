# Code review checklist (frontend-reviewer, backend-reviewer)

Two axes — keep them separate in the report.

## Spec axis (R2)
- [ ] Every AC is implemented and has a test; quote the PRD line for each gap
- [ ] No scope creep (behaviour not in the PRD)
- [ ] API matches the contract: paths, methods, payloads, status codes, error shape, auth
- [ ] Validation rules and messages match the attribute validation table
- [ ] Roles/permissions match the PRD roles table
- [ ] UI states from the PRD all exist
- [ ] Traceability: FR → task → AC → TC → test (TC IDs in test names)

## Standards axis (R3)
- [ ] Follows `conventions/*.md` (cite file + rule for violations), including the Lessons sections
- [ ] Respects SAD layer boundaries and module ownership
- [ ] Naming reveals intent; no dead code, debug output, commented-out code
- [ ] Error handling: no swallowed errors; errors mapped to documented responses
- [ ] Logging: useful, structured, no secrets/PII
- [ ] No N+1 / unbounded queries; pagination per API convention
- [ ] No new dependency without an ADR
- [ ] Tests assert behaviour, cover negatives/edges, are deterministic (no sleeps, no order coupling)
- [ ] Smell baseline (judgement calls, "possible …"): Mysterious Name, Duplicated Code, Feature Envy,
      Data Clumps, Primitive Obsession, Repeated Switches, Shotgun Surgery, Divergent Change,
      Speculative Generality, Message Chains, Middle Man, Refused Bequest
