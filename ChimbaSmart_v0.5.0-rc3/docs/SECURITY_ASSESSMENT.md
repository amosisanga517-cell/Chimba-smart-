# Security assessment

## Threat model

Assets: passwords, refresh/access sessions, projects, field records,
attachments, audit history, job inputs/results and deployment secrets.

Trust boundaries: browser/mobile clients, API, database, Redis/RQ, engine
worker, object/attachment storage and external SMTP.

Primary threats: stolen sessions, brute-force login, cross-project or
cross-organization access, refresh-token reuse, attachment abuse,
overwriting original field observations, SQL injection, unsafe CORS,
worker/result access, secret exposure and supply-chain vulnerabilities.

## Controls

- bcrypt-SHA256 password hashing.
- Access tokens with auth-version/session binding.
- Refresh-session rotation and reuse revocation.
- Account/IP login throttling and password-reset throttling.
- Project role permissions and organization-bound project checks.
- Scoped sync, attachment, job, input, result and report authorization.
- Pydantic payload validation and SQLAlchemy ORM.
- MIME/size/content validation for images.
- CSP, HSTS in HTTPS production, frame/referrer/permissions headers.
- Audit events for auth, project metadata, sync, QA/QC and job actions.
- Secret validation in production configuration.

## Gaps and mitigations

| Gap | Severity | Mitigation/status |
|---|---|---|
| Organization assignment workflow incomplete | HIGH | 0016 adds fields; provision/assign through controlled owner workflow. |
| Refresh reuse can revoke a complete chain | MEDIUM | Implemented; offline retry grace should be tested on real clients. |
| Malware scanning absent for attachments | MEDIUM | Add AV/object-scanning hook before publication. |
| CSRF | LOW | Bearer-based API not cookie-authenticated; revalidate if cookies are introduced. |
| External penetration test absent | HIGH | Commission qualified security assessment for production exposure. |

## Test evidence

- Local 139 passed, 8 skipped.
- Cross-tenant project and sync tests pass.
- Job/result/input/report project isolation test exists and passed in the
  existing suite.
- Refresh rotation/reuse tests pass.
- PWA and container deployment CI passed.

No external penetration test or production security review is claimed.
