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

PARTIALLY VERIFIED. GitHub Engine CI has worker/heartbeat evidence, but Redis
kill and worker crash fault injection remain NOT VERIFIED.
