"""propose.py: a proposed dome for the rough-in (D-108, brief D-109), built and checked before anything moves in Fusion.

It builds a target top from a few design numbers, fits the Form's handle grid to it the way the rough-in script
will (heights only; the handles keep their places), and writes the surface that grid gives (the preview) in
`fusion/checks/top_grid.py`'s format, so the contour sheet, the strength test (`--surface`) and the sections sheet
read it like a measured top.

Target (defaults; D-112 to D-114):
- flats: the bridge plate seat only, at SEAT (0.1 under `t_blank`, as S6); the pickups drop into their routes, so the
  top runs across them (D-112), with each cover's rim checked against the surface round its route;
- edges: EDGE below, the proposal, interpolated round the outline by arc length (`--edge` overrides);
- between them, heights along rays from the middle of the bridge plate (each point averages a fan of rays, +-12
  degrees), falling from the plate to the edge height where the ray leaves the body: h = SEAT - (SEAT - e) u^crown,
  u from 0 at the plate to 1 at the edge. Crown 2.0 is a parabola: the fall steepens at an even rate (D-114); below
  2 it bends hardest at the plate's edge and reads as a shoulder. Every line out from the bridge only falls (D-113).
  The fan thins a horn's cutaway side where the tip and outer edge are low: raise those to thicken it.
Handle grid: S6's 9 x 9 plus whole loops (columns at x = +-65, a row at y = 40): 10 x 9 faces. Surface model: a cubic
B-spline over the handles in uniform parameter, end handles interpolated, which is how Fusion's T-spline plane
behaves: the rough-in measured within 0.004 mm of this preview (M04).
Fit: bounded least squares, the plate weighted x150, a light smoothness term (heavier over air), no handle above SEAT.
Checks printed: plate flatness, cover rims, climb after a dip (D-113), even fall (D-114), knob tilt, the side jack, the
share of the top near the peak, and the edge heights.

Run in the venv with numpy, scipy and shapely:
  ~/Documents/ci-sandbox/shape-tooling/.venv/bin/python propose.py <name> [options]
Writes <project>/design/dome/<name>.json (the proposal, handles and checks) and <name>_grid.json (the preview grid).
"""
import sys, os, json, math, argparse
import numpy as np, shapely
from shapely.geometry import Polygon, box
from shapely.ops import unary_union
from scipy.spatial import cKDTree
from scipy.optimize import lsq_linear

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(HERE, "..", "outline"))
import hobby

ap = argparse.ArgumentParser()
ap.add_argument("name"); ap.add_argument("--project", default="offset-fly")
# Defaults are what Josh approved (option G, M04): rays from the bridge (D-113), crown 2.0 (D-114), loops at x +-65 and
# a row at y 40, the plate held hard, no cover-rim floors. The opt-outs rebuild the 14 Dec options he turned down.
ap.add_argument("--crown", type=float, default=2.0); ap.add_argument("--plate-w", type=float, default=150.0)
ap.add_argument("--loop-x", default="65"); ap.add_argument("--loop-y", default="40"); ap.add_argument("--no-loops", action="store_true")
ap.add_argument("--nearest", action="store_true", help="heights from the nearest edge, not along rays (options A-C)")
ap.add_argument("--floors", action="store_true", help="pin the cover-rim bands as hard floors (C, E)")
ap.add_argument("--flats", default="bridge", choices=["bridge", "all"], help="all: the pickups held flat too (A, B; wrong, D-112)")
ap.add_argument("--edge", default="", help="name=h,...: override proposal edge heights")
ap.add_argument("--blur", type=float, default=0.0); ap.add_argument("--dump-target", action="store_true"); ap.add_argument("--level-ridge", action="store_true")
for f_ in ("--loops", "--radial", "--no-floors"): ap.add_argument(f_, action="store_true", help="accepted for older commands; now the default")
A = ap.parse_args()
A.loops, A.radial, A.no_floors = not A.no_loops, not A.nearest, not A.floors
PROJ = os.path.join(ROOT, "projects", A.project)
OUT = os.path.join(PROJ, "design", "dome"); os.makedirs(OUT, exist_ok=True)

T_BLANK = 44.0
SEAT = T_BLANK - 0.1
# The proposal: edge heights above the back, before the round-over, at the outline's named points (Claude's, from
# Josh's brief D-109: Fly-like but gentler, much more off the bass side than the treble, the bass horn tilting down
# to its outer side and tip with its cutaway side kept fuller (D-110, D-115), the armpit left full for the scoop:
# 33, raised from 31 after the 14 Dec review of option C found a 9 mm valley at the bass waist).
EDGE = {"mouth_bass": 40.0, "horn_bass_inner": 42.0, "detail_1": 42.0, "horn_bass_tip": 35.0, "pt_1": 34.0,
        "shoulder_bass": 31.0, "waist_bass": 33.0, "bout_bass": 25.0, "tail": 38.5, "bout_treble": 37.0,
        "waist_treble": 37.0, "pt_3": 36.5, "pt_2": 35.0, "shoulder_treble": 31.0, "horn_treble_tip": 28.0,
        "cutaway_treble": 38.0, "mouth_treble": 40.0, "floor_apex": 40.0}
LOOP_X, LOOP_Y = 65.0, 40.0
for kv in filter(None, A.edge.split(",")):      # --edge name=h,...: override proposal edge heights
    k_, v_ = kv.split("="); EDGE[k_.strip()] = float(v_)

# ---- outline and edge heights (design frame: x bass -, y neck -) ----------------------------------------------
d = hobby.load(os.path.join(PROJ, "design", "outline", "design.json"))
segs, names = hobby.ring(d)
OL, start = [], {}
for i, s in enumerate(segs):
    start[names[i]] = len(OL)
    OL += [hobby.point(s, j / 120) for j in range(120)]
OL = np.array(OL)
body = Polygon(OL).buffer(0)
arc = np.r_[0, np.cumsum(np.hypot(*np.diff(np.vstack([OL, OL[:1]]), axis=0).T))]
L = arc[-1]; arc = arc[:-1]
idx = sorted((arc[start[n]], h) for n, h in EDGE.items() if n in start)
sx = [s - L for s, _ in idx[-1:]] + [s for s, _ in idx] + [s + L for s, _ in idx[:1]]
sh = [h for _, h in idx[-1:]] + [h for _, h in idx] + [h for _, h in idx[:1]]
EH = np.interp(arc, sx, sh)
tree = cKDTree(OL)

# ---- flats ------------------------------------------------------------------------------------------------------
M = 1.5                                              # margin round each seat
PLATE = box(-41.2 - M, -22.85 - M, 47.6 + M, 17.15 + M)        # VS-100N / 510 union, as the contour sheet draws it
PU_B = box(-43.6 - M, -62.2 - M, 43.6 + M, -25.8 + M)
PU_N = box(-43.6 - M, -158.2 - M, 43.6 + M, -121.8 + M)
STRIP = box(-43.6, -158.2, 43.6, -22.85)
POCKET_END = box(-30.0, -182.0, 30.0, -158.2)
# D-112: only the bridge plate is a seat; soapbar P-90s drop into their routes. --flats all is the 14 Dec mistake
# (pickups, the strip between them and the pocket end held flat), kept to redraw A and B.
FLATS = PLATE if A.flats == "bridge" else unary_union([PLATE, PU_B, PU_N, STRIP, POCKET_END])
# Each pickup cover's rim must stay pu_rim_below_top (2 mm) under the surface round its route (C2-P4). Rim heights
# above the back with today's stack (pocket 15.9, OPEN-01), from C2's table: bridge 42.9 - 3.6, neck 42.5 - 6.3.
RIM = {"bridge pickup": 42.9 - 3.6, "neck pickup": 42.5 - 6.3}
RIM_MIN = 2.0
ROUTES = {"bridge pickup": box(-43.6, -62.2, 43.6, -25.8), "neck pickup": box(-43.6, -158.2, 43.6, -121.8)}
SEATS = {"bridge plate": box(-41.2, -22.85, 47.6, 17.15), "bridge pickup": box(-43.6, -62.2, 43.6, -25.8),
         "neck pickup": box(-43.6, -158.2, 43.6, -121.8), "pocket end": box(-28.0, -182.0, 28.0, -170.0)}

# The ridge along the strings: the bridge plate level at SEAT (D-089); from its neck edge the seats and the strip
# fall gently toward the neck, each pickup seat a flat but tilted plane (about 0.5 degrees), roughly with the strings,
# which already slope toward the neck by the 1 degree neck pitch (D-032). --level-ridge keeps it all at SEAT.
RIDGE_Y = [-182.0, -158.2, -121.8, -62.2, -25.8, -22.85, 200.0]
RIDGE_H = [42.0, 42.4, 42.8, 43.45, 43.85, SEAT, SEAT]
def ridge(y): return np.full_like(y, SEAT) if A.level_ridge else np.interp(y, RIDGE_Y, RIDGE_H)

# --radial (14 Dec, after Josh: "the dome dips down to the sides but then goes back up on the upper edge of the bass
# horn"): heights are set along rays from the middle of the bridge plate, so every line running outward from the
# bridge only falls, to the edge height where it leaves the body. Each point averages a small fan of rays (+-12
# degrees) so a concave stretch of outline (a cutaway, the armpit) doesn't leave a fold behind it.
O = np.array([3.2, -2.85])                                    # middle of the bridge plate seat
ANG = np.radians(np.arange(0, 360, 0.25))
def _rays():
    cross, rplate = [], []
    for a in ANG:
        d = np.array([np.cos(a), np.sin(a)])
        ray = shapely.LineString([O, O + 900 * d])
        hit = shapely.get_coordinates(ray.intersection(body.exterior))
        dist = np.sort(np.hypot(*(hit - O).T)) if len(hit) else np.array([900.0])
        pts_ = O + dist[:, None] * d
        _, nn = tree.query(pts_)
        cross.append((dist, EH[nn]))
        hp = shapely.get_coordinates(ray.intersection(FLATS.exterior if hasattr(FLATS, "exterior") else FLATS.boundary))
        rplate.append(float(np.hypot(*(hp - O).T).min()) if len(hp) else 0.0)
    return cross, np.array(rplate)
if A.radial: CROSS, RPLATE = _rays()
FAN = np.radians(np.linspace(-12, 12, 9)); FAN_W = np.exp(-0.5 * (np.degrees(FAN) / 7.0) ** 2); FAN_W /= FAN_W.sum()

def radial(P):
    v = P - O; r = np.hypot(*v.T); th = np.arctan2(v[:, 1], v[:, 0])
    h = np.zeros(len(P)); n = len(ANG)
    for dlt, w in zip(FAN, FAN_W):
        k = (np.round(((th + dlt) % (2 * np.pi)) / np.radians(0.25)).astype(int)) % n
        for idx in np.unique(k):
            m = k == idx; dist, eh = CROSS[idx]; rp = RPLATE[idx]
            j = np.searchsorted(dist, r[m] + 1e-6); j = np.minimum(j, len(dist) - 1)
            R = dist[j]; e = eh[j]
            u = np.clip((r[m] - rp) / np.maximum(R - rp, 1e-6), 0, 1)
            h[m] += w * (SEAT - (SEAT - e) * u ** A.crown)
    return h

def target(X, Y):
    P = np.c_[X.ravel(), Y.ravel()]
    _, near = tree.query(P); e = EH[near]
    inside = shapely.contains_xy(body, P[:, 0], P[:, 1])
    flat = shapely.contains_xy(FLATS, P[:, 0], P[:, 1])
    pts = shapely.points(P)
    de = shapely.distance(body.exterior, pts); df = shapely.distance(FLATS, pts)
    t = np.clip(de / np.maximum(de + df, 1e-9), 0, 1)
    # the flat's height where this point meets it: the ridge height at the nearest point of the flats
    nearest = shapely.shortest_line(FLATS, pts); fy = shapely.get_coordinates(nearest)[0::2, 1]
    hf = ridge(np.where(flat, P[:, 1], fy))
    h = e + (hf - e) * (1 - (1 - t) ** A.crown)
    if A.radial: h = radial(P)
    h = np.where(flat, hf, np.where(inside, h, e))
    if A.flats == "bridge" and not A.no_floors:   # keep each cover rim hidden: the surface round each route at least rim + 2
        for nm, r in ROUTES.items():
            band = shapely.contains_xy(r.buffer(4.0), P[:, 0], P[:, 1])
            h = np.where(band, np.maximum(h, RIM[nm] + RIM_MIN + 0.3), h)
    return h.reshape(X.shape), inside.reshape(X.shape), flat.reshape(X.shape)

# ---- handle grid and surface model ------------------------------------------------------------------------------
s06 = json.load(open(os.path.join(PROJ, "fusion", "state", "s06.json")))
cols = sorted(float(v) for v in (s06["cols_mm"] if isinstance(s06["cols_mm"], list) else json.loads(s06["cols_mm"])))
rows = sorted(-float(v) for v in (s06["rows_mm"] if isinstance(s06["rows_mm"], list) else json.loads(s06["rows_mm"])))
if A.loops:
    lx = [float(v) for v in A.loop_x.split(",")]
    cols = sorted(cols + [-v for v in lx] + lx); rows = sorted(rows + [float(v) for v in A.loop_y.split(",")])
CX, RY = np.array(cols), np.array(rows)

def basis(u, n):
    """Uniform cubic B-spline weights on handles 0..n at parameter u in [0, n], end handles interpolated
    (phantom handles P[-1] = 2 P[0] - P[1], P[n+1] = 2 P[n] - P[n-1])."""
    u = np.atleast_1d(u).astype(float); i = np.clip(np.floor(u).astype(int), 0, n - 1); t = u - i
    w = np.stack([(1 - t) ** 3, 3 * t ** 3 - 6 * t ** 2 + 4, -3 * t ** 3 + 3 * t ** 2 + 3 * t + 1, t ** 3], 1) / 6
    B = np.zeros((len(u), n + 3))                    # columns: phantom -1, 0..n, phantom n+1
    for k in range(4): B[np.arange(len(u)), i + k] += w[:, k]
    Bn = B[:, 1:n + 2].copy()
    Bn[:, 0] += 2 * B[:, 0]; Bn[:, 1] -= B[:, 0]
    Bn[:, n] += 2 * B[:, n + 2]; Bn[:, n - 1] -= B[:, n + 2]
    return Bn

def param(pos, C):
    n = len(C) - 1; us = np.linspace(0, n, 4001); xs = basis(us, n) @ C
    return np.interp(pos, xs, us)

def design_matrix(X, Y):
    bx = basis(param(X, CX), len(CX) - 1); by = basis(param(Y, RY), len(RY) - 1)
    return (by[:, :, None] * bx[:, None, :]).reshape(len(X), -1)     # handle (row j, col i) -> j * ncols + i

# ---- fit --------------------------------------------------------------------------------------------------------
G = 5.0
gx = np.arange(CX[0], CX[-1] + 0.1, G); gy = np.arange(RY[0], RY[-1] + 0.1, G)
GX, GY = np.meshgrid(gx, gy)
T, IN, FL = target(GX, GY)
if A.blur > 0:                               # soften the target (14 Dec, Josh: "I just want it to look more gradual"):
    from scipy.ndimage import gaussian_filter  # a gaussian blur, then the plate put back flat
    T = gaussian_filter(T, A.blur / G, mode="nearest"); T = np.where(FL, SEAT, np.minimum(T, SEAT))
_, near = tree.query(np.c_[GX.ravel(), GY.ravel()])
dist_out = shapely.distance(body, shapely.points(np.c_[GX.ravel(), GY.ravel()])).reshape(GX.shape)
W = np.where(FL, A.plate_w, np.where(IN, 1.0, np.where(dist_out < 8, 0.1, 0.01)))
if A.flats == "bridge" and not A.no_floors:   # the cover-rim bands round the pickup routes count like seats
    for r in ROUTES.values():
        W = np.where(shapely.contains_xy(r.buffer(4.0), GX, GY) & ~shapely.contains_xy(r.buffer(-4.0), GX, GY), 10.0, W)
Amat = design_matrix(GX.ravel(), GY.ravel())
nr, nc = len(RY), len(CX)
reg = []                                             # smoothness: each inner handle near the mean of its neighbours
for j in range(1, nr - 1):
    for i in range(1, nc - 1):
        r = np.zeros(nr * nc); r[j * nc + i] = 1
        for jj, ii in ((j - 1, i), (j + 1, i), (j, i - 1), (j, i + 1)): r[jj * nc + ii] -= 0.25
        over_air = not shapely.contains_xy(body.buffer(-5.0), CX[i], RY[j])
        reg.append(r * (3.0 if over_air else 1.0))
LAM = 0.6
Afull = np.vstack([Amat * np.sqrt(W.ravel())[:, None], LAM * np.array(reg)])
bfull = np.r_[T.ravel() * np.sqrt(W.ravel()), np.zeros(len(reg))]
sol = lsq_linear(Afull, bfull, bounds=(15.0, SEAT), lsmr_tol="auto", max_iter=5000)
Z = sol.x.reshape(nr, nc)

def surface(X, Y): return (design_matrix(np.ravel(X), np.ravel(Y)) @ Z.ravel()).reshape(np.shape(X))

# ---- preview grid (top_grid.json's format, Fusion frame: X = x, Y = -y) ----------------------------------------
x0, y0, x1, y1 = body.bounds
px = np.arange(math.floor((x0 - 5) / G) * G, x1 + 5 + 0.1, G)
py = np.arange(math.floor((y0 - 5) / G) * G, y1 + 5 + 0.1, G)
PX, PY = np.meshgrid(px, py)
S = surface(PX, PY)
inside = shapely.contains_xy(body, PX, PY)
ys_f = -py[::-1]; S_f = S[::-1]; in_f = inside[::-1]                  # Fusion Y ascending
ring = [[round(float(x), 2), round(float(-y), 2)] for x, y in OL[::6]]
edge = []
for k in range(0, len(OL), 12):                                       # 2 mm inside the edge, like top_grid.py
    p = OL[k]; q = OL[(k + 1) % len(OL)]; tvec = (q - p) / np.linalg.norm(q - p); nvec = np.array([-tvec[1], tvec[0]])
    cand = p + 2.0 * nvec
    if not shapely.contains_xy(body, cand[0], cand[1]): cand = p - 2.0 * nvec
    edge.append([round(float(arc[k]), 1), round(float(cand[0]), 2), round(float(-cand[1]), 2), round(float(surface(cand[0], cand[1])), 3)])
grid = dict(target=f"proposal {A.name}" + (" (with loops)" if A.loops else ""), version="proposal", modified=None,
            grid_mm=G, xs=[float(v) for v in px], ys=[float(v) for v in ys_f],
            z=[[round(float(v), 3) for v in row] for row in S_f],
            inside=["".join("1" if v else "0" for v in row) for row in in_f], edge_in_mm=2.0, edge=edge,
            cage=[[float(CX[i]), float(-RY[j]), round(float(Z[j, i]), 2)] for j in range(nr) for i in range(nc)], ring=ring,
            compare=dict(label="the proposed edge height (before the round-over)", values={n: EDGE[n] for n in EDGE}))

# ---- checks -------------------------------------------------------------------------------------------------------
def stats(fn, poly, step=2.0):
    """Height range, and how flat: the spread about the best-fit plane, with that plane's tilt along and across."""
    bx0, by0, bx1, by1 = poly.bounds
    X, Y = np.meshgrid(np.arange(bx0, bx1 + 0.01, step), np.arange(by0, by1 + 0.01, step))
    m = shapely.contains_xy(poly.buffer(0.01), X, Y); x, y = X[m], Y[m]; z = fn(x, y)
    Am = np.c_[x, y, np.ones_like(x)]; c, *_ = np.linalg.lstsq(Am, z, rcond=None); r = z - Am @ c
    return dict(min=round(float(z.min()), 2), max=round(float(z.max()), 2), range=round(float(z.max() - z.min()), 2),
                off_plane=round(float(r.max() - r.min()), 2), tilt_across_deg=round(math.degrees(math.atan(c[0])), 2),
                tilt_along_deg=round(math.degrees(math.atan(c[1])), 2))

def rim_check(nm, r):
    """Lowest surface point round a pickup route against its cover rim (needs RIM_MIN of wood above the rim)."""
    pts = [r.exterior.interpolate(f, normalized=True) for f in np.linspace(0, 1, 240, endpoint=False)]
    low = float(surface(np.array([q.x for q in pts]), np.array([q.y for q in pts])).min())
    return dict(rim=round(RIM[nm], 1), lowest_round_route=round(low, 2), margin=round(low - RIM[nm], 2), ok=low - RIM[nm] >= RIM_MIN)

def climb_check():
    """The top only falls going outward from the bridge (D-113): on rays from the middle of the bridge plate every
    2.5 degrees, sampled each 1 mm until the ray leaves the body, the biggest climb after a dip."""
    O_ = np.array([3.2, -2.85]); worst = (0.0, None)
    for a in np.arange(0, 360, 2.5):
        d_ = np.array([np.cos(np.radians(a)), np.sin(np.radians(a))]); rr = np.arange(1, 420.0)
        P_ = O_ + rr[:, None] * d_; m = shapely.contains_xy(body, P_[:, 0], P_[:, 1])
        if not m.any(): continue
        stop = np.argmin(m) if not m.all() else len(m)
        z_ = surface(P_[:stop, 0], P_[:stop, 1])
        rise = float(np.max(z_ - np.minimum.accumulate(z_))) if len(z_) else 0.0
        if rise > worst[0]: worst = (rise, float(a))
    return dict(worst_mm=round(worst[0], 2), at_deg=worst[1], ok=worst[0] <= 0.3)

def even_check():
    """The fall steepens evenly (D-114): on rays from the bridge every 5 degrees, the fall rate (mm per 10 mm) every
    5 mm; the sharpest jump in it over one step (a shoulder), and the worst easing back after steepening. Ignores the
    last 10 mm before the edge. G, which Josh approved: 0.40 and 0.43."""
    O_ = np.array([3.2, -2.85]); jump, back = (0.0, None), (0.0, None)
    for a in np.arange(0, 360, 5.0):
        d_ = np.array([np.cos(np.radians(a)), np.sin(np.radians(a))]); rr = np.arange(0, 400.0, 5.0)
        P_ = O_ + rr[:, None] * d_; m = shapely.contains_xy(body, P_[:, 0], P_[:, 1])
        stop = np.argmin(m) if not m.all() else len(m)
        z_ = surface(P_[:stop, 0], P_[:stop, 1])[:-2]
        if len(z_) < 4: continue
        sl = (z_[:-1] - z_[1:]) * 2
        j_ = float(np.max(np.diff(sl))); b_ = float(np.max(np.maximum.accumulate(sl) - sl))
        if j_ > jump[0]: jump = (j_, float(a))
        if b_ > back[0]: back = (b_, float(a))
    return dict(sharpest_jump=round(jump[0], 2), at_deg=jump[1], worst_ease_back=round(back[0], 2), ease_at_deg=back[1])

def tilt(fn, x, y, r=12.5):
    a = np.linspace(0, 2 * np.pi, 72, endpoint=False); z = fn(x + r * np.cos(a), y + r * np.sin(a))
    return round(float(z.max() - z.min()), 2)

fine = np.meshgrid(np.arange(x0, x1, 2.0), np.arange(y0, y1, 2.0))
fin = shapely.contains_xy(body, *fine); zf = surface(fine[0][fin], fine[1][fin])
crest = float(zf.max()); ic = int(np.argmax(zf))
named_in = {}
for n in ("mouth_bass", "horn_bass_inner", "detail_1", "horn_bass_tip", "shoulder_bass", "waist_bass", "bout_bass", "tail",
          "bout_treble", "waist_treble", "shoulder_treble", "horn_treble_tip", "cutaway_treble", "mouth_treble"):
    k = start[n]; p = OL[k]; c = np.array(body.centroid.coords[0]); v = (c - p) / np.linalg.norm(c - p)
    named_in[n] = dict(edge_h=EDGE[n], surface_2mm_in=round(float(surface(*(p + 2 * v))), 2))
checks = dict(
    crest=dict(z=round(crest, 2), x=round(float(fine[0][fin][ic]), 1), y=round(float(fine[1][fin][ic]), 1), limit=SEAT),
    within_1mm_of_crest_pct=round(100 * float((zf > crest - 1).mean()), 1),
    within_2mm_of_crest_pct=round(100 * float((zf > crest - 2).mean()), 1),
    lowest_inside=round(float(zf.min()), 2),
    seats={k: stats(surface, p) for k, p in SEATS.items()},
    cover_rims={nm: rim_check(nm, r) for nm, r in ROUTES.items()},
    climb_after_dip=climb_check(),
    even_fall=even_check(),
    knob_tilt_25mm={k: tilt(surface, x, y) for k, (x, y) in {"volume": (80.0, 15.0), "tone": (80.0, 62.0), "toggle": (114.6, 38.5)}.items()},
    side_jack_2mm_in=round(float(surface(134.4 - 2 * 0.7071, 83.8 - 2 * 0.7071)), 2),
    edges=named_in, fit_rms_inside=round(float(np.sqrt(np.mean((S[inside] - target(PX, PY)[0][inside]) ** 2))), 2),
    handles=dict(cols=[float(v) for v in CX], rows=[float(v) for v in RY], faces=[len(CX) - 1, len(RY) - 1]))
rec = dict(name=A.name, edge_overrides=A.edge, radial=A.radial, blur=A.blur, no_floors=A.no_floors, flats=A.flats, loops=A.loops, loop_x=A.loop_x, loop_y=A.loop_y, crown=A.crown, level_ridge=A.level_ridge, ridge=dict(y=RIDGE_Y, h=RIDGE_H), seat=SEAT, edge=EDGE, handle_z=[[round(float(v), 2) for v in r] for r in Z],
           checks=checks, note="Proposal for the rough-in (D-108). Design frame (x bass -, y neck -) except the grid file, which is in Fusion's frame.")
json.dump(rec, open(os.path.join(OUT, f"{A.name}.json"), "w"), indent=1)
json.dump(grid, open(os.path.join(OUT, f"{A.name}_grid.json"), "w"))
if A.dump_target:                            # the target itself, same format, to tell the target's shape from the fit's
    from scipy.interpolate import RegularGridInterpolator as _RGI
    Tt = _RGI((gy, gx), T, bounds_error=False, fill_value=None)(np.c_[PY.ravel(), PX.ravel()]).reshape(PX.shape)[::-1]
    json.dump(dict(grid, target=f"target {A.name}", z=[[round(float(v), 3) for v in row] for row in Tt]), open(os.path.join(OUT, f"{A.name}_target_grid.json"), "w"))
print(json.dumps(checks, indent=1)[:2500])
