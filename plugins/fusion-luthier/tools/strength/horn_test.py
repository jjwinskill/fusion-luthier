"""horn_test.py: the bass-horn strength test (P8), finite element analysis (FEA) outside Fusion.

Meshes the upper bass part of the body (design x < 20, y < -150) from the project's outline (`design.json`, read
through `tools/outline/hobby.py`), holds it where it is cut off, puts the neck pocket beside the horn root (56 wide,
closed end at y = -176 with 6.35 corners, 15.9 deep: `pocket_d` is still open, OPEN-01), gives it a top surface,
and applies 150 N at the strap button on the horn's end in three directions. Reports the force at which the peak
along-grain stress reaches the wood's bending strength (MOR), and its ratio to the reference (`horn_ref_force`: the
pre-option-C horn, uncarved, in alder; `horn_ref_<mesh>.json`), for information. Pass (D-115, offset-fly): every load case
breaks at 100 kg or more on the fine mesh: the knocks, the strap pulls, and the strap pulls at the elbow (the armpit).
Edges are square: the round-overs and the crease and scoop aren't modelled yet (P8 limits, C-12).

Tops (pick one):
  flat T [T ...]      the horn thinned to a flat T mm beyond its root, blended over 30 mm (the 13 Dec model)
  --edges k=v,...     a carved top: the smoothest surface (a soap film: harmonic) between the outline's edge heights
                      and 44 mm round the pocket's closed end. Keys: mouth, inner (the cutaway side, horn_bass_inner
                      and the wrist detail_1), wrist (detail_1 alone), tip (horn_bass_tip and pt_1), outer
                      (shoulder_bass), armpit (waist_bass, after the scoop). A crowned (domed) top with the same edge
                      heights has at least this much wood everywhere (a soap film is the lowest surface with no
                      dips between those edges), so a pass here holds for any smooth crowned version.
  --surface FILE      a carved top read from `fusion/checks/top_grid.json` output (the Form's heights)

Options: --design PATH (another outline in the editor's format, e.g. a sandbox edit, for checking);
--woods all (default: red alder, D-035); --label NAME (results file name); --project NAME (default offset-fly).

Run with the venv that holds gmsh, scikit-fem and shapely (about 20-40 s a top in alder):
  PY=~/Documents/ci-sandbox/shape-tooling/.venv/bin/python
  $PY horn_test.py flat 44 40
  $PY horn_test.py --edges mouth=40,inner=36,tip=28,outer=26,armpit=22 --label tilt36
Results: <project>/design/strength/horn_<label>.json, with the edge heights, the top's height across the horn's
narrow part, each load's breaking force and ratio, and where the peak stress sits.

History: 13 Dec, written in the sandbox run against the editor's outline; 14 Dec, repointed to the project's
outline (no sandbox imports) and given carved tops (Josh: "I'd prefer to give you more wiggle room").
"""
import sys, os, json, argparse
import numpy as np, gmsh, shapely
from shapely.geometry import Polygon, box, LineString
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
from scipy.interpolate import RegularGridInterpolator

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "outline"))
import fea, hobby

T_BLANK, POCKET_D, POCKET_END_Y, POCKET_R = 44.0, 15.9, -176.0, 6.35
CUT_X = 20.0

ap = argparse.ArgumentParser()
ap.add_argument("top", nargs="*")
ap.add_argument("--edges"); ap.add_argument("--surface"); ap.add_argument("--design")
ap.add_argument("--woods", default="alder"); ap.add_argument("--check", action="store_true"); ap.add_argument("--cut-y", type=float, default=-150.0); ap.add_argument("--make-ref", action="store_true"); ap.add_argument("--no-tongue", action="store_true")
ap.add_argument("--lc", type=float, default=5.0); ap.add_argument("--fine", type=float); ap.add_argument("--layers", type=int, default=5); ap.add_argument("--label"); ap.add_argument("--project", default="offset-fly")
A = ap.parse_args()
CUT_Y = A.cut_y
PROJ = os.path.join(ROOT, "projects", A.project)
OUT = os.path.join(PROJ, "design", "strength"); os.makedirs(OUT, exist_ok=True)
WOODS = ("red alder",) if A.woods == "alder" else ("red alder", "soft (red) maple", "hard (sugar) maple")

# ---- outline, landmarks, pocket, region -------------------------------------------------------------------------
d = hobby.load(A.design) if A.design else hobby.load(os.path.join(PROJ, "design", "outline", "design.json"))
segs, names = hobby.ring(d)
S = []                                        # (x, y, piece)
for i, s in enumerate(segs):
    if A.no_tongue and i >= len(segs) - 2: continue             # the 13 Dec outline closed the mouths straight across
    for j in range(80): S.append((*hobby.point(s, j / 80), i))
OL = np.array([(x, y) for x, y, _ in S]); PIECE = np.array([p for _, _, p in S])
body = Polygon(OL).buffer(0)
k = {kk[0]: np.array([kk[1], kk[2]]) for kk in hobby.knots(d)}
w = float(d.get("pocket_width_mm", 56)) / 2
pocket = box(-w + POCKET_R, -500, w - POCKET_R, POCKET_END_Y - POCKET_R).buffer(POCKET_R).intersection(body)
region = body.intersection(box(-200, -500, CUT_X, CUT_Y))
region = max(getattr(region, "geoms", [region]), key=lambda g: g.area).simplify(0.4)
a, b = k["horn_bass_inner"], k["shoulder_bass"]                 # the horn's root line, + toward the tip
nv = np.array([-(b - a)[1], (b - a)[0]]); nv /= np.linalg.norm(nv)
if np.dot(k["horn_bass_tip"] - a, nv) < 0: nv = -nv
O = np.asarray(region.exterior.coords)[:-1]
button = O[np.argmin(O[:, 1])]                                  # the horn's end, furthest toward the neck
axis = (k["horn_bass_tip"] + k["pt_1"]) / 2 - (a + b) / 2; axis /= np.linalg.norm(axis)

# the narrow part: from the wrist (detail_1, cutaway side) to the nearest point on the horn's outer side
outer = OL[np.isin(PIECE, [i for i, n in enumerate(names) if n in ("pt_1",)])]
NARROW = (k["detail_1"], outer[np.argmin(np.linalg.norm(outer - k["detail_1"], axis=1))])

# ---- tops ------------------------------------------------------------------------------------------------------
def in_pocket(x, y): return shapely.contains_xy(pocket, x, y)

def flat(t):
    def h(x, y):
        s = nv[0] * (x - a[0]) + nv[1] * (y - a[1])
        ramp = np.clip((s + 10) / 30.0, 0, 1); ramp = ramp * ramp * (3 - 2 * ramp)
        return T_BLANK - (T_BLANK - t) * ramp
    return h

KEYS = {"mouth": ["mouth_bass"], "inner": ["horn_bass_inner", "detail_1"], "wrist": ["detail_1"],
        "tip": ["horn_bass_tip", "pt_1"], "outer": ["shoulder_bass"], "armpit": ["waist_bass"]}
DEFAULT_EDGE = {"mouth_bass": 40.0, "bout_bass": 25.0, "tail": 38.5, "bout_treble": 37.0, "waist_treble": 36.0,
                "mouth_treble": 40.0, "floor_apex": 40.0}

def edge_heights(spec):
    """Height at every outline sample: given at the named points, straight between them along the ring."""
    named = dict(DEFAULT_EDGE)
    for kv in spec.split(","):
        key, v = kv.split("="); key = key.strip()
        for n in KEYS.get(key, [key]): named[n] = float(v)
    starts = {n: int(np.argmax(PIECE == i)) for i, n in enumerate(names)}
    idx = sorted((starts[n], hv) for n, hv in named.items() if n in starts)
    L = len(OL); xi = [i for i, _ in idx]; yi = [hv for _, hv in idx]
    xi = [xi[-1] - L] + xi + [xi[0] + L]; yi = [yi[-1]] + yi + [yi[0]]
    return np.interp(np.arange(L), xi, yi), named

def soap_film(spec, step=1.0):
    EH, named = edge_heights(spec)
    x0, y0, _, _ = region.bounds
    xs = np.arange(x0 - 3 * step, CUT_X + step / 2, step); ys = np.arange(y0 - 3 * step, CUT_Y + step / 2, step)
    X, Y = np.meshgrid(xs, ys)
    inside = shapely.contains_xy(body, X, Y)
    _, near = cKDTree(OL).query(np.c_[X.ravel(), Y.ravel()])
    H = EH[near].reshape(X.shape)
    heel = shapely.contains_xy(pocket, X, Y) & (Y > POCKET_END_Y - 40)          # level round the pocket's closed end
    H[heel] = T_BLANK
    free = inside & ~heel
    ny, nx = X.shape; ids = -np.ones(X.shape, int); ids[free] = np.arange(free.sum())
    rows, cols, vals = [], [], []; rhs = np.zeros(free.sum())
    for (iy, ix) in zip(*np.nonzero(free)):
        r = ids[iy, ix]; diag = 0
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            jy, jx = iy + dy, ix + dx
            if not (0 <= jy < ny and 0 <= jx < nx): continue          # past the cut lines: no flow (Neumann)
            diag += 1
            if free[jy, jx]: rows.append(r); cols.append(ids[jy, jx]); vals.append(-1.0)
            else: rhs[r] += H[jy, jx]
        rows.append(r); cols.append(r); vals.append(float(diag))
    M = coo_matrix((vals, (rows, cols)), shape=(free.sum(),) * 2).tocsr()
    H[free] = spsolve(M, rhs)
    f = RegularGridInterpolator((ys, xs), H, bounds_error=False, fill_value=None)
    return (lambda x, y: f(np.c_[y, x])), named

def from_top_grid(path):
    g = json.load(open(path))
    xs = np.array(g["xs"]); ys = -np.array(g["ys"])               # Fusion Y = -design y
    Z = np.array([[np.nan if v is None else v for v in row] for row in g["z"]], float)
    order = np.argsort(ys); ys = ys[order]; Z = Z[order]
    if np.isnan(Z).any():                                         # misses (over air): nearest hit
        good = ~np.isnan(Z); GX, GY = np.meshgrid(xs, ys)
        _, n = cKDTree(np.c_[GX[good], GY[good]]).query(np.c_[GX[~good], GY[~good]]); Z[~good] = Z[good][n]
    f = RegularGridInterpolator((ys, xs), Z, bounds_error=False, fill_value=None)
    return lambda x, y: f(np.c_[y, x])

def with_pocket(h):
    return lambda x, y: np.where(in_pocket(x, y), np.minimum(h(x, y), T_BLANK - POCKET_D), np.minimum(h(x, y), T_BLANK))

# ---- mesh and solve --------------------------------------------------------------------------------------------
def mesh(h_fn, lc=10.0):
    lc_horn, layers = A.lc, A.layers
    gmsh.initialize(); gmsh.option.setNumber("General.Terminal", 0)
    pts = [gmsh.model.geo.addPoint(x, y, 0) for x, y in O]
    lines = [gmsh.model.geo.addLine(pts[i], pts[(i + 1) % len(pts)]) for i in range(len(pts))]
    s = gmsh.model.geo.addPlaneSurface([gmsh.model.geo.addCurveLoop(lines)])
    gmsh.model.geo.extrude([(2, s)], 0, 0, T_BLANK, numElements=[layers], recombine=False)
    gmsh.model.geo.synchronize()
    f = gmsh.model.mesh.field.add("MathEval")
    sd = f"(({nv[0]})*(x-({a[0]}))+({nv[1]})*(y-({a[1]})))"
    gmsh.model.mesh.field.setString(f, "F", f"{lc_horn} + ({lc} - {lc_horn}) * Max(0, Min(1, (-{sd} - 20) / 40))")
    if A.fine:                     # finer still within 15 mm of the narrow part, growing back to lc_horn by 45 mm
        p, q = NARROW; u = (q - p) / np.linalg.norm(q - p); p = p - 10 * u; q = q + 10 * u; dx, dy = q - p
        tt = f"Max(0, Min(1, ((x-({p[0]}))*({dx}) + (y-({p[1]}))*({dy})) / {dx * dx + dy * dy}))"
        dd = f"Sqrt((x-({p[0]})-{tt}*({dx}))^2 + (y-({p[1]})-{tt}*({dy}))^2)"
        g = gmsh.model.mesh.field.add("MathEval")
        gmsh.model.mesh.field.setString(g, "F", f"{A.fine} + ({lc_horn} - {A.fine}) * Max(0, Min(1, ({dd} - 15) / 30))")
        m = gmsh.model.mesh.field.add("Min"); gmsh.model.mesh.field.setNumbers(m, "FieldsList", [f, g])
        gmsh.model.mesh.field.setAsBackgroundMesh(m)
    else:
        gmsh.model.mesh.field.setAsBackgroundMesh(f)
    gmsh.option.setNumber("Mesh.MeshSizeExtendFromBoundary", 0)
    gmsh.model.mesh.generate(3)
    tags, coords, _ = gmsh.model.mesh.getNodes(); P = coords.reshape(-1, 3)
    order = np.argsort(tags); P = P[order]; tmap = {t: i for i, t in enumerate(np.sort(tags))}
    _, _, conn = gmsh.model.mesh.getElements(3)
    T = np.vectorize(tmap.get)(conn[0].reshape(-1, 4))
    gmsh.finalize()
    P[:, 2] = P[:, 2] * h_fn(P[:, 0], P[:, 1]) / T_BLANK      # shape the top: thickness h(x, y)
    return P, T

perp = np.array([axis[1], -axis[0], 0.0]); perp = perp if perp[0] < 0 else -perp     # in-plane, toward the bass side
LOADS = {"strap pull (along the horn)": np.array([axis[0], axis[1], 0.0]) * 150,
         "strap pull toward the player (along the horn, 45 degrees to the back)": np.array([axis[0], axis[1], -1.0]) / np.sqrt(2) * 150,
         "sideways knock (in the plane)": perp * 150,
         "face knock (toward the back)": np.array([0, 0, -150.0])}

def run(h_fn):
    P, T = mesh(h_fn)
    fixed = np.where((P[:, 1] > CUT_Y - 0.5) | (P[:, 0] > CUT_X - 0.5))[0]
    hb = h_fn(np.array([button[0]]), np.array([button[1]]))[0]
    patch = np.where((np.hypot(P[:, 0] - button[0], P[:, 1] - button[1]) < 7.0) & (np.abs(P[:, 2] - hb / 2) < 7.0))[0]
    cen = P[T].mean(axis=1)
    s_el = nv[0] * (cen[:, 0] - a[0]) + nv[1] * (cen[:, 1] - a[1])
    horn = (s_el > -25) & (np.hypot(cen[:, 0] - button[0], cen[:, 1] - button[1]) > 15)
    # the elbow: where the bass arm's underside meets the body (the armpit, waist_bass), within 30 mm; away from the hold
    elbow = (np.hypot(cen[:, 0] - k["waist_bass"][0], cen[:, 1] - k["waist_bass"][1]) < 30) & (cen[:, 1] < CUT_Y - 15)
    out = {}
    for wd in WOODS:
        C = fea.stiffness(fea.WOODS[wd]); out[wd] = {}
        ib, m, res = fea.solve_multi(P, T, C, fixed, [[(patch, F)] for F in LOADS.values()])
        for (nm, F), (u, sig) in zip(LOADS.items(), res):
            sL = np.abs(sig[horn, 1]).max()
            iL = np.argmax(np.abs(sig[horn, 1])); where = cen[horn][iL]
            out[wd][nm] = dict(sL=float(sL), F_fail=float(150 * fea.WOODS[wd]["MOR"] / sL),
                               at=[round(float(v)) for v in where])
            if elbow.any():           # along the grain against MOR, across it (tension) against Tperp: the lower governs
                eL = float(np.abs(sig[elbow, 1]).max()); eP = float(max(sig[elbow, 0].max(), sig[elbow, 2].max(), 1e-9))
                wdv = fea.WOODS[wd]
                out[wd][nm]["elbow"] = dict(sL=eL, sperp=eP, F_fail=float(150 * min(wdv["MOR"] / eL, wdv["Tperp"] / eP)),
                                            governs="across the grain" if wdv["Tperp"] / eP < wdv["MOR"] / eL else "along the grain")
    return out, len(P)

def across_narrow(h_fn, n=9):
    p, q = NARROW; t = np.linspace(0, 1, n); pts = p[None] + (q - p)[None] * t[:, None]
    return [[round(float(x), 1), round(float(y), 1), round(float(z), 1)] for (x, y), z in zip(pts, h_fn(pts[:, 0], pts[:, 1]))]

RATIO_MIN = 1.15                        # D-111 (retired 14 Dec): reported for information only
FORCE_MIN = 981.0                       # D-115, `horn_force_min`: 100 kg; every load case, fine mesh
MESHES = {"coarse": ["--lc", "5", "--layers", "5"], "fine": ["--lc", "5", "--fine", "2", "--layers", "8"]}
MESHKEY = f"lc{A.lc:g}_L{A.layers}" + (f"_f{A.fine:g}" if A.fine else "") + ("" if not A.no_tongue else "_notongue") + ("" if A.cut_y == -150.0 else f"_cut{A.cut_y:g}")
REF_FILE = os.path.join(OUT, f"horn_ref_{MESHKEY}.json")
REF = json.load(open(REF_FILE))["results"]["red alder"] if os.path.exists(REF_FILE) and not A.make_ref else None

def top_map(h_fn, step=3.0):
    x0, y0, _, _ = region.bounds
    xs = np.arange(np.floor(x0), CUT_X + 0.1, step); ys = np.arange(np.floor(y0), CUT_Y + 0.1, step)
    X, Y = np.meshgrid(xs, ys); inside = shapely.contains_xy(region.buffer(1.0), X, Y)
    Z = np.round(h_fn(X.ravel(), Y.ravel()).reshape(X.shape), 2)
    return dict(step=step, xs=xs.tolist(), ys=ys.tolist(), z=[[float(z) if ok else None for z, ok in zip(rz, ri)] for rz, ri in zip(Z, inside)])

def report(label, h_fn, extra):
    r, n = run(h_fn)
    rec = dict(label=label, outline=d.get("name"), nodes=n, mesh=dict(key=MESHKEY, lc=A.lc, fine=A.fine, layers=A.layers, tongue=not A.no_tongue), top=extra, across_narrow=across_narrow(h_fn), results=r,
               region=[[round(float(x), 1), round(float(y), 1)] for x, y in O], pocket=[[round(float(x), 1), round(float(y), 1)] for x, y in np.asarray(pocket.exterior.coords)],
               narrow=[[round(float(v), 1) for v in pt] for pt in NARROW], button=[round(float(v), 1) for v in button], map=top_map(h_fn))
    if REF:
        al = r["red alder"]
        rec["ratio"] = {nm.split(" (")[0]: round(al[nm]["F_fail"] / REF[nm]["F_fail"], 3) for nm in LOADS if "knock" in nm}
        rec["pass_margin"] = all(v >= RATIO_MIN for v in rec["ratio"].values())
    json.dump(rec, open(os.path.join(OUT, f"horn_{label}.json"), "w"), indent=1)
    al = r["red alder"]
    print(f"--- {label} ({n} nodes); across the narrow part (cutaway -> outer) "
          + " ".join(f"{z:.1f}" for _, _, z in rec["across_narrow"]))
    print("    " + " | ".join(f"{nm.split(' (')[0]}: breaks ~{c['F_fail'] / 1000:.2f} kN at {c['at']}" for nm, c in al.items()))
    el = {nm: c["elbow"] for nm, c in al.items() if "elbow" in c and "strap" in nm}
    if el: print("    elbow (armpit): " + " | ".join(f"{nm.split(' (')[0]}{' 45° back' if '45' in nm else ''}: breaks ~{c['F_fail'] / 1000:.2f} kN ({c['governs']})" for nm, c in el.items()))
    if REF: print(f"    ratio to the reference on this mesh: face {rec['ratio']['face knock']:.2f}, sideways {rec['ratio']['sideways knock']:.2f}")
    else: print(f"    no reference for mesh {MESHKEY}: make one with --make-ref --design <project>/design/strength/ref_outline.json")
    return rec

def check_both():
    """Run this top on both standard meshes (each against its own reference) and judge by the 100 kg floor on the fine mesh (D-115)."""
    import subprocess
    base = [a for a in sys.argv[1:] if a != "--check"]
    if "--label" in base: i = base.index("--label"); label = base[i + 1]; del base[i:i + 2]
    else: label = "check"
    recs = {}
    for name, flags in MESHES.items():
        subprocess.run([sys.executable, os.path.abspath(__file__)] + base + flags + ["--label", f"{label}_{name}"], check=True)
        hits = sorted(f for f in os.listdir(OUT) if f.startswith(f"horn_{label}_{name}") and f.endswith(".json"))
        recs[name] = json.load(open(os.path.join(OUT, hits[-1])))
    worst = min(v for r in recs.values() for v in r["ratio"].values())
    al = recs["fine"]["results"]["red alder"]
    forces = {nm.split(" (")[0]: c["F_fail"] for nm, c in al.items()}
    forces.update({"elbow, " + nm.split(" (")[0]: c["elbow"]["F_fail"] for nm, c in al.items() if "elbow" in c and "strap" in nm})
    weak = min(forces, key=forces.get)
    print(f"=== {label}: fine mesh, weakest case {weak}: breaks at {forces[weak] / 1000:.2f} kN (about {forces[weak] / 9.81:.0f} kg) -> "
          + ("PASS" if forces[weak] >= FORCE_MIN else "FAIL") + f" (needs {FORCE_MIN / 9.81:.0f} kg, D-115). Ratio to the reference, for information: lowest {worst:.2f}.")

if __name__ == "__main__":
    if A.check:
        check_both(); sys.exit()
    if A.make_ref:                  # the reference: the pre-option-C horn, uncarved (D-071; for information under D-115)
        r, n = run(with_pocket(flat(T_BLANK)))
        json.dump(dict(note="Reference for horn strength (D-071; for information under D-115): the pre-option-C outline (og_revisited_2_final), uncarved, "
                       "this mesh setting. Made by horn_test.py --make-ref.", outline=d.get("name"), mesh=MESHKEY, nodes=n, results=r),
                  open(REF_FILE, "w"), indent=1)
        print(f"reference {MESHKEY}: " + ", ".join(f"{nm.split(' (')[0]} {c['F_fail'] / 1000:.2f} kN" for nm, c in r["red alder"].items()))
        sys.exit()
    if A.edges:
        h, named = soap_film(A.edges)
        report(A.label or "edges", with_pocket(h), dict(kind="soap film", edges=A.edges,
               named={n: named[n] for n in ("mouth_bass", "horn_bass_inner", "detail_1", "horn_bass_tip", "pt_1", "shoulder_bass", "waist_bass") if n in named}))
    elif A.surface:
        report(A.label or "surface", with_pocket(from_top_grid(A.surface)), dict(kind="surface", file=os.path.relpath(A.surface, ROOT)))
    else:
        ts = [float(v) for v in (A.top[1:] if A.top and A.top[0] == "flat" else A.top)] or [44, 40, 36]
        for t in ts:
            report(f"{A.label + '_' if A.label else ''}flat{t:g}", with_pocket(flat(t)), dict(kind="flat", t=t))
