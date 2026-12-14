"""hobby.py: the outline editor's curve, in plain Python (no numpy). Vendored 13 Dec 2026 from the sandbox run's
`template/guitarshape/core.py` (`knots`, `segments`, `_hobby_rho`) and `editor/extra.py` (`heel_arc`), so the drawing
can be regenerated, checked and copied into Fusion exactly (P7; archive/README.md says where the originals live).

The drawing is a closed ring of cubic Bezier pieces: one per pair of neighbouring editor points (the 13 landmarks plus
the editor's own extras), from mouth_bass round the body to mouth_treble, then two more for the floor arc under the
neck (mouth_treble to the apex at (tongue_apex_x, tongue_tip_y), then on to mouth_bass). Handles follow John Hobby's
rule. Design frame, mm: x = 0 on the strings, bass side -x; y = 0 at the saddle line, the neck toward -y.
Extras named `fit_*` were added only to fit Fusion's old spline (D-044) and are not editor points: they're skipped.
"""
import json, math, os

OUTLINE = os.path.expanduser("~/Documents/dev/fusion-luthier/projects/offset-fly/design/outline")
RING = ["mouth_bass", "horn_bass_inner", "horn_bass_tip", "shoulder_bass", "waist_bass", "bout_bass", "tail",
        "bout_treble", "waist_treble", "shoulder_treble", "horn_treble_tip", "cutaway_treble", "mouth_treble"]

def load(path=None):
    return json.load(open(path or os.path.join(OUTLINE, "design.json")))

def knots(design):
    """[(name, x, y, dir_out_deg, dir_in_deg, tension_out, tension_in)] in ring order, editor points only."""
    out, lm = [], design["landmarks"]
    def k(name, s):
        t = float(s.get("tension", 1.0))
        return (name, float(s["x"]), float(s["y"]), s.get("dir"), s.get("dir_in", s.get("dir")),
                t, float(s["tension_in"]) if s.get("tension_in") is not None else t)
    for name in RING:
        out.append(k(name, lm[name]))
        out += [k(e["name"], e) for e in design.get("extra", [])
                if e.get("after") == name and not e.get("name", "").startswith("fit_")]
    return out

def _wrap(a): return (a + math.pi) % (2 * math.pi) - math.pi

def _rho(a, b):
    sa, sb, ca, cb = math.sin(a), math.sin(b), math.cos(a), math.cos(b)
    num = 2 + math.sqrt(2) * (sa - sb / 16) * (sb - sa / 16) * (ca - cb)
    den = 3 * (1 + 0.5 * (math.sqrt(5) - 1) * ca + 0.5 * (3 - math.sqrt(5)) * cb)
    return num / den

def _piece(z0, d0, z1, d1, t0=1.0, t1=1.0):
    cx, cy = z1[0] - z0[0], z1[1] - z0[1]
    L, ang = math.hypot(cx, cy), math.atan2(cy, cx)
    th, ph = _wrap(d0 - ang), _wrap(ang - d1)
    r0, r1 = _rho(th, ph) / t0 * L, _rho(ph, th) / t1 * L
    return (z0, (z0[0] + r0 * math.cos(d0), z0[1] + r0 * math.sin(d0)),
            (z1[0] - r1 * math.cos(d1), z1[1] - r1 * math.sin(d1)), z1)

def ring(design):
    """The drawing as a closed list of cubic Bezier pieces [(p0, p1, p2, p3)], with the floor arc, and the name of
    the point each piece starts from."""
    ks = knots(design); n = len(ks)
    P = [(k[1], k[2]) for k in ks]
    dout, din = [], []
    for i, k in enumerate(ks):
        if k[3] is not None: d = math.radians(k[3])
        elif i == 0: d = math.atan2(P[1][1] - P[0][1], P[1][0] - P[0][0])
        elif i == n - 1: d = math.atan2(P[i][1] - P[i - 1][1], P[i][0] - P[i - 1][0])
        else: d = math.atan2(P[i + 1][1] - P[i - 1][1], P[i + 1][0] - P[i - 1][0])
        dout.append(d); din.append(math.radians(k[4]) if k[4] is not None else d)
    segs, names = [], []
    for i in range(n - 1):
        segs.append(_piece(P[i], dout[i], P[i + 1], din[i + 1], ks[i][5], ks[i + 1][6])); names.append(ks[i][0])
    neck = design.get("hardware", {}).get("neck", {})
    apex = (float(neck.get("tongue_apex_x", 0.0)), float(neck["tongue_tip_y"]))
    segs.append(_piece(P[-1], din[-1], apex, math.pi)); names.append(ks[-1][0])
    segs.append(_piece(apex, math.pi, P[0], dout[0])); names.append("floor_apex")
    return segs, names

def point(s, t):
    u = 1 - t
    return (u**3 * s[0][0] + 3 * u * u * t * s[1][0] + 3 * u * t * t * s[2][0] + t**3 * s[3][0],
            u**3 * s[0][1] + 3 * u * u * t * s[1][1] + 3 * u * t * t * s[2][1] + t**3 * s[3][1])

def curvature(s, t):
    """Signed curvature (1/mm) of a Bezier piece at t, exact. Positive turns toward +angle in the design frame."""
    u = 1 - t
    dx = 3 * (u * u * (s[1][0] - s[0][0]) + 2 * u * t * (s[2][0] - s[1][0]) + t * t * (s[3][0] - s[2][0]))
    dy = 3 * (u * u * (s[1][1] - s[0][1]) + 2 * u * t * (s[2][1] - s[1][1]) + t * t * (s[3][1] - s[2][1]))
    ddx = 6 * (u * (s[2][0] - 2 * s[1][0] + s[0][0]) + t * (s[3][0] - 2 * s[2][0] + s[1][0]))
    ddy = 6 * (u * (s[2][1] - 2 * s[1][1] + s[0][1]) + t * (s[3][1] - 2 * s[2][1] + s[1][1]))
    sp = math.hypot(dx, dy)
    return (dx * ddy - dy * ddx) / sp**3 if sp else 0.0

def sample(segs, per_piece=400):
    """[(x, y, curvature, piece index)] along the ring."""
    return [(*point(s, j / per_piece), curvature(s, j / per_piece), i)
            for i, s in enumerate(segs) for j in range(per_piece)]

def outward_sign(segs):
    """+1 if positive curvature bulges outward (convex) on this ring, else -1."""
    P = [point(s, j / 20) for s in segs for j in range(20)]
    area = sum(P[i][0] * P[(i + 1) % len(P)][1] - P[(i + 1) % len(P)][0] * P[i][1] for i in range(len(P)))
    return 1 if area > 0 else -1

def audit(design, straight_r=3000.0, tight_r=30.0):
    """Bends (where the edge changes bending direction) and tight spots (curvature peaks under tight_r), exact."""
    segs, names = ring(design)
    S = sample(segs); n = len(S); conv = outward_sign(segs)
    sg = [(i, 1 if S[i][2] > 0 else -1) for i in range(n) if abs(S[i][2]) > 1 / straight_r]
    bends = [(round(S[sg[j][0]][0], 2), round(S[sg[j][0]][1], 2), names[S[sg[j][0]][3]])
             for j in range(len(sg)) if sg[j][1] != sg[j - 1][1]]
    tight = []
    for i in range(n):
        k = abs(S[i][2])
        if k > 1 / tight_r and k >= abs(S[i - 1][2]) and k > abs(S[(i + 1) % n][2]):
            tight.append({"r_mm": round(1 / k, 2), "kind": "outside corner" if S[i][2] * conv > 0 else "inside curve",
                          "at": (round(S[i][0], 2), round(S[i][1], 2)), "piece_from": names[S[i][3]]})
    return {"pieces": len(segs), "bends": bends, "tight": sorted(tight, key=lambda d: d["r_mm"])}

def nurbs(design):
    """The drawing as one cubic NURBS curve, exactly (each Bezier piece is a span; knots tripled at the joins), in the
    Fusion frame (X = x, Y = -y), mm, plus the named points: the editor's points, the floor apex and `on_outline`."""
    segs, names = ring(design)
    cps = [s[i] for s in segs for i in range(3)] + [segs[-1][3]]
    n = len(segs)
    knots = [0.0] * 4 + [float(k) for k in range(1, n) for _ in range(3)] + [float(n)] * 4
    fus = lambda p: [round(p[0], 6), round(-p[1], 6)]
    named = {k[0]: fus((k[1], k[2])) for k in knots_of(design)}
    named["floor_apex"] = fus(segs[-1][0])
    for e in design.get("on_outline", []): named[e["name"]] = fus((e["x"], e["y"]))
    return {"about": "LAYOUT_outline as an exact cubic NURBS (D-104), Fusion frame, mm. Written by tools/outline/hobby.py "
                     "from design.json; read by fusion/scripts/s04_layout.py and s04_outline_sync.py.",
            "degree": 3, "knots": knots, "points_mm": [fus(p) for p in cps], "named_mm": named}

def knots_of(design): return knots(design)

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "nurbs":
        src = sys.argv[2] if len(sys.argv) > 2 else None
        dst = sys.argv[3] if len(sys.argv) > 3 else os.path.join(OUTLINE, "outline-nurbs.json")
        nb = nurbs(load(src)); json.dump(nb, open(dst, "w"), indent=1)
        print(dst, len(nb["points_mm"]), "control points,", len(nb["knots"]), "knots")
    else:
        a = audit(load())
        print(len(a["bends"]), "bends:", a["bends"])
        for t in a["tight"]: print(t)
