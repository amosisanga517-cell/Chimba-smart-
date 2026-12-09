# Scientific validation report

## Status

NOT VERIFIED / NOT FIELD VALIDATED.

The repository has real mathematical/scientific implementations and
synthetic/real-library acceptance tests, but no mine dataset or independent
expert sign-off. Existing software cannot be described as scientifically
accurate or resource-classified.

## Engine status

| Engine | Status | Evidence | Remaining requirement |
|---|---|---|---|
| Trend 2D | NOT VERIFIED | Unit/API and PWA tests | Independent field dataset and expert review |
| Orientation | NOT VERIFIED | Unit/API tests | Instrument/provenance review |
| IDW | NOT VERIFIED | Engine tests | Domain and spatial support review |
| PyKrige | NOT VERIFIED | Real-library acceptance | Variogram, anisotropy and domain approval |
| Downhole composite | NOT VERIFIED | Numerical tests | Independent metal-conservation reference |
| Resource block model | NOT VERIFIED | Synthetic 3D tests | CP review, density validation, classification |
| Geostatistics | NOT VERIFIED | Local module tests | Independent variogram/reference examples |
| GemPy | NOT VERIFIED | Real-library synthetic CI | Geological expert/field validation |
| LoopStructural | NOT VERIFIED | Real-library synthetic CI | Fault/fold/topology validation |
| pyGIMLi | NOT VERIFIED | Real-library synthetic acceptance | Real field acquisition/geophysicist review |
| PyGSLIB | BLOCKED | Native/runtime licensing unavailable | Supported runtime and official references |

## Independent tests still required

- Minimum-curvature inclinations against an independently calculated
  reference dataset.
- Composite metal accumulation and unequal interval reference.
- Variogram fit against official/independent examples.
- Kriging results and variance with published test data.
- Coordinate transformations against surveyed control points.
- pyGIMLi inversion residual and mesh against independent software.
- GemPy/LoopStructural field contacts against expert interpretation.
