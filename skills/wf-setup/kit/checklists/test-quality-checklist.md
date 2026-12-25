# Test quality checklist (tester at Red, reviewers)

Consult before writing the failing tests (`wf-wi-implement` step 4) and at review. The spec's
test cases define *what* to test; this checklist keeps *how* honest.

## Seams
- [ ] Seams agreed before the first test: each is a public interface, with a one-line note on what it catches and what it misses
- [ ] Tests observe behavior through seams only — no private methods, no side-channel reads (e.g. asserting on the database instead of calling the API)
- [ ] Test names use the FRD glossary's terms, so the tests speak the project's language

## Anti-patterns (a test that hits any one gets rewritten before it lands)
- [ ] **Implementation-coupled** — would it break on a refactor that preserves behavior? Rewrite it at the seam
- [ ] **Tautological** — expected values come from an independent source (known-good literal, worked example, the spec's TC), never recomputed the way the code computes them
- [ ] **Mock drift** — a boundary mock returns/raises/writes only what the real dependency would (recorded response, docs, contract test — never imagination)
- [ ] **Bulk beyond spec** — Red writes the spec's TCs, nothing speculative; Green implements in task order, never "all code first, then the tests catch up"
