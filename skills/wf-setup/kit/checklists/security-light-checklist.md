# Security — light (per WI, pen-tester R8)

Scope: the surfaces changed by this WI only.

- [ ] Each threat-model mitigation in the PRD is implemented AND covered by a test
- [ ] Authentication required on every new/changed endpoint (unless explicitly public in PRD)
- [ ] Authorization checked server-side for every role in the PRD roles table; horizontal access (IDOR) tested with two dummy users
- [ ] Server-side input validation per attribute validation table; size limits on bodies/uploads
- [ ] Injection: parameterised queries; no string-built SQL/shell/LDAP; safe deserialisation
- [ ] Output encoding / XSS: no unsafe HTML sinks (`innerHTML`, `dangerouslySetInnerHTML`, `v-html`) with user data
- [ ] CSRF protection for cookie-authenticated state-changing requests
- [ ] Secrets: none in code, logs, client bundle, or error messages; config via env
- [ ] Cookies: HttpOnly, Secure, SameSite; tokens have expiry; logout invalidates server-side
- [ ] Rate limiting / lockout where the PRD or NFRD requires it (auth, OTP, expensive endpoints)
- [ ] Errors don't leak stack traces or internals; security events logged per NFRD
- [ ] File uploads (if any): type/size checks, stored outside web root, served with safe content-type
- [ ] OWASP Top-10 quick pass on the changed surface; record what was NOT checked
