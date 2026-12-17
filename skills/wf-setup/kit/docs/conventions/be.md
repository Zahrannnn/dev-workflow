# Backend Conventions — {{PROJECT_NAME}}
> Fixed document (from boilerplate). The *Rules* section changes only via ADR; the *Lessons* section
> is appended by `wf-wi-finalize`.

## Rules
- Layers: route/controller → service → repository (see SAD). No business logic in controllers.
- Validation at the boundary (request schema); services assume valid input.
- Errors: typed domain errors mapped to the API error format in one place.
- AuthZ: policy check in the service (or a guard) for every use case; deny by default.
- Logging: structured, correlation ID, no secrets/PII.
- Config from environment only; fail fast on missing config.

## Lessons
<!-- Appended by wf-wi-finalize when a finding category recurs in ≥ 2 WIs.
Format: - **L-<nn>** (<date>, from RV-… in WI-…, WI-…): <rule in one sentence>. Check: <how a reviewer verifies it>. -->
