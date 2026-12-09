# Geological domain and wireframe validation

## Current implementation

The block model assigns composites to a selected lithology domain using
lithology interval midpoint membership. The regular 3D grid is not a
closed-wireframe-constrained model.

Every emitted block now carries `boundary_or_uncertain` membership and an
explicit basis; the result clearly states that closed-wireframe support does
not exist.

## Not implemented

- Interpreted surface/solid/fault domain storage.
- Topology validation and self-intersection/gap/overlap checks.
- Boundary/inside/outside membership against closed solids.
- Domain-version approval and surface-displacement comparison.

## Status

PARTIALLY IMPLEMENTED. Estimation is not outside the selected domain in the
current code, but it cannot prove that every estimated block is inside a
closed geological solid. This remains boundary/uncertain by default.
