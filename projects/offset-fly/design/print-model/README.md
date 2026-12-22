# The 80% print model (22 Dec 2026)

A reduced-size model of the whole guitar to 3D print and judge before the CNC (computer numerical control) model is finished [D-129]. It lives in the private 3D Builds page "Offset fly guitar". Fusion's own design (M09) is unchanged.

- `source/`: the page's part files (Partdown text). The body also needs the reshaped STEP file, which `ridge/` makes.
- `ridge/`: the script that takes the ridge out of the M09 body. It moves only the heights of the scoop's and the round-over's control points, and works only on the M09 export, because it names that file's faces by number:
  `M09_STEP=<repo>/projects/offset-fly/shop/outbox/2026-12-16/offset-fly_body.step python ridge.py out.step` (numpy, scipy; about 15 seconds; checked 22 Dec: gives the same file every time).
- Print files, print notes and full-size STEP files: `shop/outbox/2026-12-22_print-model/` (git-ignored).

**What differs from M09:** the pocket is 19.5 mm deep instead of 15.9; the ridge below the crease is gone (the surface moved at most 0.27 mm below the bridge pickup, up to about 0.8 mm near the armpit).

**Placeholders, not decisions:** nut 43 mm; neck depth 21.0 / 22.5 mm; radius 9.5"; heel 25 mm with the board; headstock 13.7 mm thick, 3 mm below the board line; ebony-coloured board; simple hardware stand-ins.
