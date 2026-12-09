# Scientific 3D viewer specification

## Current implementation

Canvas2D projections display block cells and GemPy/LoopStructural meshes.
The viewer supports projection rotation/pan/zoom and approximate selection.

## Status

NOT VERIFIED as a scientific interpretation environment.

## Required staged upgrade

WebGL scene, drillhole traces, assay/lithology intervals, structural planes,
fault surfaces, solids, block models, ERT sections, slicing/clipping, scale,
coordinate/vertical-datum legends and server-side LOD.

Measured, derived, interpreted and simulated geometry must remain visually
and metadata-distinguishable. Display down-sampling must never alter export.
