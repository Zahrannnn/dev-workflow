# API Conventions — {{PROJECT_NAME}}
> Fixed document (from boilerplate). The *Rules* section changes only via ADR; the *Lessons* section
> is appended by `wf-wi-finalize`.

## Rules
- REST, JSON, plural nouns, kebab-case paths, versioned under `/api/v1`.
- Status codes: 200/201/204, 400 validation, 401 unauthenticated, 403 forbidden, 404, 409 conflict, 422 business rule, 429, 500.
- Error body: `{ "error": { "code": "STRING_CODE", "message": "human text", "details": [{ "field": "x", "message": "..." }] } }`.
- Pagination: `?page=&pageSize=` (max 100) → `{ data, page, pageSize, total }`.
- Timestamps ISO-8601 UTC; IDs opaque strings.

## Lessons
<!-- Appended by wf-wi-finalize when a finding category recurs in ≥ 2 WIs.
Format: - **L-<nn>** (<date>, from RV-… in WI-…, WI-…): <rule in one sentence>. Check: <how a reviewer verifies it>. -->
