# Data quality and QA/QC

## Implemented controls

- Strict finite-number Pydantic models for collar, survey, interval,
  sample, assay and geological records.
- Strike/dip and dip-direction consistency.
- Survey and interval duplicate/overlap/depth bounds checks.
- Below-detection and detection-limit handling.
- Blank, standard and duplicate control support for sample and interval assays.
- QA waivers with reason, actor, creation/revocation and audit events.
- Failed/unresolved controls block grade workflows unless explicitly waived.
- Source record UUID preservation in engine datasets and outputs.
- GPS accuracy and fix timestamp provenance for PWA/Flutter observations.
- XLSX and CSV strict import using the same Pydantic validation pipeline.

## Controlled corrections

Geological corrections are submitted with original payload, corrected payload
and reason. Corrections remain pending until reviewed. Approval applies a
typed validation and reprojection and creates a new server record/version;
the original payload remains in correction history. Rejection retains the
original and records the reviewer.

## Remaining QA/QC work

- Laboratory certificate reconciliation workflow and document parser.
- Field duplicates, coarse duplicates, pulp duplicates and laboratory repeats
  in one consistent batch dashboard.
- Contamination, precision/bias/control-chart algorithms and alerting.
- Corrective action tracking and approval history UI.
- Independent laboratory evidence and competent-person sign-off.
