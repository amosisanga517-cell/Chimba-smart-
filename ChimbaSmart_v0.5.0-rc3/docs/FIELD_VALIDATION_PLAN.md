# ChimbaSmart field-validation plan

## Status

**Not performed.** No real mine or field dataset, instrument-control survey,
or independent geological/geophysical review was supplied for this work.
Synthetic fixtures and software tests verify software behavior only; they are
not evidence of geological accuracy, survey-grade positioning, or resource
classification. Do not describe this plan as completed validation.

## Data and approvals required before field work

Obtain written project-owner approval, participant consent, data-use terms,
and a qualified geologist/geophysicist responsible for the review. Preserve
source files unchanged, record their checksums, and document project, site,
collection dates, instruments, calibration status, operators, coordinate
reference system (including datum/epoch where applicable), vertical datum,
units, and laboratory methods. Exclude confidential or restricted data unless
the owner has authorized its use.

Use representative, independently verified field records for each workflow:

- **Location and field observations:** device GNSS fixes with reported
  accuracy and timestamps, plus surveyed control points or an independently
  checked reference dataset; include observations with poor fixes, absent
  elevation, and known coordinate-reference metadata.
- **Geological mapping and structures:** mapped contacts, lithology, faults,
  and paired strike/dip measurements with the measurement convention,
  instrument/method, observer, location uncertainty, and independent
  re-measurements by a qualified geologist.
- **Samples and assays:** sample register, chain of custody, laboratory
  certificates, raw units and detection limits, and the associated blanks,
  certified reference materials, and duplicates for the same batches.
- **Drillholes:** authoritative collars and elevation sources, downhole
  survey stations, original assay/lithology intervals, hole depths, and
  independently checked interval and desurvey calculations.
- **Geophysical surveys:** original instrument readings, acquisition
  sequence, electrode coordinates/elevations, array and spacing, contact or
  repeatability diagnostics, measurement-error estimates, and CRS/vertical
  datum documentation. A file containing only interpreted values is not a
  substitute for raw acquisition provenance.

If a data class is unavailable or cannot be independently checked, mark that
workflow **not validated** rather than substituting synthetic or inferred
records.

## Independent checks and acceptance criteria

Before processing, the responsible domain expert must define and approve
project-specific tolerances based on instrument specifications, survey
control, laboratory QA/QC protocols, and the intended use. Do not invent a
universal numeric threshold after seeing the results.

1. Reconcile imported row counts and stable source IDs against the originals;
   verify units, coordinate order, CRS, datum, timestamps, GPS accuracy, and
   provenance. Independently calculate selected coordinate transformations
   and compare against known control points.
2. Have a qualified geologist independently check the strike/dip convention,
   dip-direction consistency, duplicate field measurements, mapped features,
   and any derived orientation or surface interpretation.
3. Reconcile every collar and downhole interval to the source register.
   Independently recompute selected minimum-curvature desurvey paths,
   interval overlaps/gaps, length-weighted composites, unit conversions, and
   retained source-record IDs.
4. Have a laboratory reviewer assess each assay batch's blanks, standards,
   duplicates, detection limits, certificates, and any waiver. Confirm that
   the application preserves raw values and does not silently select
   conflicting assays.
5. For each engine used, pre-register the exact input dataset and parameters.
   Compare selected outputs with an independent, established implementation
   or official reference example where one exists. Review residuals,
   uncertainty/misfit diagnostics, extrapolation masks, and sensitivity to
   reasonable parameter changes with a qualified domain expert.
6. For ERT, have a geophysicist verify electrode geometry, array sequence,
   datum, measurement error model, quality exclusions, and inversion
   settings. Compare against independent software/reference results and
   review the original field acquisition. Synthetic forward or inversion
   examples do not satisfy this step.
7. Record disagreements, defects, excluded records, software versions,
   reviewer decisions, and corrective actions. A second reviewer should
   independently reproduce a sample of calculations and confirm the final
   evidence package.

The expert and project owner must document acceptance criteria and sign-off
before the results are used operationally. Any failure or unresolved
disagreement blocks that workflow from being declared field-validated.

## Offline and device acceptance in the pilot

On the actual supported devices and browsers, repeat capture with network
available, intermittent, and unavailable; close and restart the app/device;
reopen the project; and verify that records, attachments, original timestamps,
GPS accuracy, provenance, and sync/conflict status survive. Exercise retries,
duplicate submissions, rejected uploads, and conflicting edits on a second
authorized device. Confirm that a failed upload leaves the local original
available and that a resolution is auditable and never silently overwrites a
newer value.

## Evidence package and reporting

Retain the approved protocol, source checksums, de-identified test extracts
where permitted, instrument/laboratory records, run IDs and input hashes,
software and engine versions, independent calculations, expert comments,
discrepancy log, sync/restart evidence, and signed acceptance or rejection.
Report which workflows were tested, which were not, sample sizes and known
limitations. Do not claim survey-grade accuracy, scientific validation,
Mineral Resource/Reserve classification, or regulatory compliance unless
separately established by the appropriate evidence and competent reviewers.
