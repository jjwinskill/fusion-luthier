"""crease_tool_check.py: the offline gate for S8's cutting tool (`crease_sections.py`), before anything goes to Fusion,
and the same three numbers for what Fusion built (from `fusion/checks/diag_probe.py`, MODE crease and MODE grid).

The tool is modelled as Fusion's loft is expected to make it: the sections' control points joined across the
sections by cubic splines (they share one knot vector). Fusion's own loft also follows the rail, which this model
leaves out, so it is the harder test. Measured:
  1. the bend along the crease: the angle between the dome and the scoop at the fold (where the tool meets the dome),
     along it; it should change smoothly, with nothing at the section planes;
  2. the wobble: the fold's line against the planned smooth line (and against its own 20 mm smoothing);
  3. the match: what the cut leaves, min(dome, tool), against the design's grid inside the body, leaving out the
     strip along the arm's underside the design cut by mistake (D-117's "choppy bites").
Also: nothing cut along the arm's underside, the tool's inboard face and end caps clear of the body.

Also: 4. the streaks (M07's defect): the scoop's tilt high-passed along y, and its curvature at the section planes
against midway, the loft against the field. The model leaves out the rail, which in Fusion ripples the scoop +-0.03 mm
at the section pitch (15 Dec evening, diag_probe MODE face): so read Fusion's face back too.
Usage: $PY crease_tool_check.py <name> [--before <diag crease.json>] [--fusion <crease.json> --fusion-grid <grid.json>]
       [--sheet <png>] [--label "<text>"]
Writes <project>/design/dome/<name>_smoothsections_check.json (and the sheet, if asked)."""
import sys, os, json, argparse
import numpy as np, shapely
from scipy.interpolate import CubicSpline, BSpline, make_smoothing_spline
from scipy.ndimage import gaussian_filter1d
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import crease_sections as cs

ap = argparse.ArgumentParser(); ap.add_argument("name"); ap.add_argument("--before"); ap.add_argument("--fusion")
ap.add_argument("--fusion-grid"); ap.add_argument("--sheet"); ap.add_argument("--label", default="")
A = ap.parse_args()
tool = cs.Tool(A.name); D = json.load(open(os.path.join(cs.OUT, f"{A.name}_smoothsections.json")))
KN = np.array(D["knots"]); S = D["sections"]
ys = np.array([s["y"] for s in S]); o = np.argsort(ys); ys = ys[o]
CX = np.array([[p[0] for p in s["floor"]] for s in S])[o]; CZ = np.array([[p[2] for p in s["floor"]] for s in S])[o]
fx, fz = CubicSpline(ys, CX, axis=0), CubicSpline(ys, CZ, axis=0)
def curve(y, w): return BSpline(KN, fx(y), 3)(w), BSpline(KN, fz(y), 3)(w)
def z_at(y, xq, w=np.linspace(0, 1, 8001)):
    x, z = curve(y, w); k = np.argsort(x); return np.interp(xq, x[k], z[k], left=np.nan, right=np.nan)
inside = lambda x, y: shapely.contains_xy(tool.body, x, y)
rep = {"sections": len(S), "control_points_each": len(S[0]["floor"])}

# ---- the rail: through every corner, LIFT above the dome ----
rl = D["rail_corner"]; rb = BSpline(np.array(rl["knots"]), np.array(rl["points"]), 3)
rp = rb(np.linspace(0, 1, 20001))
def _near(c):
    u = np.linspace(0, 1, 20001); k = np.argmin(np.linalg.norm(rp - c, axis=1)); uu = np.linspace(u[max(k - 1, 0)], u[min(k + 1, 20000)], 4001)
    return float(np.min(np.linalg.norm(rb(uu) - c, axis=1)))
rep["rail"] = {"through_corners_max_mm": max(_near(np.array(s["corner"])) for s in S),
               "above_dome_mm": [round(float(v), 4) for v in np.percentile(rp[:, 2] - tool.dome(rp[:, 0], rp[:, 1]), [0, 50, 100])]}

# ---- 1-2: the fold, from the model ----
def fold(y, w=np.linspace(0, 0.45, 9001)):
    x, z = curve(y, w); h = z - tool.dome(x, np.full_like(x, y)); k = np.where((h[:-1] > 0) & (h[1:] <= 0))[0]
    if not len(k): return None
    k = k[0]; f = h[k] / (h[k] - h[k + 1]); xs = x[k] + f * (x[k + 1] - x[k])
    dzdx = (z[k + 1] - z[k]) / (x[k + 1] - x[k]); e = 0.05
    dzdy = (z_at(y + e, np.array([xs]))[0] - z_at(y - e, np.array([xs]))[0]) / (2 * e)
    g = 0.05; X = np.array([xs]); Y = np.array([y])
    gx = (tool.dome(X + g, Y) - tool.dome(X - g, Y))[0] / (2 * g); gy = (tool.dome(X, Y + g) - tool.dome(X, Y - g))[0] / (2 * g)
    n1, n2 = np.array([-dzdx, -dzdy, 1.0]), np.array([-gx, -gy, 1.0])
    return xs, float(np.degrees(np.arccos(np.clip(n1 @ n2 / np.linalg.norm(n1) / np.linalg.norm(n2), -1, 1))))
F = []
for y in np.arange(ys[0] + 0.01, ys[-1], 0.25):
    r = fold(y)
    if r and inside(r[0], y): F.append((r[0], y, r[1]))
F = np.array(F)[::-1]                                     # from the arm end down
pl_t = np.arange(-10, 330, 0.1); PL = tool.planned_line(pl_t)
def signed_dev(P):
    from shapely.geometry import LineString, Point
    line = LineString(PL); out = []
    for x, y in P:
        s = line.project(Point(x, y)); q = np.array(line.interpolate(s).coords[0]); q2 = np.array(line.interpolate(s + 0.2).coords[0])
        tg = (q2 - q) / np.linalg.norm(q2 - q); out.append(float((np.array([x, y]) - q) @ np.array([-tg[1], tg[0]])))
    return np.array(out)
def own_wobble(P, scale=20.0):
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; lam = (scale / (2 * np.pi)) ** 4
    a, b = make_smoothing_spline(s, P[:, 0], lam=lam), make_smoothing_spline(s, P[:, 1], lam=lam)
    tg = np.c_[a.derivative()(s), b.derivative()(s)]; tg /= np.linalg.norm(tg, axis=1)[:, None]
    return s, np.einsum("ij,ij->i", P - np.c_[a(s), b(s)], np.c_[-tg[:, 1], tg[:, 0]])
dev = signed_dev(F[:, :2]); s_after, ow = own_wobble(F[:, :2])
# the field's own fold angle (what the sections were cut from), for the pulse check
GT = np.arange(-5, 300, 0.5); Q = tool.planned_line(GT); fa = []
for x, y in Q:
    e = 0.05; X, Y = np.array([x]), np.array([y])
    a = [(tool.z(X + e, Y) - tool.z(X - e, Y))[0] / (2 * e), (tool.z(X, Y + e) - tool.z(X, Y - e))[0] / (2 * e)]
    b = [(tool.dome(X + e, Y) - tool.dome(X - e, Y))[0] / (2 * e), (tool.dome(X, Y + e) - tool.dome(X, Y - e))[0] / (2 * e)]
    n1, n2 = np.array([-a[0], -a[1], 1]), np.array([-b[0], -b[1], 1]); fa.append(np.degrees(np.arccos(n1 @ n2 / np.linalg.norm(n1) / np.linalg.norm(n2))))
fa = np.array(fa); pulse = F[:, 2] - np.interp(-F[:, 1], -Q[:, 1], fa)
near_plane = np.min(np.abs(F[:, 1][:, None] - ys[None, :]), axis=1) < 1.0
rep["bend_deg"] = {"range": [round(float(F[:, 2].min()), 2), round(float(F[:, 2].max()), 2)],
                   "model_minus_field_max": round(float(np.abs(pulse).max()), 3),
                   "at_section_planes_mean": round(float(pulse[near_plane].mean()), 3), "between_mean": round(float(pulse[~near_plane].mean()), 3),
                   "eases_only": bool(np.all(np.diff(gaussian_filter1d(F[:, 2], 8)) <= 0.02))}
rep["wobble_mm"] = {"vs_planned_line": {"max": round(float(np.abs(dev).max()), 3), "rms": round(float(np.sqrt((dev ** 2).mean())), 3)},
                    "vs_own_20mm_smoothing": {"max": round(float(np.abs(ow).max()), 3), "rms": round(float(np.sqrt((ow ** 2).mean())), 3)}}

# ---- 3: the match with the design ----
rows = []
for j, y in enumerate(tool.ly):
    if y > ys[-1] or y < ys[0]: continue
    xs_ = tool.lx[inside(tool.lx, np.full_like(tool.lx, y))]
    if not len(xs_): continue
    zt = z_at(y, xs_); dm = tool.dome(xs_, np.full_like(xs_, y)); res = np.where(np.isfinite(zt), np.minimum(dm, zt), dm)
    des = tool.LZ[j, np.searchsorted(tool.lx, xs_)]; t, d, _ = tool.frame(xs_, np.full_like(xs_, y))
    for x, r, dd, b, dmv in zip(xs_, res, des, (t < 0) & (d < 0.5), dm): rows.append((x, y, r - dd, b, dmv - dd))
M = np.array(rows); keep = M[:, 3] == 0; a = np.abs(M[keep, 2]); cut = keep & (np.abs(M[:, 4]) > 0.01); a2 = np.abs(M[cut, 2])
k = np.argmax(a)
rep["match_mm"] = {"nodes": int(keep.sum()), "mean": round(float(a.mean()), 4), "p95": round(float(np.percentile(a, 95)), 4),
                   "max": round(float(a.max()), 3), "max_at": [float(v) for v in M[keep][k, :2]],
                   "where_the_design_cuts": {"nodes": int(cut.sum()), "mean": round(float(a2.mean()), 4), "p95": round(float(np.percentile(a2, 95)), 4)},
                   "over_0.2": [[float(v) for v in r[:3]] for r in M[keep][a > 0.2]]}
bite = M[:, 3] == 1
rep["arm_underside_cut_mm"] = round(float(np.max(np.abs(M[bite, 2] - M[bite, 4]))) if bite.any() else 0.0, 4)   # model cut there

# ---- the scoop's own smoothness: the model's curvature along y against the field's (bands at the section planes
#      showed in Fusion on 15 Dec while every height was within 0.03 mm), away from the fold and the edge ----
hq = 0.5; xq = np.arange(-170, -50, hq); yq = np.arange(max(ys[0], -65) + 1, min(ys[-1], 205) - 1, hq); XQ, YQ = np.meshgrid(xq, yq)
ZF = np.minimum(tool.z(XQ, YQ), tool.dome(XQ, YQ)); ZL = np.full_like(XQ, np.nan); wq = np.linspace(0, 1, 12001)
for j, yy in enumerate(yq):
    xx, zz = curve(yy, wq); k_ = np.argsort(xx); ZL[j] = np.interp(xq, xx[k_], zz[k_], left=np.nan, right=np.nan)
ZL = np.where(np.isfinite(ZL), np.minimum(ZL, tool.dome(XQ, YQ)), tool.dome(XQ, YQ))
kf, kl = np.gradient(np.gradient(ZF, hq, axis=0), hq, axis=0), np.gradient(np.gradient(ZL, hq, axis=0), hq, axis=0)
tq, dq, _ = tool.frame(XQ, YQ); away = inside(XQ, YQ) & (dq - tool.dxs(tq) > 3) & (shapely.distance(tool.ring, shapely.points(XQ.ravel(), YQ.ravel())).reshape(XQ.shape) > 4)
dk = np.abs(kl - kf)[away]
rep["scoop_curvature_y_model_minus_field_per_mm"] = {"p99": round(float(np.percentile(dk, 99)), 4), "max": round(float(dk.max()), 4)}

# ---- the streaks (M07's defect, 15 Dec): banding of the scoop at the section planes, the loft against the field it
#      was cut from, in the scoop away from the fold and the edge. (a) the surface's tilt, high-passed along y (what
#      raking light shows as streaks), degrees; (b) the curvature along y at a section plane and midway between two.
#      Reference: M07's tool (crease_L10), which streaked in Fusion.
def streaks(Zm, Zr, mask, h, y_axis, planes, sig_mm=8.0, xy=None):
    gmy, gmx = np.gradient(Zm, h); gry, grx = np.gradient(Zr, h)
    hp = lambda A_: A_ - gaussian_filter1d(A_, sig_mm / h, axis=0)
    tilt = np.hypot(np.degrees(np.arctan(hp(gmy - gry))), np.degrees(np.arctan(hp(gmx - grx))))
    r = np.gradient(gmy - gry, h, axis=0)
    pl = np.sort(planes); yy = np.broadcast_to(y_axis[:, None], Zm.shape)
    i = np.clip(np.searchsorted(pl, yy), 1, len(pl) - 1); a, b = pl[i - 1], pl[i]
    ph = np.clip((yy - a) / np.maximum(b - a, 1e-9), 0, 1); ph = np.minimum(ph, 1 - ph)    # 0 at a plane, 0.5 midway
    at, mid = mask & (ph < 0.15), mask & (ph > 0.35)
    k = np.argmax(np.where(mask, tilt, -1)); out = {
        "tilt_wobble_deg": {"p99": round(float(np.percentile(tilt[mask], 99)), 3), "max": round(float(tilt[mask].max()), 3)},
        "curv_y_residual_rms_per_mm": {"at_planes": round(float(np.sqrt((r[at] ** 2).mean())), 5), "midway": round(float(np.sqrt((r[mid] ** 2).mean())), 5)}}
    if xy is not None: out["tilt_wobble_deg"]["max_at"] = [round(float(xy[0].ravel()[k]), 1), round(float(xy[1].ravel()[k]), 1)]
    return out
rep["scoop_streaks"] = streaks(ZL, ZF, away, hq, yq, ys, xy=(XQ, YQ))

# ---- the tool clears the body inboard and at its ends ----
worst = 9.0
for y in np.arange(ys[0] + 0.01, ys[-1], 0.5):
    x, z = curve(y, np.array([0.0])); xs_ = np.linspace(x[0] + 0.05, x[0] + cs.INSIDE, 200)
    worst = min(worst, float(np.min(z[0] + cs.RISE * (xs_ - x[0]) - tool.dome(xs_, np.full_like(xs_, y)))))
ends = []
for s in (S[0], S[-1]):
    y = s["y"]; x, z = curve(y, np.linspace(0, 1, 4001)); m = inside(x, np.full_like(x, y))
    ends.append(round(float((z - tool.dome(x, np.full_like(x, y)))[m].min()), 3) if m.any() else None)
rep["clearance_mm"] = {"inboard_face_min": round(worst, 3), "end_caps_floor_inside_body_min": ends}

# ---- what Fusion built (optional) ----
def edge_from(path):
    d = json.load(open(path)); E = np.array([[np.nan if v is None else v for v in p] for p in d["crease_edge"]["points"]], float)
    if E[0, 1] < E[-1, 1]: E = E[::-1]
    return E
if A.fusion:
    E = edge_from(A.fusion); E = E[inside(E[:, 0], E[:, 1])]
    devf = signed_dev(E[:, :2]); _, owf = own_wobble(E[:, :2])
    ok = np.isfinite(E[:, 3]); fpulse = E[ok, 3] - np.interp(-E[ok, 1], -Q[:, 1], fa)
    rep["fusion"] = {"bend_deg": {"range": [round(float(np.nanmin(E[:, 3])), 2), round(float(np.nanmax(E[:, 3])), 2)],
                                  "minus_field_max": round(float(np.abs(fpulse).max()), 3), "minus_field_rms": round(float(np.sqrt((fpulse ** 2).mean())), 3)},
                     "wobble_mm": {"vs_planned_line": {"max": round(float(np.abs(devf).max()), 3), "rms": round(float(np.sqrt((devf ** 2).mean())), 3)},
                                   "vs_own_20mm_smoothing": {"max": round(float(np.abs(owf).max()), 3), "rms": round(float(np.sqrt((owf ** 2).mean())), 3)}}}
if A.fusion_grid:
    g = json.load(open(A.fusion_grid)); gx, gy = np.array(g["box"][:2]), np.array(g["box"][2:])
    Z = np.array([[np.nan if v is None else v for v in r] for r in g["z"]], float); step = g["grid"]
    X, Y = np.meshgrid(np.arange(gx[0], gx[1] + 1e-9, step), np.arange(gy[0], gy[1] + 1e-9, step))
    from scipy.interpolate import RegularGridInterpolator
    Li = RegularGridInterpolator((tool.ly, tool.lx), tool.LZ, bounds_error=False, fill_value=np.nan)
    on = (np.abs((X - tool.lx[0]) % 2) < 1e-6) & (np.abs((Y - tool.ly[0]) % 2) < 1e-6) & inside(X, Y) & np.isfinite(Z)
    t, d, _ = tool.frame(X[on], Y[on]); dv = Z[on] - Li(np.c_[Y[on], X[on]]); kk = ~((t < 0) & (d < 0.5))
    ff = np.abs(dv[kk]); rep["fusion_match_mm"] = {"nodes": int(kk.sum()), "mean": round(float(ff.mean()), 4), "p95": round(float(np.percentile(ff, 95)), 4),
                                                    "max": round(float(ff.max()), 3), "max_at": [float(X[on][kk][np.argmax(ff)]), float(Y[on][kk][np.argmax(ff)])]}

json.dump(rep, open(os.path.join(cs.OUT, f"{A.name}_smoothsections_check.json"), "w"), indent=1)
print(json.dumps(rep))

# ---- the sheet: the bend along the crease, before and after ----
if A.sheet:
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    fig = plt.figure(figsize=(17, 11.5))
    fig.text(0.01, 0.985, A.label, fontsize=13, weight="bold", va="top")
    fig.text(0.01, 0.958, "The crease's bend: the angle between the dome and the scoop where they meet, along the crease from where it meets the "
             "bass horn's edge (0) toward the tail. Cyan ticks: where each tool's sections were (before 23, 12 mm apart; after "
             f"{len(S)}, 3 mm apart at the arm, 12 mm low down).", fontsize=9.5, va="top", color="#333", wrap=True)
    ax = fig.add_axes([0.05, 0.56, 0.92, 0.33])
    if A.before:
        B = edge_from(A.before); sb = np.r_[0, np.cumsum(np.hypot(*np.diff(B[:, :2], axis=0).T))]
        ax.plot(sb, B[:, 3], color="0.45", lw=1.4, label="before: M06 in Fusion (14 Dec)")
        for yv in np.arange(215, -50, -12.0):
            kk = np.argmin(np.abs(B[:, 1] - yv))
            if abs(B[kk, 1] - yv) < 1: ax.plot([sb[kk]] * 2, [56, 60], color="0.6", lw=1)
    sa = np.r_[0, np.cumsum(np.hypot(*np.diff(F[:, :2], axis=0).T))]
    ax.plot(sa, F[:, 2], color="tab:blue", lw=1.8, label="after: the new tool, offline model (gate)")
    if A.fusion:
        E2 = edge_from(A.fusion); E2 = E2[inside(E2[:, 0], E2[:, 1])]; se = np.r_[0, np.cumsum(np.hypot(*np.diff(E2[:, :2], axis=0).T))]
        ax.plot(se, E2[:, 3], color="tab:red", lw=1.4, label="after: measured in Fusion (not saved)")
    from scipy.interpolate import RegularGridInterpolator as _RGI
    _L = _RGI((tool.ly, tool.lx), tool.LZ, method="cubic", bounds_error=False, fill_value=np.nan)
    def _nrm(f, x, y, e=0.1):
        X, Y = np.array([x]), np.array([y]); a = (f(X + e, Y) - f(X - e, Y))[0] / (2 * e); b = (f(X, Y + e) - f(X, Y - e))[0] / (2 * e)
        v = np.array([-a, -b, 1.0]); return v / np.linalg.norm(v)
    zl = lambda X, Y: _L(np.c_[Y, X]); tw, dw = [], []
    for tq in np.arange(0, 290, 2.0):
        (kq,), (nq,) = tool.at(np.array([tq])); pq = kq + tool.dxs(tq) * nq
        if not inside(pq[0], pq[1]): continue
        a_, b_ = pq - 8 * nq, pq + 8 * nq
        tw.append((tq, pq[1], np.degrees(np.arccos(np.clip(_nrm(zl, *a_) @ _nrm(zl, *b_), -1, 1)))))
    tw = np.array(tw); sw = np.interp(-tw[:, 1], -F[:, 1], sa)
    ax.plot(sw, tw[:, 2], color="tab:green", lw=1.2, ls="--", label=f"the design ({A.name}): the whole turn across the crease, 8 mm either side")
    ax.legend(fontsize=9, loc="upper right")
    for yv in ys:
        kk = np.argmin(np.abs(F[:, 1] - yv))
        if abs(F[kk, 1] - yv) < 1: ax.plot([sa[kk]] * 2, [0, 4], color="c", lw=1)
    ax.set_xlim(0, max(sa[-1], 250)); ax.set_ylim(0, 60); ax.grid(alpha=0.3); ax.legend(fontsize=9, loc="upper right")
    ax.set_xlabel("mm along the crease, from where it meets the bass horn's edge"); ax.set_ylabel("bend, degrees")
    ax.set_title("Before: the crease pulses at its section planes (17-53 deg). After: it eases steadily, crisp where it meets the edge, "
                 "faint low down (the design's rounding takes the rest of the bend)", fontsize=9.5, loc="left")
    ax = fig.add_axes([0.05, 0.08, 0.44, 0.38])
    if A.before:
        mb = inside(B[:, 0], B[:, 1]); sbb, wbb = own_wobble(B[mb, :2])
        ax.plot(sbb, wbb, color="0.45", lw=1.2, label="before (M06): its wiggle about its own smooth line (20 mm)")
    ax.plot(sa, dev, color="tab:blue", lw=1.6, label="after, offline model: off the planned line")
    if A.fusion: ax.plot(se, devf, color="tab:red", lw=1.2, label="after, in Fusion: off the planned line")
    ax.axhspan(-0.1, 0.1, color="tab:green", alpha=0.12); ax.set_ylim(-0.8, 0.8); ax.grid(alpha=0.3); ax.legend(fontsize=8, loc="lower left")
    ax.set_xlabel("mm along the crease"); ax.set_ylabel("mm, in plan (+ = toward the bass edge)")
    ax.set_title("The crease's line wobble, in plan (green band: +-0.1 mm)", fontsize=9.5, loc="left")
    ax = fig.add_axes([0.56, 0.08, 0.36, 0.38])
    sc = ax.scatter(M[keep, 0], M[keep, 1], c=M[keep, 2], cmap="RdBu_r", vmin=-0.2, vmax=0.2, s=3)
    ax.plot(tool.OL[:, 0], tool.OL[:, 1], "k", lw=0.8); ax.plot(F[:, 0], F[:, 1], color="tab:blue", lw=0.8)
    ax.set_xlim(-175, -40); ax.set_ylim(-80, 215); ax.set_aspect("equal"); cb = fig.colorbar(sc, ax=ax, shrink=0.8)
    cb.set_label("cut (model) minus design, mm (red = left high)", fontsize=8)
    ax.set_title(f"Cut against the design ({A.name}), offline model:\nmean {rep['match_mm']['mean']:.3f} mm, 95% within {rep['match_mm']['p95']:.3f} mm", fontsize=9.5, loc="left")
    fig.savefig(A.sheet, dpi=100); plt.close(fig); print("sheet", A.sheet)
