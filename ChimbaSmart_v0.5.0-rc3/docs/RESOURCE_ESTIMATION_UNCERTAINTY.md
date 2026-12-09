# Resource estimation uncertainty

## Implemented safety

- Raw and post-processing estimate fields are included for block estimates.
- Negative kriging estimates are not silently clipped.
- Negative estimate policy is validated: `preserve_raw`, `zero_clip` or
  `suppress`.
- Negative estimate approval and reason are required when negative values
  occur.
- The result reports affected block count, percentage, mean raw/post grade,
  metal-effect estimate and policy.
- Domain membership is `boundary_or_uncertain` until a closed wireframe
  model is supported.

## Required

- Production two-person approval.
- Before/after sensitivity for the exact affected block set.
- Density uncertainty, analytical uncertainty and geological interpretation
  uncertainty separation.
- Classification evidence not based solely on kriging variance or distance.
