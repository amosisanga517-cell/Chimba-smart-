# Engine output and UI matrix

The PWA renders persisted job results from `/jobs/{id}` and exposes result,
input-snapshot, and PDF-report endpoints. JSON preserves nested output;
CSV is a convenience where result structures can be represented as rows.
See [result rendering and export](../frontend/field-workflows.js) and
[job API routes](../backend/app/main.py).

| Engine | Numerical output shown | 2D / table | Interactive 3D | Exports / limitations |
|---|---|---|---|---|
| `trend2d` | Fit method, sample counts, R², confidence, bearing, model coefficients, observed/predicted/residual values and inlier state. | Color grid with sample points plus a numerical sample table. | No. | Job JSON, input JSON, CSV where supported, PDF report. No uncertainty surface is claimed. |
| `orientation` | Mean strike/dip and source kind. | Numeric summary. | No. | JSON/input/PDF; phone-compass measurement quality is warned. |
| `idw` | Method, power, sample type/count, CRS, masked-cell count, distance mask and warnings. | Color grid overlaid with input sample points. | No. | JSON/input/CSV/PDF; masked cells remain empty rather than extrapolated. |
| `pykrige` | Variogram model, sample count, grid values, variance, mask and warnings. | Color grid and summary; variance is retained in JSON and identified in metadata. | No. | JSON/input/CSV/PDF; variogram uncertainty is not field-validated. |
| `downhole_composite` | Composite interval, grade/unit, covered metres and coverage. | Table (first 100 rows in the UI) with total count and input hash. | No. | Full JSON/input/CSV/PDF; UI intentionally caps displayed rows and reports the cap. |
| `resource_block_model` | Estimation method, variogram, domain, composite and block counts, cut-off totals, tonnes, contained metal, average grade, top-cut, leave-one-hole-out cross-validation and cut-off sensitivity. | Numerical tables. | Yes: block cells colored by estimated grade, with selectable cells. | JSON/input/CSV/PDF; exploratory block estimates are explicitly not a Mineral Resource/Reserve. |
| `gempy` | Surface count/names, CRS, input hash, extent, resolution, surface ordering and orientation warnings. | Summary. | Yes, when actual surface meshes exist; labels identify meshes as surfaces, not block cells. | JSON/input/CSV/PDF. No mesh means the viewer remains hidden; result is not replaced by a static image. |
| `loopstructural` | Scalar-grid dimensions, finite/no-data count, surface names and CRS. | Summary; scalar values remain available in JSON and CSV when meshes are absent. | Yes only when surface meshes are returned; otherwise the UI states that the scalar grid has no mesh. | JSON/input/CSV/PDF; a scalar grid is not misrepresented as a mesh. |
| `pygimli` | Measured inversion: model-cell resistivity, χ², relative RMS, mesh/measurement counts, measured apparent resistivity and quadrupoles. Forward mode: simulated apparent resistivity explicitly labelled as synthetic forward output. | Resistivity-section canvas plus measurement table for inversion; forward table has a simulation-only label. | No volumetric viewer; section is a 2D canvas visualization. | JSON/input/CSV/PDF. The section display is exploratory and has no field-validation claim. |
| `pygslib` | None; adapter blocked. | None. | None. | No export; unavailable status must remain explicit. |

## Shared result behavior

- A completed engine response opens the actual persisted result and clears
  stale geometry before rendering a new or failed job.
- Queued/running/failed/rejected/cancelled states, validation errors and
  warnings are displayed rather than replaced with a generic success state.
- Job metadata includes engine/version, selected project, CRS, input hash,
  execution duration, validation status, and available input/result
  references.
- The browser's Canvas2D viewer uses triangles/cubes and a depth-sorted
  projection with rotate, pan, zoom and approximate picking. It is not a
  GPU-backed scene graph, a geological cross-section editor, or a substitute
  for specialist 3D interpretation software; see
  [3D viewer capabilities](./3D_VIEWER_CAPABILITIES.md).
