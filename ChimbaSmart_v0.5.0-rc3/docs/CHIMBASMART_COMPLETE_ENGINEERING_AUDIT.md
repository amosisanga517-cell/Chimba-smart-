# ChimbaSmart complete engineering audit

## Scope and evidence boundary

This audit covers the PWA and Flutter/mobile capture paths, geology and
drillhole workflows, persisted scientific jobs, result rendering, offline
sync, API/database controls, and GitHub Actions. Source-level findings refer
to this repository. The combined implementation was checked on PR #1 commit
`440de71c5aebbd1b0f7aa77fcad1c689728c1e74`; all backend, engine, Flutter/PWA,
and Android PR checks passed. The earlier upstream run on `5e2adb8` predates
these changes and is not used as evidence for the combined branch.

The test fixtures are synthetic. **No real field validation or independent
geological/geophysical review has been performed.** Engine status below
means software-operational evidence only; it is not a scientific accuracy,
resource-classification, or regulatory-compliance claim.

## Workflow audit

| Workflow | Finding |
|---|---|
| Field observations | PWA and Flutter save samples locally; PWA also captures structural measurements and drillhole collars. GPS accuracy is shown and persisted. Current change records the GPS fix timestamp in the observation payload. Phone-derived elevation is labelled as approximate. |
| Geological mapping | The PWA provides a project-coordinate sample-point map and structural measurement capture. It is not a complete GIS editor for contacts, polygons, or map layers. |
| Samples and assays | Sample and assay records are distinct; multiple assays, QA/QC roles, batches, detection limits, and attachments are represented. Duplicate sample identifiers are checked on device and constrained per project on the server. |
| Drillholes | Collar, survey, assay, and lithology intervals can be collected or imported. Readiness flags missing elevation/survey coverage; interval conflicts, overlaps, and values beyond collar depth are rejected. Desurvey and compositing are tested. |
| Structural geology | Strike/dip and dip-direction consistency are checked; measured versus phone-compass provenance is retained. Derived constraints support current GemPy/LoopStructural paths, but arbitrary geological-structure records are not a complete general constraint contract for both engines. |
| Geophysics | Saved ERT surveys, electrodes, and measurements feed measured-data inversion. Readiness now checks each survey independently and rejects missing electrode elevations and undeclared projected CRS/units/datum. Manual data is limited to a clearly labelled forward demonstration. The adapter is 2D and requires an approximately straight profile. |
| Engine selection and execution | `/engines` reports runtime capabilities; `/projects/{pid}/engine-readiness` reports data gaps. The PWA submits an engine-specific parameter object and polls the persisted job. A successful response renders the engine result rather than only a generic toast. |
| Job monitoring and results | Job status, validation report, engine/version, project, CRS, input hash, execution duration, input snapshot reference, output reference, warnings, and errors are returned. Recent jobs can be reopened. Queue failure becomes an explicit failed job/503, not success. |
| Visualization and export | Results include numerical summaries/tables, 2D grid or ERT section views, and interactive canvas projections for block cells or surface meshes. JSON and input-snapshot downloads are lossless; CSV is a convenience export, not a complete representation of every nested result. Job and project PDF routes exist. |
| Offline synchronization | IndexedDB stores pending records, rejected records, photo Blobs, server records, metadata, and conflicts. The client queues observation records before attempting sync; retries retain photos after upload failures. Server UUID/content hashes make identical pushes idempotent; same UUID with changed content becomes a visible conflict. |

## Database, API, and security findings

- Alembic migrations are exercised on fresh SQLite and PostGIS/PostgreSQL,
  including upgrade preservation and a downgrade/re-upgrade check. Spatial
  columns/indexes are maintained by PostGIS migrations. SQLite/PostgreSQL
  compatibility is tested for the supported migration paths, not asserted
  for every database feature.
- Record identity is unique by `(project_id, record_uuid)`; sample IDs and
  typed geological records have additional uniqueness/foreign-key controls.
  Sync computes its own content hash and commits acknowledgements in a
  database transaction. An exact duplicate is acknowledged as `duplicate`;
  a changed payload with the same project UUID is retained as a conflict
  rather than silently replacing server data.
- Authentication uses expiring access tokens and rotating refresh sessions.
  Project permissions guard data sync, processing, job retrieval, and
  uploads. Job results/input/report endpoints resolve project membership
  before returning data. Regression tests now assert unauthenticated and
  non-member denial for job status, result, input snapshot, and PDF report.
- There is no separate company/tenant entity in the current data model.
  Isolation is project-membership based; a company boundary cannot be
  claimed independently of project membership.
- Upload handling checks sample/project association, supported media types,
  and size limits; server-side duplicate attachment handling is idempotent.
  Failed client uploads remain in local storage and expose a retry error.
- RQ/Redis workers execute long-running jobs in isolated queues/containers.
  Production requires PostgreSQL/PostGIS, Redis, the appropriate workers,
  durable/shared attachment storage, and configured email for password
  recovery. Optional engine packages are separate from base requirements.
- CI's `pip-audit` currently audits core backend dependencies. The optional
  scientific-engine dependency set does not yet have an equivalent audit
  gate. This is a remaining security-maintenance gap.

## Engine statuses

Status definitions: **VERIFIED** = actual-library execution and the
application result path have synthetic CI evidence; **PARTIALLY VERIFIED** =
some software path is covered but a material integration path or output
remains incomplete; **IMPLEMENTED NOT VERIFIED** = code exists without
adequate runtime evidence; **BLOCKED** = a documented dependency/infrastructure
blocker prevents operation; **NOT IMPLEMENTED** = no usable adapter exists.
No status here means field-validated.

| Engine | Status | Evidence / limitation |
|---|---|---|
| `trend2d` | VERIFIED | Synthetic sample/assay path, regression diagnostics, persisted result and PWA grid/table path are tested. Exploratory trend only. |
| `orientation` | VERIFIED | Circular mean calculation, API and numeric display are covered. Measurement quality still depends on provenance. |
| `idw` | VERIFIED | Known synthetic grid, masking and PWA map display are covered. Exploratory interpolation only. |
| `pykrige` | VERIFIED | Actual PyKrige 2D and 3D calls are covered by engine acceptance tests; result grid/variance and block outputs are represented. Variogram/model suitability is not field-validated. |
| `downhole_composite` | VERIFIED | Length-weighted composite behavior, QA exclusions, interval output and API path are covered. |
| `resource_block_model` | VERIFIED | Desurvey, QA filtering, density/domain checks, IDW and actual PyKrige 3D paths have synthetic tests and PWA output coverage. Not a classified Mineral Resource/Reserve. |
| `gempy` | VERIFIED | Actual library model computation, drillhole contacts, measured-orientation path, mesh serialization and PWA mesh view have synthetic CI evidence. Complex stratigraphy/fault interpretation remains expert work. |
| `loopstructural` | VERIFIED | Actual library computation on synthetic fixtures, scalar output, contact isosurface and PWA surface output are tested. Broader topology/fault/fold behavior is incomplete. |
| `pygimli` | VERIFIED | Actual forward and measured-data inversion acceptance, per-survey readiness, result serialization, numerical diagnostics and PWA section path are covered synthetically. No real survey has been inverted. |
| `pygslib` | BLOCKED | No supported reproducible native runtime was obtained; no adapter is offered as executable. See [server engine deployment report](./SERVER_ENGINE_DEPLOYMENT_REPORT.md). |

The successful PR run reported 135 backend tests passed and 6 skipped; the
engine workflow reported 46 tests passed, 13 real-library acceptance cases
passed with no skips, and one real-backend engine UI test passed. PWA browser
E2E reported 2 passed, UI smoke reported 43/43, and Flutter/PWA and Android
build workflows passed. These are software checks, not field validation.

## Highest-priority remaining work

1. Keep all required checks green on the final PR commit and before merge;
   the current code commit passed, and reports-only follow-ups require the
   same check review.
2. Audit and add `pip-audit` coverage for optional engine dependencies.
3. Validate offline persistence across actual device restart, not only page
   reload/browser contexts; verify field GPS timestamps and accuracy on
   supported hardware.
4. Complete the expert-led real-data validation plan in
   [SCIENTIFIC_VALIDATION_PLAN.md](./SCIENTIFIC_VALIDATION_PLAN.md).
5. If GIS polygon/contact editing, production-grade 3D, broad Flutter feature
   parity, or a runnable PyGSLIB adapter is required, scope these as separate
   engineering work rather than representing them as complete today.
