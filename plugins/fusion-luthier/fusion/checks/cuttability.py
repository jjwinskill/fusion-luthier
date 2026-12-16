"""cuttability.py: read-only cuttability checks on "Body blank" (`projects/offset-fly/design/cuttability_checks.md`).
Run with readOnly: true, one MODE at a time if a call nears 45 s. Samples faces with their own evaluators (batch calls);
never ray grids [script-conventions.md, "Things that bite"]. Report: <project>/fusion/state/cuttability_<mode>.json
  faces:  per face, how it can be reached on a 3-axis machine (from the top, from the back, a side wall, or both: the
          flip or a hand router), its steepest slope from the top, and its tightest concave radius against the ball
          sizes (`min_radius_checks`), with concavity tested geometrically (no curvature-sign convention assumed).
  routes: each TOP_/BACK_ sketch's smallest inside corner and hole, and the bit it implies (D-106).
  walls:  the thinnest wood between neighbouring routes (measureMinimumDistance between their features' faces), and
          under every top floor (to the back plane).
  stack:  the string-height stack-up in one line (P14), with OPEN-01's placeholder pocket depth.
Numbers it compares against are parameters.md check targets (Fusion "no" rows), named here."""
import adsk.core, adsk.fusion, json, math, os, time

MODE = "faces"                                   # "faces" | "routes" | "walls" | "stack"
PROJECT = os.path.expanduser("~/Documents/dev/fusion-luthier/projects/offset-fly")
COMP, BODY = "Body", "Body blank"
NUV = 9                                          # samples per face direction (faces mode)
H_PROBE = 1.0                                    # mm: neighbour step for the concavity test
BUDGET_S = 300                                   # stop sampling faces past this, and say so (the client waits 600 s; 15 Dec)
BALLS = (6.35, 12.7, 19.05)                      # min_radius_checks
SLOPES = (30, 45)                                # slope_bands
MIN_WALL, FLOOR_POCKET_MIN = 4.0, 24.0           # min_wall, floor_pocket_min (house rules)
HEEL_THK, H_SAD = 25.0, (2.1, 3.5)               # heel_thk (open, OPEN-01: today's 25), h_sad_lo / h_sad_hi
SAD_MIN, SAD_MAX = (8.8, 10.5), (11.8, 15.5)     # sad_min / sad_max: VS-100N estimates, unmeasured (C-10)
WALL_PAIRS = [("S11 neck pocket", "S11 neck pickup route"), ("S11 bridge pickup route", "S11 vibrato slot (top half)"),
              ("S11 bridge pickup route", "S13 stud insert holes"), ("S11 bridge wire well", "S12 spring cavity"),
              ("S11 bridge pickup route", "S12 spring cavity"), ("S11 neck pickup route", "S12 spring cavity"),
              ("S12 control cavity", "S12 vibrato block pocket"), ("S12 control cavity", "S12 spring cavity"),
              ("S12 vibrato block pocket", "S13 stud insert holes"), ("S11 arm-insert notch", "S12 control cavity"),
              ("S11 neck pocket", "S13 ferrule counterbores"), ("S12 cavity cover ledge", "S13 pot and toggle holes")]
def P(x, y, z): return adsk.core.Point3D.create(x / 10, y / 10, z / 10)       # mm -> cm
def Vc(x, y, z): return adsk.core.Vector3D.create(x, y, z)

def bit_for(r_mm, margin=0.5):  # the largest D-106 flat bit that cuts an inside corner of radius r
    for name, rad in (('1/2"', 6.35), ('3/8"', 4.7625), ('1/4"', 3.175)):
        if r_mm >= rad + margin - 1e-9: return name
    return "smaller than 1/4\": by hand or a smaller bit"

def project(fe, p):
    ok, prm = fe.getParameterAtPoint(p)
    if not ok: return None
    ok, q = fe.getPointAtParameter(prm)
    return q if ok else None

def faces_mode(body, out, t0):
    rows, worst, slopes, partial = [], {b: [] for b in BALLS}, [0, 0, 0], False
    for idx in range(body.faces.count):
        if time.time() - t0 > BUDGET_S: partial = True; break
        f = body.faces.item(idx); fe = f.evaluator; r = fe.parametricRange()
        u0, v0, u1, v1 = r.minPoint.x, r.minPoint.y, r.maxPoint.x, r.maxPoint.y
        prm = [adsk.core.Point2D.create(u0 + (u1 - u0) * (i + 0.5) / NUV, v0 + (v1 - v0) * (j + 0.5) / NUV)
               for i in range(NUV) for j in range(NUV)]
        prm = [q for q in prm if fe.isParameterOnFace(q)]
        if not prm: continue
        _, pts = fe.getPointsAtParameters(prm); _, nrm = fe.getNormalsAtParameters(prm)
        _, dirs, kmax, kmin = fe.getCurvatures(prm)
        nz = [n.z for n in nrm]
        reach = ("wall" if all(abs(z) < 0.02 for z in nz) else "top" if all(z > -0.02 for z in nz)
                 else "back" if all(z < 0.02 for z in nz) else "both sides: flip or hand")
        conc, smax = None, 0.0
        for k, p in enumerate(pts):
            n = nrm[k]
            if reach == "top" and n.z > 0.02:
                s = math.degrees(math.acos(max(-1.0, min(1.0, n.z)))); smax = max(smax, s)
                slopes[0 if s < SLOPES[0] else 1 if s < SLOPES[1] else 2] += 1
            d1 = dirs[k]; d2 = n.crossProduct(d1)
            for d, kap in ((d1, kmax[k]), (d2, kmin[k])):
                if abs(kap) < 1 / 5.0: continue                 # 1/cm: radius over 50 mm, never a problem
                h = H_PROBE / 10; qa = project(fe, P((p.x + h * d.x) * 10, (p.y + h * d.y) * 10, (p.z + h * d.z) * 10))
                qb = project(fe, P((p.x - h * d.x) * 10, (p.y - h * d.y) * 10, (p.z - h * d.z) * 10))
                if qa is None or qb is None: continue
                m = Vc((qa.x + qb.x) / 2 - p.x, (qa.y + qb.y) / 2 - p.y, (qa.z + qb.z) / 2 - p.z)
                if m.dotProduct(n) > 1e-7:                       # the neighbours rise outward: a hollow, concave
                    rad = 10 / abs(kap)
                    if conc is None or rad < conc[0]: conc = (round(rad, 2), round(p.x * 10, 1), round(p.y * 10, 1), round(p.z * 10, 1))
        bb = f.boundingBox
        row = {"face": idx, "type": f.geometry.surfaceType, "area_mm2": round(f.area * 100, 1), "reach": reach,
               "z": [round(bb.minPoint.z * 10, 2), round(bb.maxPoint.z * 10, 2)],
               "max_slope_deg": round(smax, 1) if reach == "top" else None, "min_concave_r": conc}
        rows.append(row)
        if conc and reach in ("top", "both sides: flip or hand"):
            for b in BALLS:
                if conc[0] < b: worst[b].append(conc)
    tot = sum(slopes) or 1
    out.update(faces=rows, partial=partial,
               concave_tighter_than_ball={str(b): sorted(v)[:10] for b, v in worst.items()},
               top_slope_share={f"<{SLOPES[0]}": round(slopes[0] / tot, 3), f"{SLOPES[0]}-{SLOPES[1]}": round(slopes[1] / tot, 3),
                                f">{SLOPES[1]}": round(slopes[2] / tot, 3)},
               not_from_top=[r["face"] for r in rows if r["reach"] in ("back", "both sides: flip or hand")])

def routes_mode(design, out):
    rows = {}
    for sk in design.rootComponent.sketches:
        if not (sk.name.startswith("TOP_") or sk.name.startswith("BACK_")): continue
        arcs = [a.radius * 10 for a in sk.sketchCurves.sketchArcs]
        holes = [c.radius * 20 for c in sk.sketchCurves.sketchCircles if not c.isConstruction]
        rows[sk.name] = {"min_corner_r": round(min(arcs), 3) if arcs else None, "bit": bit_for(min(arcs)) if arcs else None,
                         "holes_d": sorted({round(d, 3) for d in holes}), "profiles": sk.profiles.count,
                         "fully_constrained": sk.isFullyConstrained}
    out["sketches"] = rows

def walls_mode(app, design, comp, body, out):
    # BROKEN (15 Dec): native faces raise "invalid argument geometryOne"; occurrence proxies run but return floor-plane
    # gaps (neck pocket to neck pickup 5.1 = 28.1 - 23, against 17.8 of wood in plan). Fix before trusting it.
    feats = {f.name: f for f in comp.features.extrudeFeatures}
    mm = app.measureManager; walls = []
    for a, b in WALL_PAIRS:
        if a not in feats or b not in feats: walls.append([a, b, None, "feature missing"]); continue
        best = None
        for fa in feats[a].faces:
            for fb in feats[b].faces:
                d = mm.measureMinimumDistance(fa, fb).value * 10
                best = d if best is None else min(best, d)
        walls.append([a, b, round(best, 2) if best is not None else None,
                      "pass" if best is not None and best >= MIN_WALL else "through (merged)" if best == 0 else "FAIL" if best is not None else "no faces"])
    floors = {}
    for name, f in feats.items():
        if name.startswith("S11"):
            ez = sorted({round(fc.pointOnFace.z * 10, 3) for fc in f.endFaces})
            floors[name] = {"floor_z": ez, "wood_to_back": min(ez) if ez else None}
    out.update(walls=walls, min_wall=MIN_WALL, floors=floors, floor_pocket_min=FLOOR_POCKET_MIN)

def stack_mode(design, body, out):
    FALLBACK = {"fret_h": 1.45}                              # parameters.md row `fret_w` / `fret_h`; not loaded into Fusion (15 Dec)
    def v(n):
        p = design.userParameters.itemByName(n) or design.allParameters.itemByName(n)
        if p is None: out.setdefault("not_in_fusion", {})[n] = FALLBACK[n]; return FALLBACK[n]
        return p.value * 10
    best = None
    for f in body.faces:                                     # the top at X 0, Y 0 (the saddles), by projection
        bb = f.boundingBox
        if not (bb.minPoint.x <= 0 <= bb.maxPoint.x and bb.minPoint.y <= 0 <= bb.maxPoint.y): continue
        fe, z, q = f.evaluator, 44.0, None
        for _ in range(6):                                   # re-project from straight above until it lands at (0, 0)
            q = project(fe, P(0, 0, z))
            if q is None or (abs(q.x) < 1e-7 and abs(q.y) < 1e-7): break
            z = q.z * 10
        if q is None or abs(q.x) > 1e-5 or abs(q.y) > 1e-5: continue
        ok, prm = fe.getParameterAtPoint(q); okn, n = fe.getNormalAtParameter(prm) if ok else (False, None)
        if ok and okn and abs(n.z) > 0.05 and fe.isParameterOnFace(prm): best = q.z * 10 if best is None else max(best, q.z * 10)
    if best is None: raise RuntimeError("no top found at X 0, Y 0")
    pitch = design.userParameters.itemByName("pitch").value          # radians
    hfp = (v("t_blank") - v("pocket_d")) + HEEL_THK + v("fret_h") + (-v("heel_end_y")) * math.tan(pitch) - best
    lo, hi = SAD_MIN[0] - 0.5, SAD_MAX[1] - H_SAD[1]
    out["stack_up"] = {"z_seat": round(best, 2), "H_fp": round(hfp, 2), "string_needed": [round(hfp + H_SAD[0], 2), round(hfp + H_SAD[1], 2)],
                       "window": [round(lo, 2), round(hi, 2)], "pass": lo <= hfp <= hi,
                       "line": f"pocket_d {v('pocket_d'):.1f} (placeholder), pitch 1 deg, heel {HEEL_THK}, seat {best:.2f}: H_fp {hfp:.2f} mm "
                               f"against {lo:.1f}-{hi:.1f} (VS-100N estimates): {'pass' if lo <= hfp <= hi else 'fail'}; pocket depth is deferred (OPEN-01)"}

def run(_context: str):
    app = adsk.core.Application.get(); design = adsk.fusion.Design.cast(app.activeProduct)
    comp = next(c for c in design.allComponents if c.name == COMP); body = comp.bRepBodies.itemByName(BODY)
    t0 = time.time(); out = {"mode": MODE, "doc": app.activeDocument.name, "modified": app.activeDocument.isModified}
    if MODE == "faces": faces_mode(body, out, t0)
    elif MODE == "routes": routes_mode(design, out)
    elif MODE == "walls": walls_mode(app, design, comp, body, out)
    elif MODE == "stack": stack_mode(design, body, out)
    else: raise RuntimeError(f"unknown MODE {MODE!r}")
    out["seconds"] = round(time.time() - t0, 1)
    txt = json.dumps(out)
    with open(os.path.join(PROJECT, "fusion", "state", f"cuttability_{MODE}.json"), "w") as fh: fh.write(txt)
    print(json.dumps({k: v for k, v in out.items() if k not in ("faces",)})[:20000])
