# API/frontend traceability

## Existing traceability

The PWA calls project, sync, geology, CSV/XLSX, job, result and report
routes. Backend `/engines` and `/engine-readiness` expose runtime/data
readiness. Persisted job output is opened as the result rather than only a
success notification.

## Gaps

- Automated endpoint-to-screen-to-database traceability matrix.
- Contract tests for every optional field.
- Frontend controls for organization/correction/recovery workflows.
- Export/reconciliation fields for custody and import provenance.

## Status

PARTIALLY IMPLEMENTED; advanced workflows remain NOT IMPLEMENTED.
