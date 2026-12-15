"""roundover_sections.py (runs outside Fusion): what standard round-over bits would do on the body's own edges, at true scale.

Added 14 Dec 2026 for D-119 (round-overs follow trade practice, the Stratocaster as the reference), ahead of S9 (back) and
S10 (top). Three sheets in <project>/fusion/shots/, PNG and SVG:
  2026-12-14_roundover_plan      the plan with the section spots and the tight outside corners, the outline coloured by
                                 what a 1/2" round-over does there, a spot-by-size table and a plain-words summary;
  2026-12-14_roundover_sections  a cross-section at each spot, square to the outline, 1/4", 3/8" and 1/2" on the top and
                                 back edges (the horn tips also 1/8" and 3/16");
  2026-12-14_roundover_tips      plan zooms at the tight outside corners: where each size's rounding starts on the top,
                                 where it pinches into a ridge, and the tip's height along the horn's centre line.

Geometry: the measured body from Fusion (read-only rays, tools/edges/edge_probe.py), kept in DATA. Rerun the probe with
  .venv/bin/python roundover_sections.py --probe     (Fusion open on the design; creates, edits and saves nothing)
and draw again without it. The round-over is drawn as Fusion would model it (S9, S10): a circle of the bit's radius that
runs smoothly into the side and into the top. On our tops, which fall toward the edge, it meets the top a little short of
a full radius in ("in on top"); the back is flat, so there it reaches a full radius in and up. Round a corner, the
rounding at each point depends on its distance from the side, so where the reach in is more than an outside corner's own
radius (seen from above), the roundings from the two sides meet in a sharp ridge: the pinch (Fusion's fillet fails there).
Python: ~/Documents/ci-sandbox/shape-tooling/.venv (numpy, shapely, matplotlib)."""
import json, math, os, sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import shapely
from shapely.geometry import Polygon, LineString, Point

CORE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))      # plugins/fusion-luthier
REPO = os.path.dirname(os.path.dirname(CORE))
PROJECT = os.path.join(REPO, "projects", "offset-fly")
DATA = os.path.join(PROJECT, "fusion", "state", "versions", "M06", "offset-fly_M06_2026-12-14_edge_profiles.json")
CREASE = os.path.join(PROJECT, "design", "dome", "crease_L10.json")             # D-117's crease line (design frame)
LAYOUT = os.path.join(PROJECT, "fusion", "state", "layout_now.json")            # the neck pocket, for the plan
SHOTS = os.path.join(PROJECT, "fusion", "shots")
STEM = "2026-12-14_roundover"
LABEL = "offset-fly M06 (Fusion v10), outline D-107 · 14 Dec 2026"
NOT_MODELLED = "Not modelled yet: the round-overs themselves, the routes and the neck pocket. Sides square, top and back."

IN = 25.4
SIZES = [('1/8"', IN / 8), ('3/16"', IN * 3 / 16), ('1/4"', IN / 4), ('3/8"', IN * 3 / 8), ('1/2"', IN / 2)]
MAIN = SIZES[2:]
MM = {'1/8"': "3.2", '3/16"': "4.8", '1/4"': "6.35", '3/8"': "9.5", '1/2"': "12.7"}                                    # what the brief compares everywhere; the tips get all five
COL = {'1/8"': "#7b4fc9", '3/16"': "#139a8e", '1/4"': "#1f6fd1", '3/8"': "#e08600", '1/2"': "#cc2222"}
SIDE_TIGHT = 5.0      # mm of straight side below which a size is "tight" [judgement: a bearing wants a few mm to ride on]
CORNER_TIGHT = 0.8    # reach-in over corner radius above which a corner "nearly pinches" [judgement]
CREASE_MARGIN = 2.0   # mm: a reach this close to the crease is "tight" [judgement]

# Spots on the M06 outline, by arc length (mm round the outline from the neck pocket's bass corner, as edge_probe.py measures).
SPOTS = [  # number, arc length, name on the sheet, short name, kind
    (1, 170.4, "Bass horn tip", "bass horn tip", "tip"),
    (2, 1216.8, "Treble horn tip", "treble horn tip", "tip"),
    (3, 1365.0, "Treble cutaway (its deepest point)", "treble cutaway", ""),
    (4, 339.0, "Bass waist, where the crease and scoop meet the edge", "bass waist", "crease"),
    (5, 507.0, "Lower bass bout", "lower bass bout", ""),
    (6, 777.0, "Tail", "tail", ""),
    (7, 927.0, "Lower treble bout", "lower treble bout", ""),
    (8, 6.0, "Top edge beside the neck pocket (bass side)", "neck pocket", ""),
    (9, 266.6, "Bass horn's outer corner", "bass horn's outer corner", "corner"),
]
ZOOMS = [1, 2, 9]
CORNER_WINDOWS = [[110, 140], [150, 190], [255, 285], [1205, 1232], [1238, 1265], [1425, 1455]]
TIGHT_CORNER_R = 13.0  # mark outside corners tighter than this on the plan


# ---------------------------------------------------------------- probing (Fusion, read-only)
def probe():
    sys.path.insert(0, os.path.join(CORE, "fusion", "lib"))
    import fusion_mcp
    src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "edge_probe.py")).read()

    def go(extra):
        txt = fusion_mcp.run_script(src + "\n" + extra + "\n", read_only=True)
        return json.loads(json.loads(txt)["message"])
    per = go('MODE = "perimeter"')
    ring = go('MODE = "ring"')
    cur = go('MODE = "curvature"\nWINDOWS = %r' % CORNER_WINDOWS)
    sec = go('MODE = "sections"\nSPOTS = %r' % [s for _, s, *_ in SPOTS])
    out = {"doc": per["doc"], "version": per["version"], "modified": per["modified"], "perimeter_mm": per["perimeter_mm"],
           "insets": per["insets"], "stations": per["stations"], "ring": ring["ring"], "sections": sec["sections"],
           "corners": cur["windows"], "probed": __import__("datetime").date.today().isoformat()}
    json.dump(out, open(DATA, "w"))
    print("probed", out["doc"], "modified" if out["modified"] else "unmodified", "->", DATA)


# ---------------------------------------------------------------- geometry
def clean(us, zs):
    """Top profile on a 0.05 mm grid from the edge in. The first millimetre is replaced by the straight line through
    the 1-3 mm samples, so small nicks at the very edge don't steer the result. Returns U, Z, edge height, top angle."""
    us, zs = np.array([u for u, z in zip(us, zs) if z is not None], float), np.array([z for z in zs if z is not None], float)
    U = np.arange(0.0, us.max() + 1e-9, 0.05)
    Z = np.interp(U, us, zs)
    m = (us >= 1.0) & (us <= 3.0)
    a, b = np.polyfit(us[m], zs[m], 1)
    Z[U < 1.0] = a * U[U < 1.0] + b
    return U, Z, float(b), math.degrees(math.atan(a))


def top_round(U, Z, r):
    """The quarter circle of radius r on the side, raised until it touches the top: side point height, reach in on top."""
    m = U <= 2 * r
    c = Z[m] - np.sqrt(np.clip(r * r - (U[m] - r) ** 2, 0, None))
    i = int(np.argmin(c))
    return float(c[i]), float(U[m][i])


def zcut_top(d, zc, r, u):
    """Height of the rounded top at distance d from the side: the circle up to where it meets the top (u), else untouched."""
    return np.where(d <= u, zc + np.sqrt(np.clip(r * r - (r - d) ** 2, 0, None)), np.inf)


def zcut_back(d, r):
    return np.where(d < r, r - np.sqrt(np.clip(r * r - (r - d) ** 2, 0, None)), 0.0)


def judge(res, r, R=None, dcrease=None):
    """fits / tight / fails, with the reasons in plain words."""
    st, why = 0, []
    if res["straight"] <= 0:
        st, why = 2, why + ["the top and back round-overs meet"]
    elif res["straight"] < SIDE_TIGHT:
        st, why = max(st, 1), why + ["only %.1f mm straight side" % res["straight"]]
    if R is not None:
        reach = max(res["u"], r)
        if reach > R:
            st, why = 2, why + ["pinches the %.1f mm corner" % R]
        elif reach > CORNER_TIGHT * R:
            st, why = max(st, 1), why + ["nearly pinches the %.1f mm corner" % R]
    if dcrease is not None:
        if res["u"] >= dcrease:
            st, why = 2, why + ["reaches the crease"]
        elif res["u"] > dcrease - CREASE_MARGIN:
            st, why = max(st, 1), why + ["within %.0f mm of the crease" % CREASE_MARGIN]
    return ["fits", "tight", "fails"][st], why


def analyse():
    D = json.load(open(DATA))
    ring = np.array(D["ring"])
    poly = Polygon(ring)
    edge = LineString(np.vstack([ring, ring[:1]]))
    crease = np.array(json.load(open(CREASE))["crease"]) * [1, -1]          # design frame -> Fusion frame
    cl = LineString(crease)
    st = D["stations"]
    S = np.array([r[0] for r in st])
    corners = [c for c in D["corners"] if c[3] is not None]

    # every station, the three main sizes
    stations = []
    for row in st:
        s, x, y, nx, ny, k, zs = row
        U, Z, H0, th = clean(D["insets"], zs)
        res = {}
        for name, r in MAIN:
            zc, u = top_round(U, Z, r)
            res[name] = {"zc": zc, "u": u, "down": H0 - zc, "straight": zc - r}
        stations.append({"s": s, "x": x, "y": y, "n": (nx, ny), "R": (1 / k if k > 1e-6 else None), "H0": H0, "th": th,
                         "res": res, "z01": zs[0]})
    for c in corners:                                   # exact corner radii onto their nearest stations
        i = int(np.argmin(np.abs(S - c[0])))
        stations[i]["R"] = min(c[3], stations[i]["R"] or 1e9)
    for sta in stations:
        for name, r in MAIN:
            sta["res"][name]["status"], sta["res"][name]["why"] = judge(sta["res"][name], r, sta["R"] if sta["R"] and sta["R"] < 60 else None)

    # nicks at the very edge (the top dips within the first millimetre or two)
    nicks = []
    for row, sta in zip(st, stations):
        if row[6][0] is not None and sta["H0"] - row[6][0] > 0.3:
            nicks.append((sta["s"], round(sta["H0"] - row[6][0], 2), sta["x"], sta["y"]))

    # how much of the crease each size eats where it runs out to the edge
    pts = [cl.interpolate(t) for t in np.arange(0, cl.length, 0.25)]
    P = np.array([[p.x, p.y] for p in pts])
    dists = shapely.distance(shapely.points(P), edge)
    near = [int(np.argmin((S * 0) + np.hypot(np.array([q["x"] for q in stations]) - p[0],
                                              np.array([q["y"] for q in stations]) - p[1]))) for p in P]
    eaten = {}
    for name, r in SIZES:
        L = 0.0
        for j, (dd, i) in enumerate(zip(dists, near)):
            u = stations[i]["res"][name]["u"] if name in stations[i]["res"] else None
            if u is None:   # small sizes: reach-in from the nearest station's own profile
                U, Z, H0, th = clean(D["insets"], st[i][6]); u = top_round(U, Z, r)[1]
            if dd >= u: break
            L = j * 0.25
        eaten[name] = L

    # the spots, densely
    spots = []
    for (num, s, title, short, kind), sec in zip(SPOTS, D["sections"]):
        prof = sec["profile"]
        U, Z, H0, th = clean([p[0] for p in prof], [p[1] for p in prof])
        x, y, nx, ny = sec["x"], sec["y"], sec["nx"], sec["ny"]
        R = 1 / sec["k"] if sec["k"] > 1e-6 else None
        for c in corners:
            if abs(c[0] - s) < 1.0: R = c[3]
        convex_R = R if (R and R < 60) else None
        d = shapely.distance(shapely.points(np.c_[x + nx * U, y + ny * U]), edge)      # distance from the side
        dcrease = None
        if kind == "crease":
            it = LineString([(x, y), (x + nx * 45, y + ny * 45)]).intersection(cl)
            if not it.is_empty:
                dcrease = math.hypot(it.x - x, it.y - y) if it.geom_type == "Point" else None
        res = {}
        for name, r in (SIZES if kind in ("tip", "corner") else MAIN):
            zc, u = top_round(U, Z, r)
            rr = {"zc": zc, "u": u, "down": H0 - zc, "straight": zc - r, "r": r}
            rr["status"], rr["why"] = judge(rr, r, convex_R, dcrease)
            res[name] = rr
        spots.append({"num": num, "s": s, "title": title, "short": short, "kind": kind, "x": x, "y": y, "n": (nx, ny),
                      "R": R, "convex_R": convex_R, "U": U, "Z": Z, "H0": H0, "th": th, "d": d, "dcrease": dcrease, "res": res})
    return {"D": D, "ring": ring, "poly": poly, "edge": edge, "crease": crease, "stations": stations, "corners": corners,
            "nicks": nicks, "eaten": eaten, "spots": spots}


# ---------------------------------------------------------------- drawing helpers
class Sheet:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.fig = plt.figure(figsize=(w / IN, h / IN))

    def ax(self, left, top, scale, x0, x1, y0, y1):
        """An axes at (left, top) mm on the sheet, drawing data mm at `scale` sheet-mm per mm, equal in both directions."""
        w, h = (x1 - x0) * scale, (y1 - y0) * scale
        a = self.fig.add_axes([left / self.w, 1 - (top + h) / self.h, w / self.w, h / self.h])
        a.set_xlim(x0, x1); a.set_ylim(y0, y1); a.axis("off")
        return a

    def text(self, x, y, s, size=8, **kw):
        self.fig.text(x / self.w, 1 - y / self.h, s, fontsize=size, va="top", ha=kw.pop("ha", "left"), **kw)

    def para(self, x, y, s, size=8, width=None, gap=1.25, **kw):
        """Wrapped text; returns the y below it."""
        import textwrap
        width = width or (self.w - x - 8)
        for ln in textwrap.wrap(s, max(20, int(width / (size * 0.3528 * 0.54)))):
            self.text(x, y, ln, size, **kw); y += size * 0.3528 * gap + 0.3
        return y

    def save(self, stem):
        for ext in ("png", "svg"):
            self.fig.savefig(os.path.join(SHOTS, stem + "." + ext), dpi=150, facecolor="white")
        plt.close(self.fig)
        print("wrote", os.path.join(SHOTS, stem + ".png"), "and .svg")


def scale_bar(ax, x, y, length, label):
    ax.plot([x, x + length], [y, y], color="k", lw=1.5, solid_capstyle="butt")
    for t in (x, x + length):
        ax.plot([t, t], [y - length * 0.04, y + length * 0.04], color="k", lw=1)
    ax.text(x + length / 2, y + length * 0.07, label, ha="center", va="bottom", fontsize=7)


WOOD, WOOD_EDGE = "#f1e3c8", "#8a6a3a"
STATUS_COL = {"fits": "#2e8b57", "tight": "#e0a000", "fails": "#cc2222"}


def fmt(x):
    return "%.1f" % x


# ---------------------------------------------------------------- sheet 1: plan, table, summary
def summary_text(A):
    st = A["stations"]
    names = [(sp["s"], sp["short"]) for sp in A["spots"]]
    per = A["D"]["perimeter_mm"]

    def where(s):
        return min(names, key=lambda t: min(abs(t[0] - s), per - abs(t[0] - s)))[1]

    def runs(flags):
        """Contiguous stretches of stations where flags is true, as named places."""
        n, out, i = len(flags), [], 0
        if all(flags): return ["all round"]
        start = next(j for j in range(n) if not flags[j])          # begin outside a stretch, so none wraps
        idx = [(start + j) % n for j in range(n)]
        cur = []
        for j in idx + [idx[0]]:
            if flags[j]: cur.append(j)
            elif cur:
                a, b = where(st[cur[0]]["s"]), where(st[cur[-1]]["s"])
                out.append(a if a == b else "from the %s to the %s" % (a, b)); cur = []
        return list(dict.fromkeys(out))

    def phrase(items):
        at = [t for t in items if not t.startswith("from ")]
        fr = [t for t in items if t.startswith("from ")]
        parts = (["at the " + (", ".join(at[:-1]) + " and " + at[-1] if len(at) > 1 else at[0])] if at else []) + fr
        return ", and ".join(parts)

    lines = []
    for name, r in MAIN:
        sides = [q["res"][name]["straight"] for q in st]
        smin = min(sides)
        fails = runs([q["res"][name]["status"] == "fails" for q in st])
        tight = [t for t in runs([q["res"][name]["status"] == "tight" for q in st]) if t not in fails]
        part = "%s (%s mm) leaves at least %.1f mm of straight side" % (name, MM[name], smin)
        if not fails and not tight:
            part += " and fits everywhere"
        if tight:
            part += "; tight " + phrase(tight)
        if fails:
            part += "; fails " + phrase(fails)
        lines.append(part + ".")
    return lines


def sheet_plan(A):
    sh = Sheet(420, 297)
    sh.text(12, 8, "Round-overs on our edges: where the spots are, and what a 1/2\" (Strat) round-over does all round", 13, weight="bold")
    sh.para(12, 14, LABEL + ".  Seen from above, neck up, bass on the left.  " + NOT_MODELLED + "  Round-overs measured "
            "as Fusion would model them, smooth into the top and the side.", 8)
    ring, k = A["ring"], 0.5
    x0, x1, y0, y1 = ring[:, 0].min() - 25, ring[:, 0].max() + 25, ring[:, 1].min() - 18, ring[:, 1].max() + 15
    ax = sh.ax(12, 26, k, x0, x1, y0, y1)
    ax.fill(ring[:, 0], ring[:, 1], color=WOOD, zorder=0)
    st = A["stations"]
    for a, b in zip(st, st[1:] + st[:1]):
        ax.plot([a["x"], b["x"]], [a["y"], b["y"]], color=STATUS_COL[a["res"]['1/2"']["status"]], lw=3.2,
                solid_capstyle="round", zorder=2)
    ax.plot(np.r_[ring[:, 0], ring[0, 0]], np.r_[ring[:, 1], ring[0, 1]], color="k", lw=0.5, zorder=3)
    c = A["crease"]
    ax.plot(c[:, 0], c[:, 1], color="#555", lw=0.9, ls=(0, (4, 2)), zorder=3)
    ax.text(c[len(c) // 3, 0] + 6, c[len(c) // 3, 1], "crease (D-117)", fontsize=6.5, color="#444", va="center")
    try:
        lay = json.load(open(LAYOUT))["LAYOUT_neck_joint"]["curves"]
        for cv in lay:
            if not cv["construction"] and cv["type"] != "SketchFixedSpline":
                p = np.array(cv["pts"]); ax.plot(p[:, 0], p[:, 1], color="#777", lw=0.7, ls=":", zorder=3)
        ax.text(0, 205, "neck\npocket\n(not cut)", fontsize=6, ha="center", va="center", color="#666")
    except Exception:
        pass
    for sp in A["spots"]:
        nx, ny = sp["n"]
        ax.add_patch(plt.Circle((sp["x"], sp["y"]), 9, fill=False, color="k", lw=1.0, zorder=4))
        lx, ly = sp["x"] - nx * 21, sp["y"] - ny * 21
        ax.text(lx, ly, str(sp["num"]), fontsize=10, weight="bold", ha="center", va="center", zorder=5,
                bbox=dict(boxstyle="circle,pad=0.2", fc="white", ec="k", lw=0.8))
        if sp["convex_R"] and sp["convex_R"] < TIGHT_CORNER_R:      # its corner radius goes above the number
            ax.text(lx, ly + 10, "%.1f mm corner" % sp["convex_R"], fontsize=6.5, ha="center", va="bottom", zorder=6,
                    weight="bold" if sp["convex_R"] < 7 else "normal")
    for cr in A["corners"]:
        s, x, y, R, nx, ny = cr
        if R < TIGHT_CORNER_R:
            ax.plot([x], [y], marker="^", ms=7, color="#cc2222" if R < 7 else "#e08600", mec="k", mew=0.5, zorder=6)
            if not any(abs(sp["s"] - s) < 1.0 for sp in A["spots"]):
                ax.text(x + nx * 12, y + ny * 12, "%.1f mm\ncorner" % R, fontsize=6.5, ha="center", va="center", zorder=6)
    scale_bar(ax, x0 + 8, y0 + 6, 100, "100 mm (drawn at half size)")

    # legend for the outline colour
    lx = 12; ly = 26 + (y1 - y0) * k + 3
    sh.text(lx, ly, "Outline colour = what a 1/2\" round-over (top and back) does there:", 7.5)
    for i, (st_, label) in enumerate([("fits", "fits"), ("tight", "tight"), ("fails", "fails (round-overs meet, a corner pinches, or the crease is reached)")]):
        sh.fig.add_artist(matplotlib.patches.Rectangle(((lx + 2 + i * 34) / sh.w, 1 - (ly + 7) / sh.h), 6 / sh.w, 2.2 / sh.h,
                                                       color=STATUS_COL[st_], transform=sh.fig.transFigure))
        sh.text(lx + 10 + i * 34, ly + 4.6, label, 7)
    sh.text(lx, ly + 10, "Triangles: the tightest outside corners seen from above (red: 6.5 mm, sized so a 1/4\" bit can follow, D-106).", 7)

    # table
    tx, ty = 206, 28
    sh.text(tx, ty, "Each spot, each size on both edges (top and back the same size)", 10, weight="bold")
    sh.para(tx, ty + 5, "Cell: verdict, then the straight side left between the two round-overs (mm).  Edge = the top edge's "
            "height above the back; angle = where the top meets the side (90° is square).", 6.8)
    cols = [tx, tx + 50, tx + 66, tx + 81, tx + 117, tx + 153]
    hy = ty + 12
    for cx, h in zip(cols, ["Spot", "Edge", "Angle", '1/4" (6.35)', '3/8" (9.5)', '1/2" (12.7, Strat)']):
        sh.text(cx, hy, h, 7.5, weight="bold")
    for i, sp in enumerate(A["spots"]):
        y = hy + 6 + i * 9.2
        sh.text(cols[0], y, "%d  %s" % (sp["num"], sp["short"].replace("bass horn's outer corner", "bass horn outer corner")), 7.5)
        sh.text(cols[1], y, "%.1f mm" % sp["H0"], 7.5)
        sh.text(cols[2], y, "%.0f°" % (90 + sp["th"]), 7.5)
        for cx, (name, r) in zip(cols[3:], MAIN):
            v = sp["res"][name]
            sh.fig.add_artist(matplotlib.patches.Rectangle(((cx - 1) / sh.w, 1 - (y + 6.6) / sh.h), 35 / sh.w, 8.2 / sh.h,
                              color=STATUS_COL[v["status"]], alpha=0.22, transform=sh.fig.transFigure, lw=0))
            sh.text(cx, y, "%s · %s" % (v["status"], fmt(v["straight"])), 7.5, weight="bold" if v["status"] != "fits" else "normal")
            if v["why"]:
                sh.text(cx, y + 3.4, "; ".join(v["why"]).replace(" round-overs", ""), 5.3)
    y = hy + 6 + len(A["spots"]) * 9.2 + 2
    for sp in [sp for sp in A["spots"] if sp["kind"] in ("tip", "corner")]:
        first = next((n for n, r in SIZES if max(sp["res"][n]["u"], r) > sp["convex_R"]), "none of these sizes")
        y = sh.para(tx, y, "%s (%.1f mm corner): pinching starts at %s; %s keep the corner." % (sp["title"], sp["convex_R"], first,
                    ", ".join(n for n, r in SIZES if max(sp["res"][n]["u"], r) <= sp["convex_R"])), 7.2) + 0.8
    e = A["eaten"]
    y = sh.para(tx, y, "Crease (D-117): it reaches the edge on the bass arm at a slant (above spot 4), so every size rounds off "
                "its last stretch there, measured along the crease: 1/8\" and 3/16\" about %.0f mm, 1/4\" %.0f mm, 3/8\" %.0f mm, "
                "1/2\" %.0f mm." % (e['1/8"'], e['1/4"'], e['3/8"'], e['1/2"']), 7.2) + 0.8
    if A["nicks"]:
        dmax = max(n[1] for n in A["nicks"])
        y = sh.para(tx, y, "Small nicks: on the bass arm just above spot 4, where the crease reaches the edge, the top dips up to "
                    "%.1f mm within 2 mm of the edge (%d of the probe spots). A round-over of 1/4\" or more cuts them away."
                    % (dmax, len(A["nicks"])), 7.2) + 0.8
    y = sh.para(tx, y + 0.5, "Lines I drew (judgement): tight = under %.0f mm of straight side, a reach within %.0f mm of the crease, "
                "or a reach over %d%% of a corner's radius." % (SIDE_TIGHT, CREASE_MARGIN, CORNER_TIGHT * 100), 6.5, color="#444")
    y += 4
    sh.text(tx, y, "In plain words", 10, weight="bold")
    y += 5.5
    for para in summary_text(A) + [SUMMARY_TAIL]:
        y = sh.para(tx, y, para, 7.5) + 1.2
    sh.save(STEM + "_plan")


SUMMARY_TAIL = ("Why the sizes behave this way: our top falls toward the edge, so a round-over meets it a little short of a "
                "full radius in, except at the bass waist, where the scoop meets the side at a steep slope and the "
                "rounding stays small. The back is flat, so there each size reaches its full radius in and up. "
                "Everything turns on two things: the 6.5 mm horn corners (anything that reaches further in than 6.5 mm pinches "
                "them into a ridge) and the low bass-side edge, about 25 mm high from just below the waist to the lower bass "
                "bout, where two 1/2\" round-overs (25.4 mm between them) leave almost no straight side. A Strat body is a flat "
                "slab about 44 mm thick, so most of its edge is full height, which is why 1/2\" works there.")


# ---------------------------------------------------------------- sheet 2: sections
def draw_section(ax, sp, sizes):
    U, Z, d = sp["U"], sp["Z"], sp["d"]
    ax.fill(np.r_[0, 0, U, U[-1]], np.r_[0, sp["H0"], Z, 0], color=WOOD, lw=0, zorder=0)
    ax.plot(np.r_[U[-1], 0, 0, U], np.r_[0, 0, sp["H0"], Z], color=WOOD_EDGE, lw=0.9, zorder=1)
    for name, r in sizes:
        v, c = sp["res"][name], COL[name]
        Ht = np.minimum(Z, zcut_top(d, v["zc"], r, v["u"]))
        ax.plot(U, np.where(Ht < Z - 1e-3, Ht, np.nan), color=c, lw=1.3, zorder=3)
        ax.plot([0, 0], [v["zc"], Ht[0]], color=c, lw=1.3, zorder=3)
        ax.plot([0], [v["zc"]], marker="_", ms=6, color=c, zorder=4)
        ax.plot([v["u"]], [np.interp(v["u"], U, Z)], marker="o", ms=2.6, color=c, zorder=4)
        Hb = zcut_back(d, r)
        ax.plot(U, np.where(Hb > 1e-3, Hb, np.nan), color=c, lw=1.3, zorder=3)
    if sp["dcrease"]:
        zc = np.interp(sp["dcrease"], U, Z)
        ax.annotate("crease", (sp["dcrease"], zc), (sp["dcrease"] + 4, zc + 5), fontsize=6.5,
                    arrowprops=dict(arrowstyle="-", lw=0.6, color="#333"))
    ax.text(-1, sp["H0"], "%.1f" % sp["H0"], fontsize=6.5, ha="right", va="center")
    ax.text(-1, 0, "0", fontsize=6.5, ha="right", va="center")
    ax.text(0.5, -1.2, "side", fontsize=6, va="top", color="#555")
    ax.text(U[-1] - 0.5, 0.8, "back (flat)", fontsize=6, ha="right", va="bottom", color="#555")


def legend(sh, y):
    lx = 8
    for name, r in SIZES:
        sh.fig.add_artist(matplotlib.lines.Line2D([lx / sh.w, (lx + 7) / sh.w], [1 - (y + 1.5) / sh.h] * 2, color=COL[name], lw=2,
                                                  transform=sh.fig.transFigure))
        sh.text(lx + 8.5, y, "%s (%s mm)" % (name, MM[name]), 7.5); lx += 34


def sheet_sections(A):
    k, cw, x0, x1, z0, z1 = 2.0, 112, -5.0, 45.0, -3.0, 46.0
    rows = 3
    dh, th = (z1 - z0) * k, 44
    sh = Sheet(3 * cw + 12, 34 + rows * (dh + th + 6) + 10)
    sh.text(8, 7, "Round-overs on our edges: a cross-section at each spot, square to the outline", 13, weight="bold")
    y = sh.para(8, 13, LABEL + ".  Drawn at twice life size, equal across and up (bar = 10 mm).  Wood in tan, outside on the "
                "left, back at the bottom.  Coloured: each size on the top edge and on the back edge, as Fusion would model it "
                "(smooth into the top and the side).  Dot = where the rounding starts on the top; tick on the side = where the "
                "top rounding starts down the side.  " + NOT_MODELLED + "  The horn tips also show 1/8\" and 3/16\".", 7.2)
    legend(sh, y + 0.5)
    for i, sp in enumerate(A["spots"]):
        col, row = i % 3, i // 3
        left, top = 8 + col * cw, 34 + row * (dh + th + 6)
        ax = sh.ax(left, top + 7, k, x0, x1, z0, z1)
        sizes = SIZES if sp["kind"] == "tip" else MAIN
        draw_section(ax, sp, sizes)
        if i == 0:
            scale_bar(ax, 22, 3, 10, "10 mm")
        if sp["kind"] == "tip" and sp["U"][-1] < x1:
            ax.text(sp["U"][-1] - 0.5, sp["H0"] + 2.5, "far side of the horn", fontsize=6, ha="right", color="#555")
        sh.text(left, top, "%d  %s" % (sp["num"], sp["title"]), 8.5, weight="bold")
        ty = top + 7 + dh + 1
        sh.text(left, ty, "Edge %.1f mm high; top meets side at %.0f° (the top falls %.0f° toward the edge)." %
                (sp["H0"], 90 + sp["th"], sp["th"]), 6.5)
        ty += 3.3
        if sp["convex_R"]:
            sh.text(left, ty, "Outside corner seen from above: %.1f mm radius." % sp["convex_R"], 6.5); ty += 3.3
        elif sp["R"] and sp["R"] < 0 and abs(sp["R"]) < 60:
            sh.text(left, ty, "Inside curve seen from above: %.0f mm radius." % abs(sp["R"]), 6.5); ty += 3.3
        if sp["dcrease"]:
            sh.text(left, ty, "The crease is %.1f mm in from the edge on this section." % sp["dcrease"], 6.5); ty += 3.3
        sh.text(left, ty + 0.5, "size      in on top  down side  straight side", 6.3, family="monospace", color="#444")
        for j, (name, r) in enumerate(sizes):
            v = sp["res"][name]
            line = "%-6s     %5.1f      %5.1f      %5.1f   %s" % (name, v["u"], v["down"], v["straight"], v["status"])
            sh.text(left, ty + 4 + j * 3.3, line, 6.3, family="monospace", color=COL[name])
            if v["why"]:
                sh.text(left + 76, ty + 4.3 + j * 3.3, "; ".join(v["why"]), 5.4, color=COL[name])
    sh.para(8, sh.h - 8, "All figures in mm.  The back is flat, so each back round-over reaches its full radius in and up.  "
            "Straight side = the side left square between the top and back round-overs, both the same size.  At the horn tips the "
            "cut runs across the horn, so the far side's edge shows too.", 6.8)
    sh.save(STEM + "_sections")


# ---------------------------------------------------------------- sheet 3: tip zooms
def sheet_tips(A):
    k, win, cw = 2.5, 44.0, 120
    pz0, pz1 = -15.0, 3.0
    sh = Sheet(len(ZOOMS) * cw + 10, 262)
    sh.text(8, 7, "Round-overs at the tight outside corners: where each size's rounding starts on the top", 13, weight="bold")
    y = sh.para(8, 13, LABEL + ".  Seen from above at 2.5 times life size (bar = 5 mm), neck up.  Coloured line = where each "
                "size's rounding starts on the top.  Where a size reaches further in than the corner's own radius, the rounding "
                "from the two sides meets in a sharp ridge (dashed): that is the pinch.  Below each: the top's height along the "
                "ridge line (square to the edge at the corner), before (black) and after each size, same scale.  " + NOT_MODELLED, 7.2)
    legend(sh, y + 0.5)
    top0 = y + 9
    poly = A["poly"]
    import textwrap
    for ci, num in enumerate(ZOOMS):
        sp = next(s for s in A["spots"] if s["num"] == num)
        left = 8 + ci * cw
        nx, ny = sp["n"]; ax0, ay0 = sp["x"], sp["y"]
        cx, cy = ax0 + nx * (win / 2 - 8), ay0 + ny * (win / 2 - 8)
        sh.text(left, top0, "%d  %s: %.1f mm corner" % (sp["num"], sp["title"], sp["convex_R"]), 9, weight="bold")
        ax = sh.ax(left, top0 + 5, k, cx - win / 2, cx + win / 2, cy - win / 2, cy + win / 2)
        ax.add_patch(plt.Rectangle((cx - win / 2, cy - win / 2), win, win, fill=False, ec="#999", lw=0.6))
        ring = A["ring"]
        ax.fill(ring[:, 0], ring[:, 1], color=WOOD, lw=0, zorder=0)
        ax.plot(np.r_[ring[:, 0], ring[0, 0]], np.r_[ring[:, 1], ring[0, 1]], color="k", lw=1.0, zorder=3)
        ax.set_clip_on(True)
        R = sp["convex_R"]
        acx, acy = ax0 + nx * R, ay0 + ny * R
        ax.plot([acx], [acy], marker="+", ms=6, color="#444", zorder=4)
        ax.plot([ax0], [ay0], marker="o", ms=3, color="k", zorder=4)
        ax.text(ax0 - nx * 2.0, ay0 - ny * 2.0, "the corner", fontsize=6, va="center", zorder=5,
                ha="left" if nx < 0 else "right", bbox=dict(fc="white", ec="none", pad=0.5))
        ax.text(acx - ny * 1.5, acy + nx * 1.5, "centre of the\ncorner's curve", fontsize=5.5, color="#444", zorder=5,
                ha="left" if ny < 0 else "right", va="center")
        notes, first = [], None
        for name, r in SIZES:
            v, c = sp["res"][name], COL[name]
            inner = poly.buffer(-v["u"], quad_segs=48)
            geoms = list(getattr(inner, "geoms", [inner]))
            for g in geoms:
                b = np.array(g.exterior.coords)
                ax.plot(b[:, 0], b[:, 1], color=c, lw=1.2, zorder=2, clip_on=True)
            back = "pinches" if r > R else "just fits" if r > CORNER_TIGHT * R else "fits"
            if v["u"] > R:
                bnd = shapely.get_coordinates(max(geoms, key=lambda g: g.area).exterior)
                j = int(np.argmin(np.hypot(bnd[:, 0] - ax0, bnd[:, 1] - ay0)))
                qx, qy = bnd[j]
                ax.plot([acx, qx], [acy, qy], color=c, lw=1.5, ls=(0, (2, 1.2)), zorder=4)
                if first is None:
                    ax.annotate("pinching starts: %s" % name, (qx, qy), (qx + nx * 9, qy + ny * 9 - 3), fontsize=6.5,
                                color=c, weight="bold", arrowprops=dict(arrowstyle="-", color=c, lw=0.6), zorder=6,
                                ha="center", bbox=dict(fc="white", ec="none", pad=0.6, alpha=0.85))
                notes.append((name, "starts %.1f mm in; pinches: a ridge %.1f mm long, the rounding reaching %.1f mm back from "
                              "the corner (back edge: %s)" % (v["u"], math.hypot(qx - acx, qy - acy),
                                                             math.hypot(qx - ax0, qy - ay0), back)))
                first = first or name
            else:
                notes.append((name, "starts %.1f mm in; follows the corner round (back edge: %s)" % (v["u"], back)))
                if r > R:
                    first = first or name
        scale_bar(ax, cx - win / 2 + 2, cy - win / 2 + 2.5, 5, "5 mm")
        # the top along the ridge line
        top2 = top0 + 5 + win * k + 8
        sh.text(left, top2 - 4, "Height of the top along the ridge line (mm above the back)", 7, weight="bold")
        pa = sh.ax(left, top2, k, -3.0, 41.0, sp["H0"] + pz0, sp["H0"] + pz1)
        U, Z, d = sp["U"], sp["Z"], sp["d"]
        m = U <= 41
        base = sp["H0"] + pz0
        pa.fill(np.r_[0, 0, U[m], U[m][-1]], np.r_[base, sp["H0"], Z[m], base], color=WOOD, lw=0)
        pa.plot(np.r_[0, 0, U[m]], np.r_[base, sp["H0"], Z[m]], color="k", lw=1.0)
        for name, r in SIZES:
            v = sp["res"][name]
            Ht = np.minimum(Z, zcut_top(d, v["zc"], r, v["u"]))[m]
            pa.plot(U[m], np.where(Ht < Z[m] - 1e-3, Ht, np.nan), color=COL[name], lw=1.2)
            pa.plot([0, 0], [v["zc"], Ht[0]], color=COL[name], lw=1.2)
        pa.text(-0.6, sp["H0"], "%.1f" % sp["H0"], fontsize=6, ha="right", va="center")
        pa.text(0.3, base + 0.3, "corner", fontsize=6, va="bottom")
        pa.text(40.5, base + 0.3, "inward →", fontsize=6, ha="right", va="bottom")
        if U[-1] < 41:
            pa.text(U[-1] - 0.5, sp["H0"] + 1.6, "far side of the horn", fontsize=6, ha="right", color="#555")
        ty = top2 + (pz1 - pz0) * k + 4
        sh.text(left, ty, "Edge %.1f mm high; top meets side at %.0f°." % (sp["H0"], 90 + sp["th"]), 7)
        sh.text(left, ty + 4.2, "Pinching starts at %s." % (first or "none of these sizes"), 8.5, weight="bold")
        yy = ty + 9.5
        for name, txt in notes:
            sh.text(left, yy, name, 7, color=COL[name], weight="bold")
            for q, ln in enumerate(textwrap.wrap(txt, 66)):
                sh.text(left + 10, yy + q * 2.9, ln, 6.3, color=COL[name])
            yy += 3.0 * max(1, len(textwrap.wrap(txt, 66))) + 1.2
    sh.para(8, sh.h - 15, "A ridge means: the rounding from each side of the horn meets in a sharp line instead of following the "
            "curve round the corner, so from above the corner looks sharper and narrower, and it stands up as a thin crest. "
            "Fusion's rounding (a fillet) fails at such a corner; a router bit leaves the ridge, to be sanded. The side below "
            "the round-over keeps the corner's shape; only the top (or back) is pared. The back is flat, so a back round-over "
            "pinches as soon as its radius is bigger than the corner's.", 6.8)
    sh.save(STEM + "_tips")


def main():
    if "--probe" in sys.argv:
        probe()
    A = analyse()
    os.makedirs(SHOTS, exist_ok=True)
    for sp in A["spots"]:
        print(sp["num"], sp["short"], "edge %.1f angle %.0f" % (sp["H0"], 90 + sp["th"]),
              {n: (round(v["u"], 1), round(v["down"], 1), round(v["straight"], 1), v["status"]) for n, v in sp["res"].items()})
    print("crease eaten (mm):", A["eaten"])
    print("nicks:", A["nicks"])
    for ln in summary_text(A):
        print(ln)
    sheet_plan(A)
    sheet_sections(A)
    sheet_tips(A)


if __name__ == "__main__":
    main()
