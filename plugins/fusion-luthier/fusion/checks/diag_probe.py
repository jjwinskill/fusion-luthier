"""diag_probe.py: read-only probe for the 15 Dec diagnosis of the option A round-over trial and the S8 crease
(Josh's five red circles). Run with readOnly: true: send the source through fusion/lib/fusion_mcp.py (run_script(src, read_only=True))
with the settings lines below replaced. It creates, edits and saves nothing: it evaluates sketches, edges and faces and
casts rays, then writes one JSON file to OUT.
  MODE "roundover": stations every STEP mm round LAYOUT_outline inside each WINDOWS [from, to] (s, mm from the neck
                    pocket's bass corner, as edge_probe.py): the plan width of the top and the back round-over (the
                    inset where the ray stops hitting a fillet face, to 0.02 mm), the outline's plan radius there,
                    and full top/back profiles at PROFILE_S.
  MODE "crease":    the crease edge (S8 cut face against the dome) every 0.5 mm, and LAYOUT_crease, both in plan.
  MODE "face":      the FACE_ROLE face on an NUV grid of its own parameters: point, normal curvature along x and
                    along y (1/mm), principal curvatures, and whether the parameter lies on the trimmed face.
  MODE "xsec":      heights along LINES [x, y, dx, dy] (a point and a plan direction) from -XS_HALF to +XS_HALF.
  MODE "radius":    the built round-over radius: each RADIUS_ROLES fillet face's curvature across the edge (square to
                    the outline's direction, in the face's tangent plane) and 1/its sharper principal curvature (true
                    across a rolling ball whose edge slopes steeply), every RAD_STEP mm along it at RAD_ACROSS points
                    across, with s (as edge_probe.py) of each sample.
  MODE "topz":      the top's height every GRID mm over BOX, from the dome's and scoop's own surfaces (no rays).
  MODE "grid":      rays every GRID mm over BOX [x0, x1, y0, y1]: height, which face, and (CURV) the normal
                    curvature of that face along x and along y (1/mm), from the face's own evaluator.
Frame: Fusion's (x right, y toward the neck, z up from the back), mm."""
import adsk.core, adsk.fusion, json, math, time

DOC_NAME, COMP, BODY = "offset-fly", "Body", "Body blank"
MODE = "roundover"
OUT = "/tmp/diag_probe.json"
STEP, WINDOWS, PROFILE_S, PROF_STEP, PROF_LEN = 1.0, [[1100, 1420]], [], 0.25, 25.0
BOX, GRID, CURV = [-160, -50, -45, 200], 1.0, True
FACE_ROLE, NUV = "scoop", [160, 160]
LINES, XS_HALF, XS_STEP = [], 30.0, 0.25
RADIUS_ROLES, RAD_STEP, RAD_ACROSS = ["top", "back"], 2.0, 5
FEATS = {"top": ("s10 top round-over fillet", "s10 top round-over"), "back": ("s09 back round-over",), "scoop": ("S8 crease and scoop cut",)}


def run(_context: str):
    t_start = time.time()
    app = adsk.core.Application.get()
    design = adsk.fusion.Design.cast(app.activeProduct)
    if app.activeDocument.dataFile is None or app.activeDocument.dataFile.name != DOC_NAME:
        raise RuntimeError("wrong document %r" % app.activeDocument.name)
    root = design.rootComponent
    comp = next(c for c in design.allComponents if c.name == COMP)
    body = comp.bRepBodies.itemByName(BODY)
    P, V = adsk.core.Point3D.create, adsk.core.Vector3D.create
    idx = {body.faces.item(i).entityToken: i for i in range(body.faces.count)}
    tl = design.timeline
    role = {}
    for i in range(tl.count):
        it = tl.item(i)
        items = [adsk.fusion.TimelineGroup.cast(it).item(j) for j in range(adsk.fusion.TimelineGroup.cast(it).count)] if it.isGroup else [it]
        for f in items:
            for k, names in FEATS.items():
                if f.name in names and f.entity is not None and hasattr(f.entity, "faces"):
                    fs = f.entity.faces
                    role[k] = sorted(idx[fs.item(j).entityToken] for j in range(fs.count) if fs.item(j).entityToken in idx)
    out = {"mode": MODE, "doc": app.activeDocument.name, "modified": app.activeDocument.isModified, "roles": role}

    def ray(x, y, down=True):
        hp = adsk.core.ObjectCollection.create()
        z0 = 30.0 if down else -30.0
        found = root.findBRepUsingRay(P(x / 10, y / 10, z0), V(0, 0, -1 if down else 1),
                                      adsk.fusion.BRepEntityTypes.BRepFaceEntityType, -1.0, False, hp)
        best = None
        for k in range(hp.count):
            f = found.item(k)
            if f.body.name != BODY: continue
            z = hp.item(k).z * 10
            fn = f.nativeObject or f                     # rays from the root return proxies, whose tokens differ
            if best is None or (z > best[0] if down else z < best[0]): best = (z, idx.get(fn.entityToken), fn, hp.item(k))
        return best

    ev = root.sketches.itemByName("LAYOUT_outline").sketchCurves.sketchFixedSplines.item(0).worldGeometry.evaluator
    _, t0, t1 = ev.getParameterExtents()
    _, total = ev.getLengthAtParameter(t0, t1)
    total *= 10.0
    _, pts = ev.getPointsAtParameters([t0 + (t1 - t0) * k / 2000 for k in range(2000)])
    ring = [(p.x * 10, p.y * 10) for p in pts]
    side = 1.0 if sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(ring, ring[1:] + ring[:1])) > 0 else -1.0

    def station(s):
        _, t = ev.getParameterAtLength(t0, (s % total) / 10.0)
        _, p = ev.getPointAtParameter(t)
        _, tg = ev.getTangent(t)
        _, d, k = ev.getCurvature(t)
        n = math.hypot(tg.x, tg.y)
        nx, ny = -side * tg.y / n, side * tg.x / n
        conv = 1.0 if (d.x * nx + d.y * ny) > 0 else -1.0
        return p.x * 10, p.y * 10, nx, ny, conv * k / 10.0

    if MODE == "roundover":
        out["perimeter_mm"] = round(total, 2)
        def width(x, y, nx, ny, down, faces):
            h = ray(x + nx * 0.05, y + ny * 0.05, down)
            if h is None or h[1] not in faces: return None, (round(h[0], 3) if h else None)
            lo, hi = 0.05, 25.0
            hh = ray(x + nx * hi, y + ny * hi, down)
            if hh is not None and hh[1] in faces: return 99.0, round(h[0], 3)
            while hi - lo > 0.02:
                m = (lo + hi) / 2
                hm = ray(x + nx * m, y + ny * m, down)
                if hm is not None and hm[1] in faces: lo = m
                else: hi = m
            return round((lo + hi) / 2, 3), round(h[0], 3)
        rows = []
        for a, b in WINDOWS:
            s = a
            while s <= b + 1e-9:
                x, y, nx, ny, kap = station(s)
                wt, zt = width(x, y, nx, ny, True, set(role.get("top", [])))
                wb, zb = width(x, y, nx, ny, False, set(role.get("back", [])))
                rows.append([round(s, 2), round(x, 3), round(y, 3), round(kap, 6), wt, wb, zt, zb])
                s += STEP
        out["stations"] = rows
        secs = []
        for s in PROFILE_S:
            x, y, nx, ny, kap = station(s)
            prof, u = [], 0.0
            while u <= PROF_LEN + 1e-9:
                ht, hb = ray(x + nx * u, y + ny * u, True), ray(x + nx * u, y + ny * u, False)
                prof.append([round(u, 3), round(ht[0], 3) if ht else None, ht[1] if ht else None,
                             round(hb[0], 3) if hb else None, hb[1] if hb else None])
                u += PROF_STEP
            secs.append({"s": s, "x": round(x, 3), "y": round(y, 3), "nx": round(nx, 5), "ny": round(ny, 5), "k": round(kap, 6), "profile": prof})
        out["profiles"] = secs
    elif MODE == "crease":
        scoop = set(role.get("scoop", []))
        hb = ray(3.2, 2.85, True); dome_face = hb[1] if hb else None    # the dome: the face at the bridge (15 Dec: with no
        best = None                                                      # round-over the scoop's edge on the side is long too)
        for i in range(body.edges.count):
            e = body.edges.item(i)
            fa = [idx.get(e.faces.item(k).entityToken) for k in range(e.faces.count)]
            others = [f for f in fa if f not in scoop]
            if any(f in scoop for f in fa) and others and all(f not in role.get("top", []) for f in others) \
                    and (dome_face is None or dome_face in others):
                _, a, b = e.evaluator.getParameterExtents(); _, L = e.evaluator.getLengthAtParameter(a, b)
                if best is None or L > best[1]: best = (e, L, fa)
        e, L, fa = best
        evx = e.evaluator; _, a, b = evx.getParameterExtents()
        n = int(L * 10 / 0.5)
        pts = []
        fA, fB = e.faces.item(0), e.faces.item(1)
        for k in range(n + 1):
            _, t = evx.getParameterAtLength(a, L * k / n)
            _, p = evx.getPointAtParameter(t)
            ang = None
            okA, nA = fA.evaluator.getNormalAtPoint(p); okB, nB = fB.evaluator.getNormalAtPoint(p)
            if okA and okB: ang = round(math.degrees(nA.angleTo(nB)), 3)      # the crease's bend: 0 = smooth
            pts.append([round(p.x * 10, 4), round(p.y * 10, 4), round(p.z * 10, 4), ang])
        out["crease_edge"] = {"faces": fa, "length_mm": round(L * 10, 2), "points": pts}
        sk = root.sketches.itemByName("LAYOUT_crease")
        lay = []
        for c in sk.sketchCurves:
            if c.isConstruction: continue
            ce = c.worldGeometry.evaluator; _, a, b = ce.getParameterExtents(); _, Lc = ce.getLengthAtParameter(a, b)
            m = max(2, int(Lc * 10 / 0.5))
            _, ps = ce.getPointsAtParameters([a + (b - a) * k / m for k in range(m + 1)])
            lay.append([[round(p.x * 10, 4), round(p.y * 10, 4)] for p in ps])
        out["layout_crease"] = lay
        sc = body.faces.item(role["scoop"][0])
        ns = adsk.core.NurbsSurface.cast(sc.geometry)
        out["scoop_nurbs"] = {"cpU": ns.controlPointCountU, "cpV": ns.controlPointCountV,
                              "knotsU": [round(k, 5) for k in ns.knotsU], "knotsV": [round(k, 5) for k in ns.knotsV]}
    elif MODE == "face":
        f = body.faces.item(role[FACE_ROLE][0])
        fe = f.evaluator; r = fe.parametricRange()
        u0, v0, u1, v1 = r.minPoint.x, r.minPoint.y, r.maxPoint.x, r.maxPoint.y
        prm = [adsk.core.Point2D.create(u0 + (u1 - u0) * i / (NUV[0] - 1), v0 + (v1 - v0) * j / (NUV[1] - 1))
               for i in range(NUV[0]) for j in range(NUV[1])]
        _, pts = fe.getPointsAtParameters(prm)
        _, dirs, kmax, kmin = fe.getCurvatures(prm)
        _, nrms = fe.getNormalsAtParameters(prm)
        rows = []
        for k, q in enumerate(prm):
            p, d1, n = pts[k], dirs[k], nrms[k]
            d2 = n.crossProduct(d1)
            def kn(ux, uy):
                t = V(ux, uy, 0); tn = n.copy(); tn.scaleBy(t.dotProduct(n)); t.subtract(tn); t.normalize()
                c1, c2 = t.dotProduct(d1), t.dotProduct(d2)
                return round((kmax[k] * c1 * c1 + kmin[k] * c2 * c2) / 10.0, 6)
            rows.append([round(p.x * 10, 4), round(p.y * 10, 4), round(p.z * 10, 4), kn(1, 0), kn(0, 1),
                         round(kmax[k] / 10, 6), round(kmin[k] / 10, 6), 1 if fe.isParameterOnFace(q) else 0])
        g = adsk.core.NurbsSurface.cast(f.geometry)
        out.update(face=role[FACE_ROLE][0], nuv=NUV, prange=[u0, v0, u1, v1], rows=rows,
                   knotsU=[round(k, 6) for k in g.knotsU], knotsV=[round(k, 6) for k in g.knotsV])
    elif MODE == "xsec":
        secs = []
        for x, y, dx, dy in LINES:
            prof, u = [], -XS_HALF
            while u <= XS_HALF + 1e-9:
                h = ray(x + dx * u, y + dy * u, True)
                prof.append([round(u, 3), round(h[0], 4) if h else None, h[1] if h else None])
                u += XS_STEP
            secs.append({"x": x, "y": y, "dx": dx, "dy": dy, "profile": prof})
        out["xsecs"] = secs
    elif MODE == "radius":
        # the built round-over radius: the curvature of each fillet face across the edge (in the face's tangent plane,
        # square to the outline's direction there), sampled every RAD_STEP mm along and at RAD_ACROSS points across
        rows = []
        for rk in RADIUS_ROLES:
            for fi in role.get(rk, []):
                f = body.faces.item(fi); fe = f.evaluator; r = fe.parametricRange()
                u0, v0, u1, v1 = r.minPoint.x, r.minPoint.y, r.maxPoint.x, r.maxPoint.y
                def span(fixed_u, c):
                    prm = [adsk.core.Point2D.create(c, v0 + (v1 - v0) * k / 20) if fixed_u else adsk.core.Point2D.create(u0 + (u1 - u0) * k / 20, c) for k in range(21)]
                    _, ps = fe.getPointsAtParameters(prm); return sum(ps[k].distanceTo(ps[k + 1]) for k in range(20)) * 10
                lu, lv = span(False, (v0 + v1) / 2), span(True, (u0 + u1) / 2)
                nu, nv = (max(3, int(lu / RAD_STEP)), RAD_ACROSS) if lu >= lv else (RAD_ACROSS, max(3, int(lv / RAD_STEP)))
                prm = [adsk.core.Point2D.create(u0 + (u1 - u0) * (i + 0.5) / nu, v0 + (v1 - v0) * (j + 0.5) / nv) for i in range(nu) for j in range(nv)]
                _, pts = fe.getPointsAtParameters(prm); _, dirs, kmax, kmin = fe.getCurvatures(prm); _, nrms = fe.getNormalsAtParameters(prm)
                for k, q in enumerate(prm):
                    if not fe.isParameterOnFace(q): continue
                    p = pts[k]; _, t = ev.getParameterAtPoint(P(p.x, p.y, 0)); _, L = ev.getLengthAtParameter(t0, t); _, tg = ev.getTangent(t)
                    n = nrms[k]; d = n.crossProduct(V(tg.x, tg.y, 0))
                    if d.length < 1e-9: continue
                    d.normalize(); d1 = dirs[k]; d2 = n.crossProduct(d1); c1, c2 = d.dotProduct(d1), d.dotProduct(d2)
                    kn = abs(kmax[k] * c1 * c1 + kmin[k] * c2 * c2) / 10.0
                    kp = max(abs(kmax[k]), abs(kmin[k])) / 10.0      # the sharper principal curvature: across a rolling ball
                    rows.append([rk, fi, round(L * 10, 2), round(p.x * 10, 3), round(p.y * 10, 3), round(p.z * 10, 3), round(1 / kn, 4) if kn > 1e-6 else None,
                                 round(1 / kp, 4) if kp > 1e-6 else None])
        out.update(perimeter_mm=round(total, 2), rows=rows)
    elif MODE == "topz":
        # the top's height every GRID mm over BOX from the dome's and the scoop's own surfaces (projection, no rays:
        # rays crawl once the variable round-overs exist, 15 Dec); None on the round-overs and off the body
        hb = ray(3.2, 2.85, True); faces = [body.faces.item(i) for i in role.get("scoop", [])] + ([hb[2]] if hb else [])
        x0, x1, y0, y1 = BOX; nxs, nys = int(round((x1 - x0) / GRID)) + 1, int(round((y1 - y0) / GRID)) + 1
        z = []
        for j in range(nys):
            row = []
            for i in range(nxs):
                x, y = (x0 + i * GRID) / 10, (y0 + j * GRID) / 10; best = None
                for f in faces:
                    fe = f.evaluator; q = P(x, y, 3.5)
                    for _ in range(6):
                        ok, prm = fe.getParameterAtPoint(q)
                        if not ok: break
                        ok, q2 = fe.getPointAtParameter(prm)
                        if abs(q2.x - x) < 1e-6 and abs(q2.y - y) < 1e-6: break
                        q = P(x, y, q2.z)
                    if ok and abs(q2.x - x) < 1e-5 and abs(q2.y - y) < 1e-5 and fe.isParameterOnFace(prm):
                        best = q2.z * 10 if best is None else max(best, q2.z * 10)
                row.append(round(best, 4) if best is not None else None)
            z.append(row)
        out.update(box=BOX, grid=GRID, z=z)
    elif MODE == "grid":
        x0, x1, y0, y1 = BOX
        nxs, nys = int(round((x1 - x0) / GRID)) + 1, int(round((y1 - y0) / GRID)) + 1
        z, fid, kx, ky = [], [], [], []
        for j in range(nys):
            y = y0 + j * GRID
            rz, rf, rkx, rky = [], [], [], []
            for i in range(nxs):
                x = x0 + i * GRID
                h = ray(x, y, True)
                if h is None:
                    rz.append(None); rf.append(None); rkx.append(None); rky.append(None); continue
                rz.append(round(h[0], 4)); rf.append(h[1])
                if not CURV:
                    rkx.append(None); rky.append(None); continue
                fe = h[2].evaluator
                ok, prm = fe.getParameterAtPoint(h[3])
                ok2, dmax, cmax, cmin = fe.getCurvature(prm) if ok else (False, None, 0, 0)
                ok3, nrm = fe.getNormalAtPoint(h[3])
                if not (ok2 and ok3):
                    rkx.append(None); rky.append(None); continue
                d1 = dmax; d2 = nrm.crossProduct(d1)
                def kn(ux, uy):
                    t = V(ux, uy, 0); tn = nrm.copy(); tn.scaleBy(t.dotProduct(nrm)); t.subtract(tn); t.normalize()
                    c1, c2 = t.dotProduct(d1), t.dotProduct(d2)
                    return round((cmax * c1 * c1 + cmin * c2 * c2) / 10.0, 6)
                rkx.append(kn(1, 0)); rky.append(kn(0, 1))
            z.append(rz); fid.append(rf); kx.append(rkx); ky.append(rky)
        out.update(box=BOX, grid=GRID, z=z, face=fid, kx=kx, ky=ky)
    out["seconds"] = round(time.time() - t_start, 1)
    with open(OUT, "w") as fh: fh.write(json.dumps(out))
    print(json.dumps({k: v for k, v in out.items() if k in ("mode", "doc", "modified", "roles", "seconds", "perimeter_mm")}))
