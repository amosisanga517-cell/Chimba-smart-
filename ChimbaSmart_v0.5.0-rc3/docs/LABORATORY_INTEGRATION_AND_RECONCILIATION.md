# Laboratory integration and reconciliation

## Current implementation

Assay, batch, certificate reference, detection limit and QA/QC fields exist.
Laboratory registry, certificate file storage/hash, reissued certificate
versions and discrepancy reconciliation are incomplete.

## Status

NOT IMPLEMENTED / NOT VERIFIED.

## Required checks

- Reconcile original certificate to sample IDs and batch counts.
- Detect missing/unexpected/duplicate IDs and units/detection-limit changes.
- Store original certificate and cryptographic hash.
- Reissue/correct results without overwriting prior results.
- Preserve approval and rejected-result history.
