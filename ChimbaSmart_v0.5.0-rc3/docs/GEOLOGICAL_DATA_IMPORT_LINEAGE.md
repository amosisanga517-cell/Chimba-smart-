# Geological data import lineage

## Implemented

CSV/XLSX imports now create a migration-backed import manifest containing:

- project and record type
- original filename
- SHA-256 file hash
- format
- mapping configuration
- software version
- importing user
- total/accepted/rejected/duplicate/warning counts
- status
- rejected-row report
- UTC creation time

Re-importing the same file hash and record type in the same project is
rejected with the existing manifest ID, preventing duplicate import records.
Successful and rejected imports are audited in a database transaction.

## Not implemented

- Original file retention in import storage.
- GeoJSON, Shapefile, GeoPackage, DXF, LAS and laboratory certificate parsers.
- Preview and mapping UI.
- Reconciliation and rejected-row download for every import endpoint.
