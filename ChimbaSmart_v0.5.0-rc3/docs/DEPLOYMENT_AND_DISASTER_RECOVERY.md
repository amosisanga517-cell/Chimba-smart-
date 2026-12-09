# Deployment and disaster recovery

## Implemented operational assets

- Docker Compose with PostgreSQL/PostGIS, Redis, API, core worker,
  isolated engine worker and optional Caddy HTTPS profile.
- Health/readiness endpoints.
- Postgres backup and restore scripts.
- Automated migration CI with fresh SQLite/PostGIS/upgrade checks.
- Attachment volume in Compose.
- Redis append-only volume.
- GitHub Actions test/build release gates.

## Existing recovery gaps

- Complete isolated restore of database plus attachments has not been
  demonstrated in this environment.
- Backup retention, encryption and off-site replication require owner policy.
- Engine worker and attachment volume failover require infrastructure design.
- Monitoring, alerting and incident runbooks require deployment-specific setup.

## Acceptance matrix

| Criterion | Status |
|---|---|
| Database migration fresh/upgrade | PASS locally for SQLite; PostGIS external service required for full verification |
| Backup script executes | Existing CI evidence; complete restore NOT VERIFIED |
| Attachment backup/restore | NOT IMPLEMENTED in a complete restore rehearsal |
| Redis persistence | NOT VERIFIED in production |
| RTO/RPO | NOT IMPLEMENTED |
| Monitoring and alerting | NOT IMPLEMENTED |
| Secret management | BLOCKED by production infrastructure |
