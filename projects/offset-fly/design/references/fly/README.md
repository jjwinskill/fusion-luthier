# Parker Fly reference (private, internal use only)

**Outline: use the gold photo trace (`fly_gold_outline.json` in this folder, made in `gold_trace/`), not the 3D model.** The photo is `fly-gold-front.webp`, here; this copy is the one to use. `gold_trace/fly_gold_outline.json` is the trace script's own output, identical on 13 Dec.
Drawn on the gold photo, the 3D model's outline misses by 10.9 mm on average and 24.8 mm at worst
(`gold_trace/old_3d_model_fit_on_photo.png`). The model is still useful for the heel and the carve.


Outside the repo (not copied here):
- `fly_scan_outline.json`: the Parker Fly body outline traced from the EGIL Fly Clone 3D model
  ("flyclone Fly 5.7.21.stl", a NextEngine scan), in the guitarshape frame (mm; x = 0 on the strings,
  y = 0 at the saddle line, neck toward -y). The saddle line is estimated from the fretboard end, ±5 mm.
  It's at `~/Documents/ci-sandbox/shape-tooling/references/outlines/fly_scan.json`.
- The 3D model itself and its top/back height maps stay in
  `~/Documents/ci-sandbox/shape-tooling/references/flyclone/` (`fly-body.stl`, `fly_heightmaps_2mm.npz`).
- `seeds/parker_fly.json` in the sandbox run (`archive/README.md`) is the guitarshape design fitted to this scan: outline within 0.66 mm on
  average (IoU 0.991), carve fitted to the height maps (top within about 0.9 mm, median).

Licence: CC BY-NC 4.0 (https://github.com/ElectricGuitarInnovationLab/flyclone). Reference only; not
for anything sold or published.
