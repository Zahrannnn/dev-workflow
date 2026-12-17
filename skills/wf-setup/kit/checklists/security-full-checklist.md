# Security — full (wf-project-review, pen-tester full mode)

- [ ] System threat model (STRIDE per trust boundary) written/updated (`threat-model.tmpl.md`)
- [ ] OWASP Top-10 (web) and OWASP API Security Top-10 — each item checked, evidence recorded
- [ ] **Authz matrix test:** every role × every endpoint vs FRD roles matrix (allowed / denied), incl. unauthenticated and cross-tenant
- [ ] Session & token lifecycle: issuance, expiry, rotation, revocation, logout, password reset, MFA (if any)
- [ ] Password storage (adaptive hash), account enumeration, brute-force protection
- [ ] Secrets & config: no secrets in repo/history/images; `.env.example` has no real values; least-privilege service accounts
- [ ] Dependency CVEs: run `commands.dependency_audit`; no known High/Critical without an accepted ADR
- [ ] Supply chain: lockfiles committed, pinned CI actions/images, no install scripts from untrusted sources
- [ ] Container/Docker: non-root user, minimal base image, no secrets in layers, read-only FS where possible, healthchecks
- [ ] HTTP security headers & CSP, HSTS, CORS allow-list, cookie flags
- [ ] Rate limiting & resource limits (body size, pagination caps, timeouts)
- [ ] Security-event logging & alerting (auth failures, permission denials, admin actions) without PII leakage
- [ ] Data protection: PII inventory, encryption in transit/at rest, retention & deletion, backups tested
- [ ] File handling, SSRF (outbound URL fetches), open redirects, deserialisation
- [ ] AI/LLM features (if any): prompt injection, data leakage, tool-permission boundaries
- [ ] Needs-validation list for everything outside the repo (proxy, cloud, IdP settings)
