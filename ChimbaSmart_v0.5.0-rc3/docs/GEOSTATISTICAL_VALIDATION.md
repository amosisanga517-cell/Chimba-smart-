# Geostatistical validation

## Implemented

- Descriptive statistics.
- Histogram.
- 2D rectangular cell declustering weights.
- Omnidirectional experimental variogram bins.
- Spherical, exponential and Gaussian fit diagnostics.
- Nugget, sill, range, SSE, RMSE and mean-error metrics.
- Leave-one-out IDW point diagnostic cross-validation.
- PWA numerical/variogram/result display.
- New `geostatistics` engine and input validation.

## Limitations

- 2-point variogram fitting is explicitly marked insufficient/diagnostic.
- Directional variograms, anisotropy ellipsoid fitting and approved-domain
  variography require further implementation.
- Ordinary kriging and block kriging need approved domain and variogram
  evidence; the existing PyKrige paths are exploratory.
- Leave-one-out IDW is not a substitute for spatially informed validation.
- No independent published dataset or expert variogram review has been used.

## Required acceptance evidence

| Test | Independent reference | Status |
|---|---|---|
| Descriptive statistics | Independent spreadsheet/reference | NOT VERIFIED |
| Experimental variogram | Published/official example | NOT VERIFIED |
| Variogram fit | Independent geostatistics implementation | NOT VERIFIED |
| Ordinary kriging | Official PyKrige or established example | NOT VERIFIED |
| Spatial CV | Spatially grouped reference dataset | NOT VERIFIED |
| Sensitivity | Pre-registered parameter matrix | NOT IMPLEMENTED |
