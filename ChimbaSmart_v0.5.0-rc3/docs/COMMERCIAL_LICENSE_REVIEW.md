# Commercial license review

## Status: BLOCKED / NOT COMMERCIALLY CLEARED

The repository-level license intentionally records that no project-level
license grant is made. Existing third-party audit documents identify PyGSLIB
and mixed licensing concerns, but no final legal review or complete SBOM
attribution review has been supplied.

## Existing dependency areas

- FastAPI, SQLAlchemy, Alembic, Pydantic and supporting packages.
- NumPy/SciPy/PyKrige.
- GemPy, LoopStructural and pyGIMLi.
- OpenPyXL.
- PostgreSQL/PostGIS/Redis.
- WeasyPrint/Pillow.
- Android, Gradle, Flutter and Capacitor dependencies.

## Required actions

- Generate an exact machine-readable SBOM for runtime and build environments.
- Inventory direct and transitive licenses and reciprocal-license obligations.
- Add third-party notices and source notices where required.
- Obtain legal review for GemPy, LoopStructural, PyKrige, pyGIMLi,
  OpenPyXL, PostGIS/Redis and Android distribution.
- Keep PyGSLIB blocked until native licensing/provenance and source
  obligations are resolved.
- Select a project license and approve distribution only after owner/legal
  sign-off.
