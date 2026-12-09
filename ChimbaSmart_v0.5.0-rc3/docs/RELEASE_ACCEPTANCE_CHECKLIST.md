# Release acceptance checklist

| Criterion | Status | Evidence/next step |
|---|---|---|
| Critical backend tests | PASS | 139 local pass, 8 explicit environment skips; PR CI 135 pass, 6 skips |
| Database migrations | PASS locally | Fresh SQLite head and Alembic metadata check; PostGIS service remains environment-verified |
| Real scientific engine acceptance | NOT VERIFIED | 13 real-library cases passed in PR Engine CI; no field validation |
| Independent geostatistics reference | NOT IMPLEMENTED | `GEOSTATISTICAL_VALIDATION.md` |
| Independent drillhole geometry | NOT VERIFIED | Numerical tests exist; independent external reference missing |
| QA/QC workflows | NOT VERIFIED | Core controls/waivers/corrections exist; certificate dashboard still incomplete |
| Cross-tenant isolation | NOT VERIFIED | Organization test exists; organization provisioning and external security review remain |
| PWA offline restart/multi-device | NOT VERIFIED | PWA E2E passed; physical restart/multi-device pilot remains |
| Android physical acceptance | BLOCKED | GitHub build passed; owner hardware/signing unavailable |
| Backup complete restore | BLOCKED | Scripts/CI partial; isolated database+attachment restore unavailable |
| Licensing/SBOM | BLOCKED | Existing SBOM and legal review not complete |
| Scientific limitations | PASS | Reports clearly state limitations |
| Critical unresolved security defect | NOT VERIFIED | No critical source defect found in reviewed changes; external review absent |
| Production operations | BLOCKED | Owner infrastructure, monitoring and runbooks required |

No release or merge is authorized solely by this checklist.
