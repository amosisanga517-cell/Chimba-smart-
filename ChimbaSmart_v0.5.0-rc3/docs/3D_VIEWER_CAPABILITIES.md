# 3D viewer capabilities

## What the current PWA viewer does

`field-workflows.js` draws the engine's serialized geometry into an HTML
Canvas2D element:

- Resource block models draw estimated block-cell faces, color cells by
  grade, show the displayed/total block counts, and expose an approximate
  nearest-cell selection label.
- GemPy and LoopStructural outputs draw returned triangle meshes and label
  them as geological surfaces, not as block cells.
- Pointer drag rotates the projected 3D view; Shift-drag or supported
  alternate drag pans; the wheel zooms. A 2D plan-projection toggle is
  available for supported geometry.
- Geometry is depth-sorted for drawing. Large block arrays are down-sampled
  for display; surface triangle rendering is capped for responsiveness.
- Mesh bounds/counts and engine/surface labels are shown. LoopStructural
  scalar data without extracted mesh stays numerical and is not shown as a
  fabricated surface.

This is an **interactive 3D projection viewer**, not a static image. It is
also not a full scientific 3D rendering/interpretation environment: the
renderer is Canvas2D, uses simplified faces and approximate picking, and has
no scene graph, clipping planes, geological legends/stratigraphic controls,
volume rendering, mesh editing, or survey-grade spatial interaction.

## Inputs and result data

- Block cells use returned model coordinates, block size, grade and density
  fields; 3D meshes use returned vertices, triangle indices, names and CRS.
- The viewer does not independently transform CRS or elevation datum.
  Project/result CRS and vertical datum must be checked before interpreting
  relative geometry.
- Geometry sampling/render caps are display-only. The persisted job result
  and JSON export remain the authoritative complete output.
- An empty, malformed, or missing mesh hides the mesh viewer and leaves the
  numerical result and error/warning visible.

## Not currently available

- Interactive 3D viewer in Flutter/mobile.
- GPU/WebGL visualization, full-volume rendering, arbitrary sections,
  clipping/slicing, contour legends, and editing/annotation of geological
  surfaces.
- Cross-engine common coordinate transformation or display-grade guarantee.

## Verification

The real-backend engine UI acceptance workflow checks block-model display,
GemPy and LoopStructural mesh visibility/labels, and measured-data ERT's
separate 2D section. These fixtures are synthetic. Local browser execution
also depends on system Chromium libraries; a missing `libatk-1.0.so.0` blocked
the prior local smoke attempt. Passing browser tests do not establish
geological correctness.
