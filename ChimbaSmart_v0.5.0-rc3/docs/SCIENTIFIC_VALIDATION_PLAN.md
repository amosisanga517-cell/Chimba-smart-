# Scientific validation plan

## Status: not performed

No real mine/field dataset, instrument acquisition, external reference
calculation, or independent expert review has been completed for this
engineering task. Existing synthetic known-answer cases establish limited
software behavior only. They are not evidence of geological accuracy,
survey-grade measurement, resource classification, or regulatory compliance.
The existing [field-validation plan](./FIELD_VALIDATION_PLAN.md) specifies
field datasets, approvals, independent checks, and evidence retention; this
document defines the per-engine and release acceptance protocol.

## Preconditions

1. Obtain written authorization for the real dataset, processing, storage and
   reviewer access. Preserve the source data read-only and record checksums.
2. Agree on coordinate reference system, coordinate epoch where relevant,
   vertical datum, units, instrument calibration, laboratory method and
   project-specific acceptance tolerances before calculating outputs.
3. Assign an independent qualified geologist/geophysicist or laboratory
   reviewer. Record qualifications, conflicts, decisions and signatures.
4. Use original records and raw acquisition values. Do not construct missing
   observations or replace them with generated fixtures.
5. Freeze software version, engine version, parameters, input snapshot and
   input hash for each validation run.

## Engine-specific independent checks

| Engine | Required real evidence and independent comparison |
|---|---|
| `trend2d` | Survey-controlled sample locations and certified assays; independently project coordinates and recompute the stated trend/regression, included/excluded points and residuals. Expert reviews whether a planar log-grade trend is geologically meaningful. |
| `orientation` | Independently remeasured structural orientations with instrument/method, convention and location provenance; compare circular mean and right-hand-rule conversion. |
| `idw` | Approved sample/assay data; independently recompute selected grid cells and support-distance masks; geological reviewer checks extrapolation and grid extent. |
| `pykrige` | Real spatially supported assays; independently review variogram fitting/model choice, prediction and variance at selected cells, leave-one-out/holdout behavior, masking and sensitivity. No default parameter is treated as an approved model. |
| `downhole_composite` | Original laboratory intervals with units/QA flags; independently recompute interval overlap, length weighting, residual bins, coverage, duplicate exclusions and source identifiers. |
| `resource_block_model` | Validated collars, surveys, geology, assays, batch QA/QC, domain and density evidence; independent desurvey/composite/tonnage calculations and model validation by a competent person. Establish any classification criteria separately. This adapter does not by itself produce a compliant resource estimate. |
| `gempy` | Expert-reviewed contacts, surface order, structural relationships and field orientations; compare cross-sections/surfaces with independent mapping/drillhole interpretation. Review every inferred or derived orientation. |
| `loopstructural` | Expert-reviewed orientation/constraint data and topology; compare scalar fields and extracted surfaces with independent sections, mapped structures and an established reference model. |
| `pygimli` | Original ERT acquisition, electrode geometry, array, contact-quality records, error estimates and CRS/datum; geophysicist independently validates geometry, geometric factors, error model, convergence, residuals and sections against established software/reference cases. |
| `pygslib` | Remains blocked. Before any validation, obtain a reproducible supported runtime and resolve component-level licensing/provenance; then use official reference fixtures and an independent reviewer. No substitute is asserted. |

## Acceptance and evidence

- Pre-register exact datasets, engine versions, parameters, expected checks,
  independent implementation/reference source, and reviewer-specific
  tolerances.
- Reconcile row counts, source UUIDs, units, datum, CRS, GPS accuracy and
  timestamps to the originals. Independently transform surveyed control
  points and recompute representative calculations.
- Record failures, excluded observations, unresolved conflicts, warnings,
  input/output hashes, outputs, reviewer comments and corrective actions.
- A failed critical check, missing source provenance or unresolved reviewer
  disagreement blocks field validation for that workflow.
- Final validation report must identify tested and untested workflows,
  dataset provenance, independent reviewer and signed acceptance/rejection.

Do not claim field validation until the above evidence exists. Do not claim a
Mineral Resource/Reserve statement, JORC/NI 43-101 compliance, or survey-grade
GPS accuracy from synthetic tests or application output.
