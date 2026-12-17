# Frontend Conventions — {{PROJECT_NAME}}
> Fixed document (from boilerplate). The *Rules* section changes only via ADR; the *Lessons* section
> is appended by `wf-wi-finalize`.

## Rules
- Components: one component per file; PascalCase; colocate tests (`*.test.*`).
- State: server state via the data-fetching layer; no duplicated server state in global stores.
- Styling: design tokens only; no inline hard-coded colours/sizes.
- Forms: schema validation mirroring the server validation table; messages from the PRD.
- Accessibility: semantic elements first; ARIA only to fill gaps.
- API access only through the api-client layer; handle loading/error/empty explicitly.

## Lessons
<!-- Appended by wf-wi-finalize when a finding category recurs in ≥ 2 WIs.
Format: - **L-<nn>** (<date>, from RV-… in WI-…, WI-…): <rule in one sentence>. Check: <how a reviewer verifies it>. -->
