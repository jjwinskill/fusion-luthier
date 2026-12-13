"""Bass horn strength test on horn C (13 Dec). The upper bass part of the body (x < 20, y < -150) is meshed as a
slab, held where it is cut off, with the neck pocket (16 mm deep) next to the horn root. The horn is thinned to a
set thickness beyond its root (a flat horn of thickness t, blended in over 30 mm). 150 N is applied at the strap
button on the horn's end in three directions. Reports the peak along-grain stress and the force at which it would
reach the wood's bending strength (MOR); compare against today's uncarved horn (t = 44).
Usage: python horn_test.py"""
import sys, json, math, numpy as np, gmsh
RUN = "~/Documents/ci-sandbox/guitar-offset-fly/runs/2026-10-25-offset-fly"
sys.path.insert(0, RUN + "/drawings/strength"); sys.path.insert(0, RUN + "/template"); sys.path.insert(0, RUN + "/editor")
import fea
from guitarshape import core, hardware
import extra
from shapely.geometry import Polygon, box, Point, LineString
import shapely

import os
DESIGN = os.environ.get("DESIGN", "og_revisited_2_hornC")
d = json.load(open(RUN + f"/editor/edits/{DESIGN}.json"))
body = Polygon(core.outline(d, 1.0)).buffer(0)
region = body.intersection(box(-200, -400, 20, -150))
region = max(getattr(region, "geoms", [region]), key=lambda g: g.area).simplify(0.4)
k = {kk.name: np.array([kk.x, kk.y]) for kk in core.knots(d)}
pocket = {c["name"]: c for c in hardware.cavities(d, extra.BRIEF)}["neck pocket"]["poly"]
# the horn's root line (inner root to shoulder) and its signed distance, + toward the tip
a, b = k["horn_bass_inner"], k["shoulder_bass"]
nv = np.array([-(b - a)[1], (b - a)[0]]); nv /= np.linalg.norm(nv)
if np.dot(k["horn_bass_tip"] - a, nv) < 0: nv = -nv
O = np.asarray(region.exterior.coords)[:-1]
button = O[np.argmin(O[:, 1])]                       # the horn's end (furthest toward the neck)
axis = (k["horn_bass_tip"] + k["pt_1"]) / 2 - (a + b) / 2; axis /= np.linalg.norm(axis)

def mesh(h_fn, lc_horn=5.0, lc=10.0, layers=5):
    gmsh.initialize(); gmsh.option.setNumber("General.Terminal", 0)
    pts = [gmsh.model.geo.addPoint(x, y, 0) for x, y in O]
    lines = [gmsh.model.geo.addLine(pts[i], pts[(i + 1) % len(pts)]) for i in range(len(pts))]
    s = gmsh.model.geo.addPlaneSurface([gmsh.model.geo.addCurveLoop(lines)])
    gmsh.model.geo.extrude([(2, s)], 0, 0, 44.0, numElements=[layers], recombine=False)
    gmsh.model.geo.synchronize()
    f = gmsh.model.mesh.field.add("MathEval")
    sd = f"(({nv[0]})*(x-({a[0]}))+({nv[1]})*(y-({a[1]})))"
    gmsh.model.mesh.field.setString(f, "F", f"{lc_horn} + ({lc} - {lc_horn}) * Max(0, Min(1, (-{sd} - 20) / 40))")
    gmsh.model.mesh.field.setAsBackgroundMesh(f)
    gmsh.option.setNumber("Mesh.MeshSizeExtendFromBoundary", 0)
    gmsh.model.mesh.generate(3)
    tags, coords, _ = gmsh.model.mesh.getNodes(); P = coords.reshape(-1, 3)
    order = np.argsort(tags); P = P[order]; tmap = {t: i for i, t in enumerate(np.sort(tags))}
    _, _, conn = gmsh.model.mesh.getElements(3)
    T = np.vectorize(tmap.get)(conn[0].reshape(-1, 4))
    gmsh.finalize()
    P[:, 2] = P[:, 2] * h_fn(P[:, 0], P[:, 1]) / 44.0      # shape the top: thickness h(x, y)
    return P, T

def thickness(t):
    def h(x, y):
        s = nv[0] * (x - a[0]) + nv[1] * (y - a[1])
        ramp = np.clip((s + 10) / 30.0, 0, 1); ramp = ramp * ramp * (3 - 2 * ramp)
        hh = 44.0 - (44.0 - t) * ramp
        inpk = shapely.contains_xy(pocket, x, y)
        return np.where(inpk, np.minimum(hh, 44.0 - 15.9), hh)
    return h

perp = np.array([axis[1], -axis[0], 0.0]); perp = perp if perp[0] < 0 else -perp     # in-plane, toward the bass side
LOADS = {"strap pull (along the horn)": np.array([axis[0], axis[1], 0.0]) * 150,
         "sideways knock (in the plane)": perp * 150,
         "face knock (toward the back)": np.array([0, 0, -150.0])}

def run(t, woods=("red alder", "soft (red) maple", "hard (sugar) maple")):
    P, T = mesh(thickness(t))
    fixed = np.where((P[:, 1] > -150.0 - 0.5) | (P[:, 0] > 20.0 - 0.5))[0]
    hb = thickness(t)(np.array([button[0]]), np.array([button[1]]))[0]
    patch = np.where((np.hypot(P[:, 0] - button[0], P[:, 1] - button[1]) < 7.0) & (np.abs(P[:, 2] - hb / 2) < 7.0))[0]
    cen = P[T].mean(axis=1)
    s_el = nv[0] * (cen[:, 0] - a[0]) + nv[1] * (cen[:, 1] - a[1])
    horn = (s_el > -25) & (np.hypot(cen[:, 0] - button[0], cen[:, 1] - button[1]) > 15)     # horn and its root, away from the load
    out = {}
    for w in woods:
        C = fea.stiffness(fea.WOODS[w]); out[w] = {}
        ib, m, res = fea.solve_multi(P, T, C, fixed, [[(patch, F)] for F in LOADS.values()])
        for (nm, F), (u, sig) in zip(LOADS.items(), res):
            sL = np.abs(sig[horn, 1]).max(); sperp = max(sig[horn, 0].max(), sig[horn, 2].max(), 0)
            iL = np.argmax(np.abs(sig[horn, 1])); where = cen[horn][iL]
            out[w][nm] = dict(sL=sL, sperp=sperp, F_fail=150 * fea.WOODS[w]["MOR"] / sL, at=(round(where[0]), round(where[1]), round(where[2])))
    return out, len(P)

if __name__ == "__main__":
    ts = [float(v) for v in sys.argv[1:]] or [44, 36, 30, 26, 22]
    res = {}
    for t in ts:
        r, n = run(t); res[t] = r
        print(f"--- horn thickness {t:.0f} mm ({n} nodes)")
        for w, cases in r.items():
            print("   %-20s " % w + " | ".join(f"{nm.split(' (')[0]}: {c['sL']:.1f} MPa, breaks at ~{c['F_fail'] / 1000:.1f} kN" for nm, c in cases.items()))
    json.dump({str(t): r for t, r in res.items()}, open(RUN + f"/drawings/strength/horn_results_{DESIGN}_{'_'.join(str(int(t)) for t in ts)}.json", "w"), default=float, indent=1)
