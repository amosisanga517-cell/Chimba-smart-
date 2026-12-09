# Fault injection test report

## Executed

- Oversized requests and invalid payload tests.
- Worker launch unit tests.
- PWA offline and attachment failure E2E.
- 413 upload E2E with retained local photo.
- Stale/running job cancellation tests.
- Redis/PostGIS service tests where CI services are available.

## Not executed

- Database unavailable during sync.
- Redis unavailable during submission.
- Worker killed during kriging.
- Upload interrupted at 99%.
- Corrupt IndexedDB recovery.
- Large dataset memory limits.
- Device reboot/battery loss.

## Status

NOT VERIFIED for the full fault-injection matrix.
