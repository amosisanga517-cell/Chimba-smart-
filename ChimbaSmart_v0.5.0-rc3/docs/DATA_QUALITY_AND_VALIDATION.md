# Data quality and validation

## Collection and persistence

- PWA records are written to IndexedDB before the synchronization attempt.
  Browser stores include pending records, rejected acknowledgements, photos,
  server records, metadata and conflicts. Flutter records/attachments are
  persisted in local SQLite and app-private files before network sync.
- UUIDs, project, device, source method, record timestamps and CRS form the
  sync envelope. Client-provided content hashes are advisory; the server
  calculates its own hash.
- GPS capture preserves device accuracy in metres and the actual fix
  timestamp (`gps_timestamp_utc`) separately from record creation time.
  Phone altitude is explicitly approximate; missing elevation is not
  silently changed to zero for measured ERT inversion.
- Original field payloads remain in the synced record store. Engine inputs
  preserve source identifiers and carry an input hash/snapshot. Derived
  composites, contacts and model constraints do not replace source records.

## Validation and controls

| Data class | Current validation/control |
|---|---|
| Strike/dip | Strike range 0–360°, dip 0–90°; paired values; right-hand-rule dip direction consistency within the UI tolerance; source kind retained. |
| Coordinates/CRS | Finite/required coordinate checks; project projected CRS validation rejects geographic CRS; supported coordinate units are metres. CRS metadata editing is audited and does not transform existing data. |
| GPS quality | Reported device accuracy is retained and displayed; poor collar/sample fixes trigger warnings/confirmation. Device measurements are not described as survey-grade. |
| Elevation | Source/provenance fields retained; phone altitude is approximate. Drillhole 3D and measured-data ERT require elevation; missing ERT electrode heights now cause readiness/validation errors rather than an invented zero. |
| Samples/assays | Project-scoped sample uniqueness; assay records are separate and may arrive later; negative/non-finite grades rejected; units and detection limits are explicit; conflicting/multiple primary assay selection is surfaced. |
| QA/QC | Blank, standard, duplicate, batch, certified value, tolerance, detection limit, below-detection and auditable waiver fields are represented. Failed/unresolved controls block relevant grade use; source values remain preserved. |
| Drillholes | Collar depths, survey azimuth/dip/depth and intervals are range-checked; intervals beyond collar depth, duplicate survey depths, overlaps, inconsistent units and insufficient coverage are rejected or warned. Desurvey/compositing retains source linkage. |
| ERT | Survey-specific electrodes/measurements, finite coordinates, distinct/ranged A/B/M/N indices, duplicate configurations, apparent-resistivity values, quality, spacing, array and CRS/datum requirements are validated. |
| Sync and attachments | Idempotent record UUID/hash acknowledgement; same ID/different payload creates a resolvable conflict. Failed attachment upload keeps local Blob/file with visible retry error. Conflicts preserve incoming/existing payloads. |

## Automated evidence

The test suite includes strike/dip and orientation, finite values, CRS,
duplicate sample/ERT configuration, assay unit/QA/QC, drillhole interval,
desurvey/compositing, source-ID/provenance, sync idempotency/conflict,
authorization, migration, persistence and engine preparation cases.
GitHub Actions also includes PWA offline/reload, attachment retry and
real-backend engine-result browser paths.

The implementation PR CI run recorded 135 backend tests passed and 6 skipped;
the six skips are optional engine tests because those libraries run in the
separate engine workflow. That workflow ran 46 tests and 13 real-library
acceptance cases with no skips, plus one real-backend engine UI E2E. PWA UI
smoke passed 43/43 and PWA offline/sync E2E passed 2/2. Flutter/PWA and
Android workflows passed. The local Python 3.12 run recorded 133 passed and
8 skipped because local Redis/PostGIS and optional engine packages were not
configured. Local browser smoke could not launch because
`libatk-1.0.so.0` was unavailable; local Flutter was unavailable, but both
were exercised successfully by PR CI. No test failures were observed in the
local or PR checks.

## Known gaps

- No supplied real field data, independent coordinate control, lab certificate
  review, instrument calibration check, expert geological interpretation,
  independent ERT comparison, or competent-person sign-off.
- Device restart acceptance on physical supported devices is not demonstrated
  by browser page-reload testing.
- Server accepts client timestamps as supplied; there is no evidence of
  device-clock accuracy attestation. GPS fix timestamps should be treated as
  reported device metadata, not trusted time authority.
- Separate company tenancy is not represented in the current schema.
- Optional engine dependencies are not covered by the same `pip-audit` gate
  as core requirements.

The independent scientific/field protocol is in
[SCIENTIFIC_VALIDATION_PLAN.md](./SCIENTIFIC_VALIDATION_PLAN.md).
