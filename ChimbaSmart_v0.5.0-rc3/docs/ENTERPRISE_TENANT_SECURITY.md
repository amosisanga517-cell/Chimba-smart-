# Enterprise tenant security

## Implemented

Organizations and organization IDs are added to users/projects. Project and
sync authorization rejects cross-organization access when both IDs are set.
Record/result/job endpoints remain project-member scoped.

## Remaining

- Organization provisioning/assignment UI.
- Backfill policy for legacy projects/users.
- Project transfer and organization suspension.
- Attachment/job/report/export cross-organization tests.
- Organization removal and external-consultant model.

## Status

NOT VERIFIED as an enterprise tenant system. Legacy null organization data
is backward-compatible and must not be treated as isolated.
