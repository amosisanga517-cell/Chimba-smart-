# Drillhole and core logging specification

## Implemented

- Collar, survey, assay and lithology interval capture/import.
- Hole depth, survey depth/azimuth/dip and interval overlap validation.
- Minimum-curvature desurvey and dip-convention handling.
- Missing/extrapolated survey coverage now rejects by default; explicit
  authorization and reason are required in the resource/derived-model path.

## NOT IMPLEMENTED

- Drill type/configurable hole status.
- Rig/contractor/start/completion and planned depth workflow.
- Core recovery/run/lost-core/RQD/fracture data.
- Structured grain, texture, alteration, mineralization, oxidation,
  geotechnical and logging-confidence dictionaries.

The database and UI must add dedicated migration-backed entities; CSV/XLSX
logging imports must use the same strict reconciliation pipeline.
