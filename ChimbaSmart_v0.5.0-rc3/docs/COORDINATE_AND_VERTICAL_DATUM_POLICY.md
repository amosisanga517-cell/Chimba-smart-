# Coordinate and vertical datum policy

## Current implementation

Projects store projected CRS, coordinate units and elevation datum.
Pyproj is used for projected coordinate conversion and CRS metadata is
validated. Original and transformed coordinates are not always separately
versioned in a dedicated import manifest.

## Safety policy

- No UTM zone or mine-grid CRS is inferred silently.
- Missing or invalid ERT CRS/datum is rejected.
- Phone altitude is not survey-grade collar elevation.
- Survey/derived/model coordinates must remain distinguishable.

## Status

PARTIALLY IMPLEMENTED. Independent transformation control tests and custom
mine-grid/pipeline provenance remain required.
