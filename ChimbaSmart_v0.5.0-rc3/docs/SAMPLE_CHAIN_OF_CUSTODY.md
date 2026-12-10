# Sample chain of custody

## Current implementation

Sample and assay records, sync provenance and attachment records exist.
Append-only sample custody events are now implemented through migration 0018
and project-scoped API routes. Events record batch, parties, transfer method,
seal, condition, location, timestamp, signature evidence and discrepancies.
Ordinary endpoints expose history but there is no update/delete route.

## Status

PARTIALLY IMPLEMENTED. Dispatch/acceptance/laboratory lifecycle stages can
be represented, but complete sample numbering/barcoding and custody UI remain.

## Required entities/events

Creation, numbering, bagging, sealing, dispatch preparation/approval,
courier handover, laboratory receipt/acceptance/rejection, preparation,
analysis, certificate receipt and approval. Each transfer must be append-only
and include actors, time, location, method, seal, condition and evidence.
