# International engineering audit

## Scope and evidence

Inspected: repository README and handoff files, FastAPI application and
middleware, SQLAlchemy models, Alembic migrations, CSV/XLSX import,
scientific engine adapters and worker code, PWA/IndexedDB/service-worker
code, Flutter and Capacitor Android code, Docker Compose, backup scripts,
GitHub Actions, dependency manifests and existing test reports.

The application is an engineering pilot, not a Mineral Resource/Reserve or
commercially licensed product. The repository contains real scientific
adapters and real persisted job execution. No real field data or independent
geological expert sign-off was supplied.

Supplementary source verification: commit
`ce799c90da08e47a7a8e7ac8d8e8c5fd2b6fd15e`, branch
`feature/phase-11-13-engine-audit`, UTC `2026-12-09T17:33:36Z`,
Python 3.12 local environment.

## Source findings

| File | Function/class | Defect or gap | Severity | Consequence | Required correction | Test/verification |
|---|---|---|---|---|---|---|
| `backend/app/main.py` `refresh` | refresh-token endpoint | Reuse detection now revokes the replacement and all active sessions for the user; this is stricter than silently issuing a replacement. | MEDIUM | Concurrent legitimate retries can revoke a session chain. | Balance family-ID reuse detection with offline retry grace and client clock handling. | `test_refresh_rotation_and_reuse`, `test_password_reset_request_does_not_revoke_sessions` |
| `backend/app/main.py` `need_member` | project authorization | Organization boundary added but legacy users/projects without organization IDs remain backward-compatible. | HIGH | Existing installations need deliberate organization assignment before tenant isolation is complete. | Add organization provisioning and assignment migration workflow. | `test_project_organization_tenant_isolation` |
| `backend/app/main.py` `approve_geological_correction` | correction approval | Correction is approved/typed and reissued, but no dedicated UI approval workflow exists. | MEDIUM | Approved data can be managed only through API. | Add PWA correction review and approval controls. | `test_geological_record_correction_requires_review_and_preserves_history` |
| `backend/app/csv_import.py` | CSV/XLSX parser | XLSX support is now strict and routes through the same Pydantic/overlap checks as CSV. | LOW | XLSX source sheets are converted to CSV but original workbook provenance is not stored. | Store original import file/checksum and sheet metadata. | `test_xlsx_collar_import_uses_strict_validation` |
| `backend/app/geostatistics.py` | variogram diagnostics | Experimental variograms and fit diagnostics are implemented, but anisotropic/domain fitting and expert-approved model selection remain incomplete. | HIGH | Fits must not be used as production resource estimates. | Add approved-domain variogram workflow and external reference validation. | `test_geostatistical_reference_diagnostics` |
| `backend/app/engines/resource.py` | block estimation | Density and block data are auditable, but sub-blocks and competent-person block classification are not implemented. | HIGH | Not suitable for formal resource reporting. | Add sub-block schemas and CP review workflow. | Existing resource estimation tests |
| `backend/app/engines/resource.py` | desurvey | Positive/negative dip conventions and extrapolation warnings exist, but independent field reference validation is absent. | HIGH | Geometry could be misleading outside synthetic data. | Execute independent reference dataset and geologist sign-off. | `test_minimum_curvature_vertical_hole_desurvey` and independent plan |
| `backend/app/typed.py` | typed sync records | Destructive deletion is not used by sync replacement; correction APIs preserve original and audited replacement data. | LOW | Generic direct record update/delete endpoints are still incomplete. | Implement record-level CRUD permissions and immutable revisions. | Correction and sync tests |
| `backend/app/main.py` `upload_attachment` | file upload | MIME and image-content validation are implemented, but documents/PDFs are not supported and malware scanning is absent. | MEDIUM | Geological documents need controlled storage/scanning. | Add document allowlist, AV scan hook and object metadata. | Attachment API tests |
| `backend/app/models.py` | tenant model | Organizations are added, but no organization assignment UI or migration backfill exists. | HIGH | Legacy projects remain outside a firm tenant boundary until assigned. | Implement organization provisioning and assignment approval. | Migration and isolation tests |
| `backend/app/main.py` | API routes | Project and job authorization is source-backed; no critical false-success route was identified in the audited job/attachment/sync paths. | LOW | Some optional features require actual hardware or external infrastructure. | Continue endpoint-by-endpoint integration review. | 139 local backend tests |
| `frontend/field-workflows.js` | offline sync | Local queue and conflict UI exist, but true background sync and physical restart acceptance remain partially evidenced. | MEDIUM | Weak-network field work can still depend on browser foreground. | Complete service-worker/background-sync and device restart pilot. | PWA E2E |
| `mobile/capacitor` | Capacitor | Testing APK/AAB builds exist, but production API, signing, permissions and physical lifecycle acceptance require owner/hardware evidence. | HIGH | App may not be production-ready. | Complete real-device acceptance and signing procedure. | GitHub Android workflow |
| `.github/workflows/release.yml` | release gates | Reusable CI checks protect production build, but no manual production release was executed. | MEDIUM | No owner approval or signing evidence can be represented as PASS. | Require owner approval and protected environment. | PR CI run evidence |
| `backend/app/engines/resource.py` `estimate_blocks` | survey extrapolation | Changed default to false; explicit authorization and reason are mandatory. Missing measured coverage is now rejected. | CRITICAL | A collar-only hole could otherwise become apparently fully 3D surveyed. | Preserve measured coverage and extrapolated ranges separately, and audit authorization. | `test_collar_only_survey_needs_extrapolation_and_is_reported` |
| `backend/app/engines/resource.py` `estimate_blocks` | negative kriging estimates | Raw and post-treatment estimates are now separate; policy is explicit and approved. | HIGH | Silent zero-clipping could reduce metal incorrectly. | Require policy/reason for negative estimates and expose before/after sensitivity. | Negative-estimate policy and domain-membership tests |
| `backend/app/engines/resource.py` | geological domains | Blocks are marked boundary/uncertain because there is no closed-wireframe implementation. | HIGH | Bounding-box midpoint domain assignment could be mistaken for wireframe membership. | Implement surfaces/solids/fault topology and explicit membership states. | Domain-membership result assertions |

## Supplementary deep-audit status

The additional domains in the supplementary directive are not inferred as
complete merely from existing models or UI text. The following classifications
are evidence-based:

- Exploration planning/execution/target ranking: NOT IMPLEMENTED.
- Core logging/RQD/recovery/geotechnical dictionaries: NOT IMPLEMENTED.
- Custody and laboratory certificate reconciliation: NOT IMPLEMENTED.
- Advanced import pipeline for GeoJSON/Shapefile/GeoPackage/DXF/LAS/certificates:
  NOT IMPLEMENTED beyond CSV/XLSX.
- Closed geological solids/fault/domain topology: NOT IMPLEMENTED.
- Negative kriging treatment: PARTIALLY IMPLEMENTED and now transparent.
- Survey extrapolation: IMPLEMENTED WITH SCIENTIFIC SAFETY TESTS.
- Enterprise tenant: PARTIALLY IMPLEMENTED; legacy null organization scope
  remains backward-compatible and cross-organization API tests are not yet
  complete for every attachment/job/report/export route.
- Physical Android/field acceptance: BLOCKED by hardware.
- Complete database/attachment restore: NOT VERIFIED.

## Implemented in this pass

- Organization/tenant boundary fields and migration.
- Cross-organization project and sync denial test.
- Refresh-token reuse revocation of replacement and active session chain.
- Controlled geological record correction with original/corrected payload,
  approval/rejection audit, and typed reprojection.
- Strict XLSX import for drillhole/geological record types.
- Exploratory geostatistics module: descriptive statistics, histogram,
  declustering, experimental variograms, spherical/exponential/Gaussian
  fits, and leave-one-out point diagnostics.
- PWA geostatistics result display.
- New `geostatistics` engine with real payload and UI readiness integration.

## Verification

- Local Python 3.12: 139 passed, 8 skipped.
- Fresh SQLite migration through 0016: pass.
- `alembic check`: no metadata drift.
- Ruff undefined-name check: pass.
- JS syntax and `git diff --check`: pass.
- Redis/Postgres and optional GemPy/LoopStructural/pyGIMLi skips are explicit,
  not represented as PASS.

## Security summary

| # | Severity | File | Lines | Vulnerability | Confidence |
|---|----------|------|-------|---------------|------------|
| No findings | ⚪ LOW | Reviewed changed surface | - | Security-review agent found no high-confidence exploitable vulnerability in the reviewed change set. | 8/10 |
