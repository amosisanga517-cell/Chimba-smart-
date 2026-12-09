# Sample chain of custody

## Current implementation

Sample and assay records, sync provenance and attachment records exist.
Custody transfer events, seal numbers, dispatch approvals and append-only
sender/receiver signatures are not implemented.

## Status

NOT IMPLEMENTED for a complete custody workflow.

## Required entities/events

Creation, numbering, bagging, sealing, dispatch preparation/approval,
courier handover, laboratory receipt/acceptance/rejection, preparation,
analysis, certificate receipt and approval. Each transfer must be append-only
and include actors, time, location, method, seal, condition and evidence.
