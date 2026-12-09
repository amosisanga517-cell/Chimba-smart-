# Implementation and test report

## What was inspected

- PWA and Flutter capture, geological mapping/structure, sample/assay,
  drillhole, ERT, engine readiness/submission, job monitoring, result
  visualization/export, and offline sync.
- API routes, dataset/job preparation, engine adapters, persistence,
  authorization, migrations, PostgreSQL/PostGIS, SQLite, Redis/RQ, and
  attachment handling.
- All five root GitHub Actions workflows and all available prior PRs (none
  existed at initial review).

## Changes in this delivery

- Improved ERT readiness so saved surveys are evaluated independently and
  missing electrode elevations, projected CRS, units, or datum do not produce
  a false ready state.
- Kept failed photo uploads in local persistence with visible retry status;
  made recent-job fetch failures visible instead of retaining stale results.
- Recorded actual device GPS-fix timestamps separately from observation
  creation time in PWA and Flutter field payloads, retaining GPS accuracy.
- Added a browser acceptance assertion for PWA sample/collar GPS accuracy and
  GPS timestamp persistence.
- Added a Python undefined-name static check and changed-diff whitespace
  check. A full-tree Ruff lint produced 846 existing findings, and Ruff
  formatting would change 46 existing Python files; a repository-wide
  formatting rewrite was intentionally not made.
- Made backend, scientific-engine, Flutter/PWA and Android workflows
  reusable, and made the release workflow require all four checks before
  owner approval, signed artifact build or publishing.
- Created the requested audit, engine input/output, viewer, quality,
  scientific validation, PR review, and implementation/test reports.

## Changed files

- CI/release: `.github/workflows/backend-ci.yml`,
  `.github/workflows/engine-ci.yml`, `.github/workflows/web-build.yml`,
  `.github/workflows/android-build.yml`, `.github/workflows/release.yml`.
- Product/source and tests: `README.md`, `backend/app/main.py`,
  `backend/tests/test_rc3_hardening.py`, `backend/tests/test_api.py`,
  `frontend/app.js`, `frontend/field-workflows.js`,
  `frontend/e2e/pwa.spec.cjs`,
  `mobile/lib/src/screens/field_capture_screen.dart`.
- Reports: `docs/CHIMBASMART_COMPLETE_ENGINEERING_AUDIT.md`,
  `docs/ENGINE_DATA_REQUIREMENTS_MATRIX.md`,
  `docs/ENGINE_OUTPUT_UI_MATRIX.md`, `docs/3D_VIEWER_CAPABILITIES.md`,
  `docs/DATA_QUALITY_AND_VALIDATION.md`,
  `docs/SCIENTIFIC_VALIDATION_PLAN.md`,
  `docs/PULL_REQUEST_REVIEW_REPORT.md`,
  `docs/IMPLEMENTATION_AND_TEST_REPORT.md`, and
  `docs/FIELD_VALIDATION_PLAN.md`.

## Engine status

| Engine | Status | Operational evidence boundary |
|---|---|---|
| `trend2d` | VERIFIED | Synthetic backend and real-backend PWA workflow; not field validated. |
| `orientation` | VERIFIED | Synthetic calculation/API/UI output; measurement provenance still matters. |
| `idw` | VERIFIED | Synthetic known-grid and PWA rendering; exploratory only. |
| `pykrige` | VERIFIED | Actual-library 2D/3D synthetic acceptance; variogram suitability not field validated. |
| `downhole_composite` | VERIFIED | Synthetic interval/QA and persisted output path. |
| `resource_block_model` | VERIFIED | Synthetic desurvey, QA/QC, IDW/3D kriging and PWA output path; no resource classification. |
| `gempy` | VERIFIED | Actual-library synthetic model/mesh and PWA mesh path. |
| `loopstructural` | VERIFIED | Actual-library synthetic scalar/mesh and PWA result path. |
| `pygimli` | VERIFIED | Actual-library forward and measured-data-shaped inversion with PWA section; no real survey. |
| `pygslib` | BLOCKED | Supported reproducible native runtime not available; no adapter execution. |

These statuses describe software-operational evidence from the upstream CI
baseline. The full feature branch must pass CI before these claims apply to
the combined changes. **No engine has real-world scientific validation.**

## Input integration and output display summary

- Persisted-data input paths are implemented and covered for `trend2d`,
  `orientation`, `idw`, `pykrige`, `downhole_composite`,
  `resource_block_model`, and saved-survey `pygimli` measured inversion
  (within the adapter's straight-profile 2D limits).
- `gempy` and `loopstructural` are integrated for the current
  drillhole-contact/orientation derivation workflow. They are partial for
  general mapped structural constraints and more complex geology.
- `pygslib` has no executable input integration.
- Numerical results/tables are rendered for all executable engines. 2D
  grids are shown for `trend2d`, `idw`, and `pykrige`; measured ERT inversion
  has a 2D section. Block models and returned GemPy/LoopStructural meshes are
  visible in the interactive canvas projection. A scalar LoopStructural
  result without a mesh remains numerical.
- JSON/input/PDF export paths are available for persisted jobs. CSV does not
  replace the full nested JSON result.

## Tests and verification

| Check | Evidence / result |
|---|---|
| Upstream backend/PostGIS/Redis | On baseline `5e2adb8`: 133 passed, 6 skipped. |
| Upstream PWA UI smoke | On baseline: 43/43 UI checks passed. |
| Upstream PWA browser E2E | On baseline: 2 passed, including offline/sync scenarios. |
| Upstream scientific engine suite | On baseline: 46 tests passed; actual-library acceptance 13 passed, 0 failed, 0 skipped; 1 real-backend engine UI test passed. |
| Upstream Flutter/PWA and Android workflows | Completed successfully on baseline; Flutter web analysis/tests/build and Android testing artifacts ran. Release artifact build/publish was skipped by release conditions. |
| Current local backend suite | Python 3.12: 133 passed, 8 skipped, 3 dependency deprecation warnings. Skips are Redis/PostGIS services and optional GemPy/LoopStructural/pyGIMLi packages unavailable locally. |
| Current local Python static check | `ruff check --select F821,F822,F823` across app, migrations and tests passed. |
| Full Ruff baseline | 846 findings; 46 Python files would be reformatted. This pre-existing broad baseline is not hidden or rewritten. |
| Local browser execution | Not run successfully: Chromium could not launch because `libatk-1.0.so.0` was unavailable. CI browser execution on the implementation PR is required. |
| Local Flutter/Dart | Not run: Flutter SDK was unavailable in the environment. |
| Real field/scientific validation | Not performed. See [scientific validation plan](./SCIENTIFIC_VALIDATION_PLAN.md). |

The upstream CI evidence predates the local changes and must not be reported
as a pass for this branch. Record fresh branch Actions results here after the
PR runs.

## Remaining issues and infrastructure

- No separate company/tenant model exists; project membership is the
  isolation boundary.
- Optional scientific-engine dependencies are not covered by the base
  `pip-audit` step.
- Physical device restart/offline acceptance and real geological, assay,
  drillhole and ERT validation remain outstanding.
- Deployment still requires PostgreSQL/PostGIS, Redis/RQ workers, durable
  attachment storage, email service for account recovery, and owner-controlled
  signing/approval secrets for production Android releases.
- `pygslib` remains blocked and must not be presented as a supported engine.

## PR and release status

At baseline there were no prior PRs. This implementation is intended for a
feature branch and review PR; do not merge without approval. No production
release or signed production artifact has been published.
