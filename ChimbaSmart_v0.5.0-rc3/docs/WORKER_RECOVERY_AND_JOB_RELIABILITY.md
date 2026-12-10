# Worker recovery and job reliability

## Current implementation

RQ queues and isolated engine workers exist. Stale queued/running jobs expire
and can be failed. Job idempotency deduplicates identical in-flight requests.

## Remaining reliability requirements

- Worker heartbeat/lease/timeout monitoring.
- Redis and worker restart fault injection.
- Dead-letter policy.
- Duplicate execution and retry proof.
- Worker memory and dependency failure tests.
- Result immutability after successful completion.

## Status

PARTIALLY VERIFIED. Implemented and tested:

- Persistent execution attempt, worker identity and lease-expiration columns.
- Duplicate execution cannot overwrite a completed result.
- Expired running leases can be reclaimed once.
- Stale queued/running jobs fail when neither lease nor completion is valid.
- Worker entry point records hostname/PID identity.

GitHub Engine CI has worker/heartbeat evidence, but Redis kill, worker crash,
memory exhaustion, dead-letter and real retry fault injection remain NOT
VERIFIED.
