# Scientific reproducibility manifest

## Current implementation

Jobs persist engine, engine version, parameters, input hash, input snapshot,
validation report, result, warnings and timestamps. Data preparation includes
QA/QC and derived values.

## Missing manifest fields

- Dataset/project version.
- Source record versions.
- Adapter/dependency lock.
- Python/library/native operating environment details.
- CRS/datum/unit conventions.
- Geological domain and interpretation version.
- Execution lease/worker identity.
- Deterministic rerun comparison.

## Status

PARTIALLY IMPLEMENTED. Remaining work is migration-backed and machine-readable
job execution metadata, plus a two-job comparison report.
