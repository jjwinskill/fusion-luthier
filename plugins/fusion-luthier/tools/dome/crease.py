"""crease.py: crease-and-scoop options on the carved top (stage S8, P6; D-040, D-109), built and checked before anything
is cut in Fusion. Like `propose.py`, it writes the result in `top_grid.py`'s format, so the 3D viewer, the sheets and
the strength test read it like a measured top.

The crease follows `LAYOUT_crease` (line, arc, line: the bass arm's underside carried into the body, then down the
waist, D-040), read from `fusion/state/layout_now.json`. Outboard of it (toward the bass edge) the top is cut away by
a scoop; inboard the dome carries on:
  cut(d) = D(s) * g(d / W(s)),  g(u) = 1 - (1 - u)^2
d is the distance outboard from the crease, W(s) the scoop's width there (crease to the outline, along the normal),
D(s) the cut's depth at the edge: DEPTH near the arm, fading smoothly to 0 by the crease's end from FADE_FROM of its
length on (the crease "gradually integrates with the rest of the carve as it goes down", D-109). g starts with a slope,
so the crease is crisp; a fillet softens it, small near the horn and larger toward the fade (`fade_r_*`), modelled as
a short binomial smoothing of the cut across the crease. g curves up toward the edge, so the scoop is a hollow, with a
radius far above any finishing ball (checked).
D-123 (`--step-w`): near the arm the depth is taken in a short steep face beside the crease, 1 - (1 - d/w)^2 over
w mm, so the body beyond sits lower and needn't fan out to the edge; it hands back to the graded scoop along the
crease (`--step-until`). Options S10 and S15, 15 Dec.
Checks: the wood at the bass edge 5 mm in (inside the round-over) against `floor_armpit_min` (20 mm); the climb check
(D-113) and the hollow's tightest radius against 6.35 / 12.7 / 19.05 mm balls.

Run in the venv with numpy, scipy and shapely:
  $PY crease.py <name> --depth 8 [--fade-from 0.5] [--r-start 2 --r-mid 6 --r-end 14] [--base <grid json>]
Writes <project>/design/dome/<name>.json (settings, checks) and <name>_grid.json (2 mm grid, Fusion frame).
"""
import sys, os, json, math, argparse
import numpy as np, shapely
from shapely.geometry import Polygon, LineString
from scipy.spatial import cKDTree

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(HERE, "..", "outline"))
import hobby

ap = argparse.ArgumentParser()
ap.add_argument("name"); ap.add_argument("--depth", type=float, default=8.0)
ap.add_argument("--fade-from", type=float, default=0.5, help="fraction of the crease's length where the fade begins")
ap.add_argument("--r-start", type=float, default=2.0); ap.add_argument("--r-mid", type=float, default=6.0); ap.add_argument("--r-end", type=float, default=14.0)
ap.add_argument("--runout", type=float, default=12.0, help="how far past the edge the hollow runs out near the arm (mm)")
ap.add_argument("--widen-from", type=float, default=0.65, help="fraction of the crease after which the blend widens toward r_end (the lower join)")
ap.add_argument("--bout-drop", type=float, default=0.0, help="ease the lower bout's edge down this much (mm), fading out toward the tail, so the scoop can go deeper with the edge still falling")
ap.add_argument("--end-run", type=float, default=50.0, help="how far the hollow runs on past the crease's end (mm)")
ap.add_argument("--edge-follow", action="store_true", help="cap the cut so the bass edge only falls toward the lower bout (no dip and rise)")
ap.add_argument("--min-width", type=float, default=45.0, help="the scoop never narrower than this: near the arm it runs out past the edge")
ap.add_argument("--step-w", type=float, default=0.0, help="D-123: near the arm, take the cut in a short steep face this wide (mm) beside the crease, so the body beyond sits lower (the horn's side), instead of grading it across the scoop; 0 = off")
ap.add_argument("--step-until", default="0.27,0.6", help="fractions of the crease: the face holds fully to the first, and hands back to the graded scoop by the second")
ap.add_argument("--base", default=None, help="the top to cut (default: the M04 measurement of the dome sheet, which runs past the edge; the carved body's own grid has no values past the edge and leaves a jagged rim)")
ap.add_argument("--project", default="offset-fly")
A = ap.parse_args()
PROJ = os.path.join(ROOT, "projects", A.project)
OUT = os.path.join(PROJ, "design", "dome")
G = 2.0

# ---- the body, the base top ------------------------------------------------------------------------------------
d_ = hobby.load(os.path.join(PROJ, "design", "outline", "design.json"))
segs, _ = hobby.ring(d_)
OL = np.array([hobby.point(s, j / 200) for s in segs for j in range(200)])
body = Polygon(OL).buffer(0)
BASE = A.base or os.path.join(PROJ, "fusion", "state", "versions", "M04", "offset-fly_M04_2026-12-14_top_grid.json")
g0 = json.load(open(BASE))
bx = np.array(g0["xs"]); by = -np.array(g0["ys"]); Z0 = np.array([[np.nan if v is None else v for v in r] for r in g0["z"]], float)
o = np.argsort(by); by = by[o]; Z0 = Z0[o]
if np.isnan(Z0).any():
    good = ~np.isnan(Z0); GX_, GY_ = np.meshgrid(bx, by)
    _, n = cKDTree(np.c_[GX_[good], GY_[good]]).query(np.c_[GX_[~good], GY_[~good]]); Z0[~good] = Z0[good][n]
st0 = bx[1] - bx[0]
def base(x, y):
    i = np.clip(((x - bx[0]) / st0).astype(int), 0, len(bx) - 2); j = np.clip(((y - by[0]) / st0).astype(int), 0, len(by) - 2)
    u = (x - bx[i]) / st0; v = (y - by[j]) / st0
    return Z0[j, i] * (1 - u) * (1 - v) + Z0[j, i + 1] * u * (1 - v) + Z0[j + 1, i] * (1 - u) * v + Z0[j + 1, i + 1] * u * v

# ---- the crease path, design frame, 1 mm steps, from the arm into the body ------------------------------------
L_ = json.load(open(os.path.join(PROJ, "fusion", "state", "layout_now.json")))
parts = [[(x, -y) for x, y in c["pts"]] for c in L_["LAYOUT_crease"]["curves"] if not c["construction"] and c["type"] != "SketchFixedSpline"]
start = min((p for pp in parts for p in (pp[0], pp[-1])), key=lambda p: p[1])          # the arm end is furthest toward the neck
chain, cur = [], start
while parts:
    k = min(range(len(parts)), key=lambda i: min(math.dist(parts[i][0], cur), math.dist(parts[i][-1], cur)))
    pp = parts.pop(k)
    if math.dist(pp[-1], cur) < math.dist(pp[0], cur): pp = pp[::-1]
    chain += pp if not chain else pp[1:]; cur = pp[-1]
path = LineString(chain)
Ltot = path.length
S = np.arange(0, Ltot + 0.01, 1.0)
C = np.array([path.interpolate(s).coords[0] for s in S])
T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]
N = np.c_[-T[:, 1], T[:, 0]]                                                          # left normal
mid = len(C) // 2                                                                     # outboard = toward the bass edge (-x)
if N[mid, 0] > 0: N = -N
# the scoop's width: from the crease to the outline along the outboard normal
W = np.empty(len(C))
for i, (c, n) in enumerate(zip(C, N)):
    hit = shapely.get_coordinates(LineString([c, c + 300 * n]).intersection(body.exterior))
    W[i] = np.hypot(*(hit - c).T).min() if len(hit) else 60.0
W = np.clip(W, A.min_width, 120.0)                                                  # near the arm the scoop runs out past the edge
def smooth(t): t = np.clip(t, 0, 1); return t * t * (3 - 2 * t)
Dd = A.depth * (1 - smooth((S / Ltot - A.fade_from) / (1 - A.fade_from)))
# fillet size along the crease: small at the arm, mid through the turn, large into the fade
Rf = np.interp(S / Ltot, [0, 0.35, 0.6, 1.0], [A.r_start, A.r_mid, A.r_mid + (A.r_end - A.r_mid) * 0.3, A.r_end])
tree = cKDTree(C)

# The cut is graded smoothly across the whole hollow, not by distance from the crease: inside the crease's bend two
# stretches of crease are equally near, and a distance field folds there (a hidden ridge, and a swept tool would fold
# too). phi runs 0 at the crease to 1 at the edge, D carries the crease's depth into the hollow; both are soap films
# (harmonic) on a 2 mm grid. Near the arm the hollow runs out past the edge, so it never pinches to nothing there.
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
from scipy.ndimage import gaussian_filter
from scipy.interpolate import RegularGridInterpolator
x0, y0, x1, y1 = body.bounds
px = np.arange(math.floor((x0 - 5) / G) * G, x1 + 5 + 0.1, G); py = np.arange(math.floor((y0 - 5) / G) * G, y1 + 5 + 0.1, G)
PX, PY = np.meshgrid(px, py); P = np.c_[PX.ravel(), PY.ravel()]
_, K = tree.query(P); V_ = P - C[K]
Dsg = np.einsum("ij,ij->i", V_, N[K]); ALG = np.einsum("ij,ij->i", V_, T[K])
IN = shapely.contains_xy(body, P[:, 0], P[:, 1])
BEYOND = (K == len(C) - 1) & (ALG > 0.5)
# with the step option, nothing is cut past the crease's arm end: there the crease's straight carry-on runs just inside
# the horn's curved underside edge, and the sliver between them was cut (D-117's "choppy bites"; on S10 up to 2.4 mm at
# the edge, seen in the viewer 15 Dec). The Fusion tool never cut it (crease_sections.py). S15's files predate this.
BEFORE = (K == 0) & (ALG < -0.5) & (A.step_w > 0)
runout = (~IN) & (Dsg > 0) & (shapely.distance(LineString(C[:41]), shapely.points(P)) < A.runout)
END_RUN = A.end_run                                                                  # the hollow runs on past the crease's end, fading
BEYOND_FAR = BEYOND & (np.hypot(*(P - C[-1]).T) > END_RUN)
OMEGA = (IN | runout) & (Dsg > 0) & ~BEYOND_FAR & ~BEFORE
shape = PX.shape; om = OMEGA.reshape(shape)
def soap(fixed_val, fixed_mask):
    ny, nx = shape; ids = -np.ones(shape, int); ids[om] = np.arange(om.sum())
    rows, cols, vals = [], [], []; rhs = np.zeros(om.sum())
    for iy, ix in zip(*np.nonzero(om)):
        r = ids[iy, ix]; dg = 0
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            jy, jx = iy + dy, ix + dx
            if not (0 <= jy < ny and 0 <= jx < nx): continue
            if om[jy, jx]: rows.append(r); cols.append(ids[jy, jx]); vals.append(-1.0); dg += 1
            elif fixed_mask[jy, jx]: rhs[r] += fixed_val[jy, jx]; dg += 1
        rows.append(r); cols.append(r); vals.append(float(max(dg, 1)))
    M = coo_matrix((vals, (rows, cols)), shape=(om.sum(),) * 2).tocsr()
    out = np.zeros(shape); out[om] = spsolve(M, rhs); return out
inboard = (Dsg <= 0).reshape(shape); outside = (~IN & ~runout).reshape(shape)
PHI = soap(np.where(inboard, 0.0, 1.0), inboard | outside)
if A.edge_follow:
    # along the bass edge from the arm toward the lower bout, the cut may take the edge no lower than the lowest
    # height still to come, so the edge only falls (D-113 along the edge): cap = base - min(base further on)
    i0 = int(np.argmin(np.hypot(*(OL - C[0]).T))); kb = [k_ for k_ in hobby.knots(d_) if k_[0] == "bout_bass"][0]
    i1 = int(np.argmin(np.hypot(*(OL - np.array([kb[1], kb[2]])).T)))
    seg_ = np.hypot(*np.diff(np.vstack([OL, OL[:1]]), axis=0).T)
    i2 = i1; run_ = 0.0
    while run_ < (90.0 if A.bout_drop > 0 else 0.0): run_ += seg_[i2 % len(OL)]; i2 += 1     # on past the bout, toward the tail
    idx = np.arange(i0, i2 + 1) % len(OL) if i2 > i0 else np.r_[np.arange(i0, len(OL)), np.arange(0, i2 + 1)]
    arc_ = np.r_[0, np.cumsum(np.hypot(*np.diff(OL[idx], axis=0).T))]
    a_b = arc_[int(np.argmin(np.abs(idx - i1)))]
    Tcut = A.bout_drop * (1 - smooth((arc_ - a_b) / 90.0)) if A.bout_drop > 0 else np.zeros(len(idx))
    be = base(OL[idx, 0], OL[idx, 1]); fut = np.minimum.accumulate((be - Tcut)[::-1])[::-1]
    cap = np.clip(be - fut, 0, None)
    cap = np.where(arc_ > a_b, np.minimum(cap, Tcut), np.minimum(cap, A.depth + A.bout_drop))
    etree = cKDTree(OL[idx]); dist_e, ie = etree.query(P)
    capP = np.where(dist_e < 30, cap[ie], np.inf).reshape(shape)
    fixD = inboard | BEYOND_FAR.reshape(shape) | (outside & np.isfinite(capP))
    valD = np.where(inboard, Dd[K].reshape(shape), np.where(np.isfinite(capP), capP, 0.0))
    DF = soap(valD, fixD)
else:
    DF = soap(np.where(inboard, Dd[K].reshape(shape), 0.0), inboard | BEYOND_FAR.reshape(shape))
PROF = 1 - (1 - np.clip(PHI, 0, 1)) ** 2                                             # graded across the scoop (L10)
if A.step_w > 0:
    # D-123: near the arm the depth is taken in a short steep face beside the crease (crisp at its top, a concave foot
    # of radius about step_w^2 / (2 depth)); beyond it the body is the dome lowered by DF. The share of the face is
    # a soap film too: by nearest crease point it would jump inside the bend, where two stretches are equally near.
    a0, a1 = [float(v) for v in A.step_until.split(",")]
    aw_c = (1 - smooth((K / (len(C) - 1) - a0) / (a1 - a0))).reshape(shape)
    AW = np.clip(soap(np.where(inboard, aw_c, 0.0), inboard), 0, 1)
    HSTEP = 1 - (1 - np.clip(Dsg.reshape(shape) / A.step_w, 0, 1)) ** 2
    PROF = AW * HSTEP + (1 - AW) * PROF
CUT = np.where(om, DF * PROF, 0.0)
RAW = CUT.copy()                                                                      # the crisp cut, before the blend (S8's tool)
from scipy.ndimage import distance_transform_edt                                     # carry the cut past the edge (outboard
_, (iy_, ix_) = distance_transform_edt(~om, return_indices=True)                     # cells off the body take their nearest
fill = (~om) & ~inboard & ~BEFORE.reshape(shape)                                     # hollow value), so the softening below
CUT = np.where(fill, CUT[iy_, ix_], CUT)                                             # doesn't lift the top at the edge
FR = (K / (len(C) - 1)).reshape(shape)                                               # where along the crease each cell sits
ap_ = A.widen_from                                                                    # keep the crease's own blend until here
SIG = np.interp(FR, [0, 0.35, ap_, 1.0], [A.r_start, A.r_mid, A.r_mid, A.r_end]) / 2   # fillet ~ 2 sigma; widens only past widen_from
levels = np.unique(np.round(np.geomspace(max(SIG.min(), 0.5), max(SIG.max(), 0.6), 8), 3))   # smoothings to blend between
smoothed = np.stack([gaussian_filter(CUT, sg / G) for sg in levels])
ii = np.clip(np.searchsorted(levels, SIG), 1, len(levels) - 1)                       # linear between the two bracketing widths
w_ = np.clip((SIG - levels[ii - 1]) / (levels[ii] - levels[ii - 1]), 0, 1)
CUT = np.take_along_axis(smoothed, (ii - 1)[None], 0)[0] * (1 - w_) + np.take_along_axis(smoothed, ii[None], 0)[0] * w_
_cut = RegularGridInterpolator((py, px), CUT, bounds_error=False, fill_value=0.0)
def cut_at(P_): return _cut(np.c_[P_[:, 1], P_[:, 0]])

# ---- the new top on a 2 mm grid ----------------------------------------------------------------------------------
Zb = base(P[:, 0], P[:, 1]); Zc = Zb - cut_at(P)
Zg = Zc.reshape(PX.shape); inside = shapely.contains_xy(body, PX, PY)

# ---- checks -------------------------------------------------------------------------------------------------------
def top(x, y): x = np.atleast_1d(x); y = np.atleast_1d(y); return base(x, y) - cut_at(np.c_[x, y])
edge_in = []                                   # 5 mm inside the bass edge, along the scooped stretch
ring = np.asarray(body.exterior.coords)
for p, q in zip(ring[:-1], ring[1:]):
    t_ = (q - p) / max(np.linalg.norm(q - p), 1e-9); n_ = np.array([-t_[1], t_[0]]); m_ = (p + q) / 2
    c_in = m_ + 5 * n_ if shapely.contains_xy(body, *(m_ + 5 * n_)) else m_ - 5 * n_
    if c_in[0] < -40 and -230 < c_in[1] < 20: edge_in.append((float(c_in[0]), float(c_in[1]), float(top(*c_in)[0]), float(base(np.array([c_in[0]]), np.array([c_in[1]]))[0])))
low = min(edge_in, key=lambda e: e[2])
O_ = np.array([3.2, -2.85]); worst = (0.0, None); worst_prof = None; worst_off = (0.0, None); recross = []
for a in np.arange(0, 360, 2.5):
    d2 = np.array([np.cos(np.radians(a)), np.sin(np.radians(a))]); rr = np.arange(1, 420.0)
    Q = O_ + rr[:, None] * d2; m = shapely.contains_xy(body, Q[:, 0], Q[:, 1])
    stop = np.argmin(m) if not m.all() else len(m)
    z_ = top(Q[:stop, 0], Q[:stop, 1])
    if len(z_):
        r_ = float(np.max(z_ - np.minimum.accumulate(z_)))
        if r_ > worst[0]: worst = (r_, float(a)); worst_prof = (Q[:stop:10].round(0).tolist(), z_[::10].round(2).tolist())
        _, kq = tree.query(Q[:stop]); dq = np.einsum("ij,ij->i", Q[:stop] - C[kq], N[kq])
        outb = (dq > 0.5) & (cut_at(Q[:stop]) > 0.05)                             # in the scoop
        back_ = outb.any() and (~outb[np.argmax(outb):]).any()                    # crosses back onto the horn
        if back_: recross.append((float(a), round(r_, 2)))
        elif r_ > worst_off[0]: worst_off = (r_, float(a))
# tightest hollow: along the outboard normals, the smallest radius where the section curves up
rmin = 1e9
for i in range(0, len(C), 5):
    dd = np.arange(0.5, W[i], 1.0); Q = C[i] + dd[:, None] * N[i]
    z_ = top(Q[:, 0], Q[:, 1])
    if len(z_) > 4:
        z1 = np.gradient(z_); z2 = np.gradient(z1)
        k_ = z2 / (1 + z1 ** 2) ** 1.5
        k_ = k_[shapely.contains_xy(body, Q[:, 0], Q[:, 1])]                          # on the body only (near the arm the line runs into the air)
        if (k_ > 1e-6).any(): rmin = min(rmin, float(1 / k_[k_ > 1e-6].max()))
checks = dict(crease_length_mm=round(Ltot, 1), scoop_width_mm=[round(float(W.min()), 1), round(float(W.max()), 1)],
              depth_at_edge_mm=A.depth, armpit_5mm_in=dict(lowest=round(low[2], 2), at=[round(low[0], 1), round(low[1], 1)], before=round(low[3], 2),
              floor=20.0, ok=low[2] >= 20.0), climb_after_dip=dict(worst_mm=round(worst[0], 2), at_deg=worst[1], ok=worst[0] <= 0.3,
              not_recrossing=dict(worst_mm=round(worst_off[0], 2), at_deg=worst_off[1], ok=worst_off[0] <= 0.3),
              recrossing_lines=dict(deg=[recross[0][0], recross[-1][0]] if recross else None, worst_mm=max([r[1] for r in recross], default=0.0))),
              tightest_hollow_mm=round(rmin, 1), removed_cm3=round(float(np.sum(np.where(inside, (Zb - Zc).reshape(PX.shape), 0)) * G * G / 1000), 1))
ringF = [[round(float(x), 2), round(float(-y), 2)] for x, y in OL[::6]]
grid = dict(target=f"crease option {A.name}", version="proposal", grid_mm=G, xs=[float(v) for v in px], ys=[float(v) for v in -py[::-1]],
            z=[[round(float(v), 3) for v in row] for row in Zg[::-1]], inside=["".join("1" if v else "0" for v in row) for row in inside[::-1]],
            edge_in_mm=5.0, edge=[], cage=[], ring=ringF)
json.dump(grid, open(os.path.join(OUT, f"{A.name}_grid.json"), "w"))
RAWc = np.where(fill, RAW[iy_, ix_], RAW) if 'iy_' in dir() else RAW
json.dump(dict(xs=[float(v) for v in px], ys=[float(v) for v in py], cut=[[round(float(v), 3) for v in row] for row in RAWc],
               crease=[[round(float(x), 3), round(float(y), 3)] for x, y in C], tangent=T.round(5).tolist(), normal=N.round(5).tolist(),
               depth=Dd.round(3).tolist()), open(os.path.join(OUT, f"{A.name}_rawcut.json"), "w"))
json.dump(dict(name=A.name, depth=A.depth, step_w=A.step_w, step_until=A.step_until, widen_from=A.widen_from, min_width=A.min_width, edge_follow=A.edge_follow, runout=A.runout, bout_drop=A.bout_drop, end_run=A.end_run, fade_from=A.fade_from, fillet=[A.r_start, A.r_mid, A.r_end], base=os.path.relpath(BASE, ROOT),
               crease=[[round(float(x), 2), round(float(y), 2)] for x, y in C[::5]], checks=checks), open(os.path.join(OUT, f"{A.name}.json"), "w"), indent=1)
print(json.dumps(checks))
if '--debug' in sys.argv[0:0] or os.environ.get('CREASE_DEBUG'): print(worst_prof)
