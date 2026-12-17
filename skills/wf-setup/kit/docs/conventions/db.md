# Database Conventions — {{PROJECT_NAME}}
> Fixed document (from boilerplate). The *Rules* section changes only via ADR; the *Lessons* section
> is appended by `wf-wi-finalize`.

## Rules
- Naming: snake_case tables (plural) and columns; `id`, `created_at`, `updated_at` on every table.
- Migrations: one per change, never edited after merge; reversible where possible.
- Constraints in the DB (NOT NULL, FK, UNIQUE, CHECK) mirror the validation catalogue.
- Indexes for every FK and frequent filter; review query plans for list endpoints.
- Soft delete only where the FRD requires it (`deleted_at`).

## Lessons
<!-- Appended by wf-wi-finalize when a finding category recurs in ≥ 2 WIs.
Format: - **L-<nn>** (<date>, from RV-… in WI-…, WI-…): <rule in one sentence>. Check: <how a reviewer verifies it>. -->
