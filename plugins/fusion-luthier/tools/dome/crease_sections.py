"""crease_sections.py: the cross-sections of S8's cutting tool, from a crease option's crisp cut (`crease.py`'s
`<name>_rawcut.json`, before the blend; the blend is Fusion's variable fillet on the crease edge afterwards).

Each section lies in the plane normal to the crease at a station (a fraction of its length, as Fusion's
`setByDistanceOnPath`): outboard, the scoop's floor (the dome minus the crisp cut) out past the edge; inboard, a line
rising above the dome at RISE, so the tool meets the dome exactly along the crease at a clear angle (a tangent meeting
is where Combine fails [B1-R4]); closed over the top at TOP. The last station stops where the cut still has depth:
the rest of the fade is the fillet's.
Usage: $PY crease_sections.py <name>  ->  <project>/design/dome/<name>_sections.json (Fusion frame, mm)
"""
import sys, os, json
import numpy as np, shapely
from shapely.geometry import Polygon
from scipy.interpolate import RegularGridInterpolator

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", ".."))
PROJ = os.path.join(ROOT, "projects", "offset-fly"); OUT = os.path.join(PROJ, "design", "dome")
STATIONS = [0.0, 0.12, 0.25, 0.38, 0.5, 0.62, 0.75]
RISE, INSIDE, PAST, TOP, STEP = 0.6, 25.0, 30.0, 70.0, 2.0
name = sys.argv[1]
r = json.load(open(os.path.join(OUT, f"{name}_rawcut.json")))
cut = RegularGridInterpolator((np.array(r["ys"]), np.array(r["xs"])), np.array(r["cut"]), bounds_error=False, fill_value=None)
g = json.load(open(os.path.join(PROJ, "fusion", "state", "versions", "M04", "offset-fly_M04_2026-12-14_top_grid.json")))
gy = -np.array(g["ys"]); o = np.argsort(gy)
dome = RegularGridInterpolator((gy[o], np.array(g["xs"])), np.array([[np.nan if v is None else v for v in row] for row in g["z"]], float)[o],
                               bounds_error=False, fill_value=None)
C = np.array(r["crease"]); T = np.array(r["tangent"]); N = np.array(r["normal"]); W_ = []
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "outline")); import hobby
_segs, _ = hobby.ring(hobby.load(os.path.join(PROJ, "design", "outline", "design.json")))
body = Polygon([hobby.point(s_, j / 100) for s_ in _segs for j in range(100)]).buffer(0)
out = []
for f in STATIONS:
    i = int(round(f * (len(C) - 1))); c, n = C[i], N[i]
    # how far out the scoop runs here: until the outward line leaves the dome grid's body, plus PAST
    d_out = np.arange(0, 200.0, STEP); pts = c + d_out[:, None] * n
    ins = shapely.contains_xy(body, pts[:, 0], pts[:, 1])
    last = d_out[np.argmin(ins)] if (ins[0] and not ins.all()) else (d_out[ins][-1] if ins.any() else 20.0)   # where it first leaves the body
    d = np.arange(0, last + PAST + 0.01, STEP); P = c + d[:, None] * n
    zfloor = dome(np.c_[P[:, 1], P[:, 0]]) - cut(np.c_[P[:, 1], P[:, 0]])
    zfloor = np.where(np.isnan(zfloor), np.nanmin(zfloor), zfloor)
    z0 = float(dome(np.array([[c[1], c[0]]]))[0])
    din = np.arange(-INSIDE, 0, STEP); Pin = c + din[:, None] * n; zin = z0 + RISE * (-din)
    floor = [[float(x), float(-y), float(z)] for (x, y), z in zip(np.vstack([Pin, P]), np.r_[zin, zfloor])]
    out.append(dict(fraction=f, crease_point=[float(c[0]), float(-c[1]), z0], depth=float(r["depth"][i]), floor=floor, top=TOP))
json.dump(dict(name=name, rise=RISE, stations=out), open(os.path.join(OUT, f"{name}_sections.json"), "w"), indent=0)
print({s["fraction"]: (round(s["depth"], 1), len(s["floor"])) for s in out})

# ---- parallel sections (default for S8): planes at fixed design y, so sections can't cross inside the crease's
# bend (sections square to the crease did: Fusion's loft "would intersect itself", 14 Dec). In each plane the scoop
# is on the bass side (-x) of the crease. The tool starts in air past the arm and ends where the cut has faded,
# lifted just above the dome, so neither end leaves a wall.
from shapely.geometry import LineString as _LS
crease_ext = np.vstack([C[0] - 40 * T[0], C])                     # the first stretch carried back past the arm
cl = _LS(crease_ext)
def raw_at(x, y): return cut(np.c_[np.atleast_1d(y), np.atleast_1d(x)])
par = []
for yv in np.arange(-215.0, 160.0, 12.0):
    xs_ = np.arange(-260.0, 60.0, 1.0)
    hit = shapely.get_coordinates(cl.intersection(_LS([(-300, yv), (100, yv)])))
    rc = raw_at(xs_, np.full_like(xs_, yv)); rc = np.nan_to_num(rc)
    if len(hit): xc = float(hit[:, 0].max())
    else:
        has = np.where(rc > 0.05)[0]
        if not len(has): break
        xc = float(xs_[has].max())
    inside_ = shapely.contains_xy(body, xs_, np.full_like(xs_, yv)) & (xs_ < xc)
    xo = float(xs_[inside_].min()) - PAST if inside_.any() else xc - 60      # near the arm the first sections sit in air on purpose
    xx = np.arange(xo, xc + 0.01, STEP)[::-1]
    zf = dome(np.c_[np.full_like(xx, yv), xx]) - np.nan_to_num(raw_at(xx, np.full_like(xx, yv)))
    zf = np.where(np.isnan(zf), np.nanmin(zf) if np.isfinite(zf).any() else 30.0, zf)
    z0 = float(dome(np.array([[yv, xc]]))[0])
    xin = np.arange(xc + INSIDE, xc, -STEP)
    pts_ = [[float(x), float(-yv), float(z0 + RISE * (x - xc))] for x in xin] + [[float(x), float(-yv), float(z)] for x, z in zip(xx, zf)]
    inb = shapely.contains_xy(body, xx, np.full_like(xx, yv))
    maxcut = float(np.nan_to_num(raw_at(xx, np.full_like(xx, yv)))[inb].max()) if inb.any() else 0.0   # inside the body only
    par.append(dict(y=float(yv), fusion_y=float(-yv), crease_x=xc, max_cut=round(maxcut, 2), floor=pts_, top=TOP))
    if maxcut < 0.05 and yv > -120: break                         # the cut has faded inside the body: this is the last
if par: par[-1]["floor"] = [[x, y, z + 0.3] for x, y, z in par[-1]["floor"]]   # lift the last just above
json.dump(dict(name=name, rise=RISE, mode="parallel", sections=par), open(os.path.join(OUT, f"{name}_parsections.json"), "w"), indent=0)
print("parallel:", [(round(p["y"]), p["max_cut"]) for p in par])

# ---- blended parallel sections (14 Dec, after Fusion's fillet failed at the crease edge's ends): near the arm the
# crisp floor as above; from BLEND_AT of the crease on, the option's finished (blended) top, held LIFT above the dome
# wherever the blend has run out, so the tool never lies along the top (where Combine fails).
BLEND_AT, LIFT = 0.55, 0.15
gb = json.load(open(os.path.join(OUT, f"{name}_grid.json")))
gby = -np.array(gb["ys"]); ob = np.argsort(gby)
blended = RegularGridInterpolator((gby[ob], np.array(gb["xs"])), np.array([[np.nan if v is None else v for v in row] for row in gb["z"]], float)[ob],
                                  bounds_error=False, fill_value=None)
y_blend = float(C[int(BLEND_AT * (len(C) - 1)), 1])
bl = []
for sct in par:
    if sct["y"] <= y_blend: bl.append(sct); continue
    pts2 = []
    for x, fy, z in sct["floor"]:
        y = -fy; d_ = float(dome(np.array([[y, x]]))[0]); b_ = float(blended(np.array([[y, x]]))[0])
        if np.isnan(b_): b_ = z
        pts2.append([x, fy, min(d_ + LIFT, b_) if x <= sct["crease_x"] + 0.5 else max(z, d_ + LIFT)])
    bl.append(dict(sct, floor=pts2, blended=True))
json.dump(dict(name=name, mode="parallel, blended below the crease's middle", sections=bl), open(os.path.join(OUT, f"{name}_blendsections.json"), "w"), indent=0)
print("blended from y", round(y_blend), ":", sum(1 for s_ in bl if s_.get("blended")), "of", len(bl), "sections")
