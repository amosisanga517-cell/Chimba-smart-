# Engine data requirements matrix

This matrix describes the payload the current adapters actually consume.
Dataset records are assembled server-side from the selected project; they are
not arbitrary client-selected files. `/projects/{pid}/engine-readiness`
evaluates current readiness, and `/jobs` accepts engine parameters. See
[engine adapters](../backend/app/engines/__init__.py),
[job preparation and API routes](../backend/app/main.py), and the
[data contract](./DATA_CONTRACT.md).

| Engine | Required persisted data | Engine-specific parameters / validation | Incomplete-data behavior |
|---|---|---|---|
| `trend2d` | At least 4 independent surface samples of one selected sample type with finite `g/t` assays and projected coordinates. | `sample_type`; regression rejects ambiguous ties, insufficient points, or degenerate fit. | Readiness/job validation lists missing/ambiguous sample type or insufficient/invalid data. |
| `orientation` | One or more strike/dip orientation records. | No material parameters; uses surveyed measurements preferentially and preserves a phone-compass caveat. | Job rejected if no measurements. |
| `idw` | At least 3 distinct projected locations for one sample type with usable `g/t` assay and QA/QC eligibility. | `sample_type`, `power` 0.5–5, `grid_size` 5–100, optional `max_distance_m`. | Rejects inadequate/duplicate spatial support or invalid parameters; distant cells remain no-data. |
| `pykrige` | At least 5 distinct projected locations for one sample type with usable `g/t` assay and QA/QC eligibility. | `sample_type`, supported variogram model, `grid_size` 5–100, optional distance mask. | Rejects inadequate spatial support and unsupported model; warns that small datasets weaken variogram fitting. |
| `downhole_composite` | Downhole assay intervals with hole ID, `from_m`, `to_m`, value and consistent units; only eligible primary, non-blocked, above-detection rows contribute. | `composite_length_m` 0.1–10 and `minimum_coverage` 0–1. | Rejects absent assay intervals or invalid unit mixtures/parameters; gaps remain explicit via coverage. |
| `resource_block_model` | Drillhole collars (`kind=hole`) with elevation, downhole survey stations, assay intervals, and usable QA/QC-filtered composites; density/domain requirements are validated by the estimator. | Domain, `estimation_method` (IDW/3D kriging), block size, search radius, density or domain density map, cut-off/top-cut/sensitivity, dip convention, survey extrapolation controls. | Rejects absent collars/survey/assays, missing elevations, ambiguous domain/density, invalid dip convention, or unsupported estimation settings; warnings preserve extrapolation assumptions. |
| `gempy` | At least 3 XYZ contacts per named surface, at least 3 points per surface, explicit 6-value extent; current UI can derive contacts from qualifying drillhole lithology intervals. | Resolution is three integers 5–60; optional surface order, structural group and orientations. Up to 12 named surfaces and 5,000 contacts. | Readiness reports insufficient contacts/extent; adapter rejects invalid surface support/resolution and does not fabricate a model. |
| `loopstructural` | At least 3 XYZ constraints plus `[origin, maximum]` three-dimensional bounds; current UI derives constraints from drillhole contacts and orientations. | `grid_size` 5–50, `nelements`, feature name; constraints may carry gradients and/or scalar contact values. | Rejects insufficient constraints/bounds; finite scalar grid is required. Mesh extraction can be unavailable even when scalar values exist. |
| `pygimli` | Measured inversion requires one saved ERT survey, at least 4 electrodes with finite E/N/elevation, supported named array, positive spacing, declared elevation datum, projected project CRS in metres, all electrodes/measurements quality `good`, unique in-range A/B/M/N quadruples, and positive measured apparent resistivity. | `survey_id`, `analysis_type=inversion`, relative error 0–0.5; forward-only manual input has electrodes and A/B/M/N and is labelled synthetic. | Per-survey readiness shows errors. Missing elevations/CRS/datum/spacing, nonlinear 2D geometry, poor-quality readings or absent `rhoa` prevent inversion. |
| `pygslib` | No supported ChimbaSmart input contract because the native dependency is blocked. | No runnable job parameters. | Adapter is deliberately unavailable; no substitute result is claimed. |

## Provenance and coordinate contract

- Every synced observation has a record UUID, project ID, device ID, source
  method, client creation/update timestamps, and CRS. The server computes
  the content hash; client hashes are not trusted as authoritative.
- Field GPS capture stores the device-reported accuracy in metres and the
  timestamp of the GPS fix (`gps_timestamp_utc`) in the source payload. A
  record-save timestamp is separate from the GPS-fix timestamp.
- Coordinates for interpolation/modeling are projected by dataset preparation
  using project CRS metadata; missing/invalid coordinates are not replaced
  with guessed values. ERT measured inversion additionally requires complete
  projected CRS, coordinate units, and vertical-datum metadata.
- Source record UUIDs, warnings, engine version, parameters, input hash and
  input snapshot are persisted for job reproducibility. Derived model
  constraints do not replace original observations.
- Device GPS and phone altitude are not represented as survey-grade control.
  Elevation provenance and reported accuracy must be retained and reviewed.
