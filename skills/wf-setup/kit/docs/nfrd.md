# Non-Functional Requirements — {{PROJECT_NAME}}
> Fixed document (from boilerplate). Project-specific additions via ADR. `wf-setup` copies the
> coverage threshold into `.wf/config.json`.

## Security (NFR-SEC)
| ID | Requirement |
|---|---|
| NFR-SEC-001 | All endpoints authenticated unless explicitly public; authorization enforced server-side |
| NFR-SEC-002 | OWASP Top-10 and API Top-10 mitigated; parameterised queries only |
| NFR-SEC-003 | Passwords hashed with an adaptive algorithm (argon2id/bcrypt) |
| NFR-SEC-004 | Rate limiting on authentication and expensive endpoints |
| NFR-SEC-005 | Security headers + CSP; cookies HttpOnly, Secure, SameSite |
| NFR-SEC-006 | No secrets in code, logs or client bundles; config via environment |
| NFR-SEC-007 | Security events logged (auth failures, permission denials, admin actions) |
| NFR-SEC-008 | No known High/Critical dependency CVEs at release |

## Performance (NFR-PERF)
| ID | Requirement | Budget |
|---|---|---|
| NFR-PERF-001 | API p95 latency (typical endpoints) | ≤ 300 ms |
| NFR-PERF-002 | LCP / INP / CLS on key pages | ≤ 2.5 s / ≤ 200 ms / ≤ 0.1 |
| NFR-PERF-003 | Initial JS bundle (gzip) | ≤ 250 KB |
| NFR-PERF-004 | No N+1 queries; list endpoints paginated | max page size 100 |

## Accessibility (NFR-A11Y)
| NFR-A11Y-001 | WCAG 2.2 AA on all user-facing screens |
|---|---|

## SEO (NFR-SEO) — public pages only
| NFR-SEO-001 | Unique title + meta description, semantic headings, canonical URLs, sitemap |
|---|---|

## Reliability & operations (NFR-REL / NFR-OPS)
| NFR-REL-001 | Availability target {{99.5%}}; daily backups, restore tested before release |
|---|---|
| NFR-OPS-001 | Structured logs, health endpoint, error monitoring |

## Privacy (NFR-PRIV)
| NFR-PRIV-001 | PII inventoried, minimised, encrypted in transit and at rest; retention defined |
|---|---|

## Quality gates
| Gate | Value |
|---|---|
| Unit + integration coverage (lines) | **80 %** |
| Lint / type errors | 0 |
| Max fix → rejudge rounds | 3 |
