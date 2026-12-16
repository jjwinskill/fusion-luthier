"""crease_sections.py: the cutting tool for S8 (the crease and scoop), built so Fusion reproduces a crease option
smoothly (15 Dec rework, after the diagnosis of M06's wavy crease: `fusion/shots/2026-12-15_diag_4-5_crease.png`).

Why the rework. M06's tool was lofted through 23 dense point-fitted sections with nothing tying the crease between
them: the crease sat in the middle of each fitted spline, so its sharpness pulsed at every section plane, its line
wobbled +-0.5 mm, and the design's rounding across the crease was lost (a hard corner 0.4-0.8 mm high). Here:
  1. The design's cut (`<name>_grid.json` against the M04 dome it was cut from) is smoothed along the crease only,
     which removes the 2 mm grid's staircase without blurring the crease across.
  2. The crease's line in Fusion is placed, not left to chance: the tool meets the dome where the design's cut is
     C0 (0.12 mm), on a smooth line (`dxs`), so the dome left standing inboard is within C0 of the design.
     Outboard of that line the tool is the design itself, plus a short ease (length `ell`) that sets the fold's
     angle there: never sharper further down the crease, at least EXTRA (tan) above the design's own slope, so
     Fusion always cuts at a clear angle and the crease eases from crisp at the arm to faint low down.
  3. Each section is one exact cubic B-spline (common knots, so the loft matches point to point), starting at an
     explicit corner LIFT above the dome just inboard of that line; inboard of the corner the tool rises clear.
     A rail through the corners (dense: every 1 mm, through each section's corner exactly) ties the crease line
     between sections.
  4. Sections in planes of fixed y (planes square to the crease self-intersect inside its bend, 14 Dec), closest
     where the crease meets the bass horn's edge (3 mm), 12 mm low down.
  5. Past the arm the crease carries on along the arm's underside edge, and the line moves outboard into the air,
     so nothing is cut along that edge (the D-117 "choppy bites" and M06's notch).
Checks (`crease_tool_check.py`): the bend along the crease, the line's wobble, the match with the design.
The M05/M06 section files (`_parsections.json`, `_blendsections.json`) came from this script's 14 Dec version (git).

Usage: $PY crease_sections.py <name>  ->  <project>/design/dome/<name>_smoothsections.json (Fusion frame, mm)
Python: the sandbox venv (numpy, scipy, shapely). Inputs: <name>_grid.json, <name>_rawcut.json (crease.py), the M04
measured top, the outline (design.json)."""
import sys, os, json, math
import numpy as np, shapely
from shapely.geometry import Polygon, LineString
from scipy.spatial import cKDTree
from scipy.interpolate import RegularGridInterpolator, make_smoothing_spline, make_lsq_spline, make_interp_spline
from scipy.ndimage import gaussian_filter1d, minimum_filter1d

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
PROJ = os.path.join(ROOT, "projects", "offset-fly"); OUT = os.path.join(PROJ, "design", "dome")
BASE_GRID = os.path.join(PROJ, "fusion", "state", "versions", "M04", "offset-fly_M04_2026-12-14_top_grid.json")
sys.path.insert(0, os.path.join(HERE, "..", "outline")); import hobby

# --- settings (mm) ---------------------------------------------------------------------------------------------
C0 = 0.12                 # the tool meets the dome where the design's cut is this deep: the most the dome left inboard can be above the design
LIFT = 0.03               # each section's corner stands this far above the dome (the fold is just outboard of it)
EXTRA = 0.05              # the fold's slope (tan) stays at least this much above the design's own there
ELL_MIN, ELL_MAX = 1.0, 40.0
EXIT_FOLD_DEG, EXIT_RAMP = 12.0, 25.0   # where the fold runs out at the lower bout's edge it sharpens to this over its last
                                        # EXIT_RAMP mm, mostly under the round-over: Fusion's top round-over can't cross a
                                        # 3 deg fold at the edge (it built garbage or nothing, 15 Dec); option A's ~10-15 deg built
SIG_T = ([-50, 25, 70, 120, 400], [2.0, 2.0, 3.0, 4.0, 4.0])   # smoothing along the crease (mm, by t)
SIG_OUT = 3.0             # ... at least this much 6 mm or more outboard of it, where the design's 2 mm grid leaves a staircase
                          # along the bass edge near the arm (the edge rippled there and the top round-over failed, 15 Dec)
FADE_D = ([0, 35, 55], [60.0, 60.0, 25.0])     # the smoothing fades out this far outboard (inside the bend it would fold)
BACK, FWD = 45.0, 170.0   # the crease carried on straight, back past the arm and on past its end
T_A, T_BLEND = 4.0, 12.0  # past the arm (t < T_A) the profile at T_A carries on, blended over T_BLEND
SHIFT_MAX, SHIFT_LEN = 3.0, 20.0   # ... moving outboard SHIFT_MAX over SHIFT_LEN, off the arm's edge
RISE, INSIDE, TOP = 0.6, 25.0, 70.0   # inboard of the corner: up at RISE for INSIDE mm; the tool's top
EXT, XMIN, RMIN = 12.0, -163.0, 60.0  # past the outline the floor carries on straight EXT mm (the M04 grid ends at -165)
RHO1, W1 = 24.0, 0.45     # parameter: the first RHO1 mm from the corner take W1 of each section, the same in all
KNOTS_IN, KNOTS_OUT = (12, 5), 10
Y0 = 206.0                # first section (in the air past the arm); the last is 8 mm past where the line leaves the body
SPACING = ([-100, -40, -25, 100, 120, 130, 160, 175, 186, 300], [6, 6, 8, 8, 8, 5, 4, 4, 3, 3])   # section spacing by y (Fusion)
# 15 Dec evening (S10, 42 sections): 4-5 mm from y 130 up. M07's 36 (10, 7, 5 mm there) left the scoop banded at the
# planes, M07's streaks; the gate's streak check halves with this (crease_tool_check.py, scoop_streaks). L10/M07 used
# ([-100, -40, -25, 100, 120, 160, 175, 186, 300], [6, 6, 12, 12, 10, 7, 5, 3, 3]).
# 15 Dec night (48 sections, no rail): 8 mm apart low down (y -25..120) instead of 12. Without the rail the crease
# wandered 0.149 mm between sections 12 mm apart, 0.052 mm at 8 (Test A); the rail rippled the scoop and pinched S10.
# The 42-section spacing had [6, 6, 12, 12, 8, 5, 4, 4, 3, 3].
RAIL_STEP = 1.0


def grid(path):
    g = json.load(open(path)); ys = np.array(g["ys"], float); xs = np.array(g["xs"], float)
    Z = np.array([[np.nan if v is None else v for v in r] for r in g["z"]], float); o = np.argsort(ys)
    return xs, ys[o], Z[o]


def smoothstep(a): a = np.clip(a, 0, 1); return a * a * (3 - 2 * a)


class Tool:
    """The tool's floor as a field z_tool(x, y), Fusion frame, from a crease option."""

    def __init__(self, name):
        self.name = name
        # outline (Fusion frame)
        segs, _ = hobby.ring(hobby.load(os.path.join(PROJ, "design", "outline", "design.json")))
        OL = np.array([hobby.point(s, j / 100) for s in segs for j in range(100)]); OL[:, 1] *= -1
        self.OL = OL; self.body = Polygon(OL).buffer(0); self.ring = LineString(np.vstack([OL, OL[:1]]))
        # the dome (M04, measured) and the design's cut on its 2 mm grid (crease.py cut the bilinear M04)
        bx, by, B = grid(BASE_GRID); self.bx, self.by, self.B = bx, by, B
        self._dome = RegularGridInterpolator((by, bx), B, method="cubic", bounds_error=False, fill_value=None)
        lx, ly, LZ = grid(os.path.join(OUT, f"{name}_grid.json")); self.lx, self.ly, self.LZ = lx, ly, LZ
        LX, LY = np.meshgrid(lx, ly); self.CUT = self.base_bilinear(LX, LY) - LZ
        self._cut = RegularGridInterpolator((ly, lx), self.CUT, method="cubic", bounds_error=False, fill_value=None)
        # the crease frame
        r = json.load(open(os.path.join(OUT, f"{name}_rawcut.json")))
        C = np.array(r["crease"], float); C[:, 1] *= -1
        s_c = np.r_[0, np.cumsum(np.hypot(*np.diff(C, axis=0).T))]; self.L_CREASE = s_c[-1]
        t0 = (C[1] - C[0]) / np.linalg.norm(C[1] - C[0]); t1 = (C[-1] - C[-2]) / np.linalg.norm(C[-1] - C[-2])
        tt = np.arange(-BACK, s_c[-1] + FWD + 1e-9, 0.25); K = np.empty((len(tt), 2))
        mb, mf = tt < 0, tt > s_c[-1]; mm = ~mb & ~mf
        K[mb] = C[0] + tt[mb, None] * t0; K[mf] = C[-1] + (tt[mf, None] - s_c[-1]) * t1
        K[mm, 0] = np.interp(tt[mm], s_c, C[:, 0]); K[mm, 1] = np.interp(tt[mm], s_c, C[:, 1])
        TK = np.gradient(K, axis=0); TK /= np.linalg.norm(TK, axis=1)[:, None]; NK = np.c_[-TK[:, 1], TK[:, 0]]
        if NK[len(NK) // 2, 0] > 0: NK = -NK                      # outboard = toward the bass edge (-x)
        self.tt, self.K, self.TK, self.NK, self.kt = tt, K, TK, NK, cKDTree(K)
        self.crease = C
        self._crossing()
        self._fold()

    # ---- basics ----
    def base_bilinear(self, x, y):
        bx, by, B = self.bx, self.by, self.B; st = bx[1] - bx[0]
        i = np.clip(((x - bx[0]) / st).astype(int), 0, len(bx) - 2); j = np.clip(((y - by[0]) / st).astype(int), 0, len(by) - 2)
        u = (x - bx[i]) / st; v = (y - by[j]) / st
        return B[j, i] * (1 - u) * (1 - v) + B[j, i + 1] * u * (1 - v) + B[j + 1, i] * (1 - u) * v + B[j + 1, i + 1] * u * v

    def dome(self, x, y): return self._dome(np.c_[np.ravel(y), np.ravel(x)]).reshape(np.shape(x))

    def frame(self, x, y):
        """t (mm along the crease from its start at the arm; < 0 past the arm), d (mm outboard), the tangent."""
        P = np.c_[np.ravel(x), np.ravel(y)]; _, i = self.kt.query(P); i = np.clip(i, 1, len(self.K) - 2)
        a, b = self.K[i - 1], self.K[i + 1]; ab = b - a
        f = np.clip(np.einsum("ij,ij->i", P - a, ab) / np.einsum("ij,ij->i", ab, ab), 0, 1)
        t = self.tt[i - 1] + f * (self.tt[i + 1] - self.tt[i - 1]); q = a + f[:, None] * ab
        d = np.einsum("ij,ij->i", P - q, self.NK[i])
        return t.reshape(np.shape(x)), d.reshape(np.shape(x)), self.TK[i]

    def at(self, t):
        i = np.clip(np.round((np.atleast_1d(t) - self.tt[0]) / 0.25).astype(int), 0, len(self.tt) - 1); return self.K[i], self.NK[i]

    def cut_raw(self, x, y):
        v = self._cut(np.c_[np.ravel(y), np.ravel(x)]).reshape(np.shape(x)); t, d, _ = self.frame(x, y)
        return np.maximum(v, 0) * (1 - np.clip(-t / 3.0, 0, 1) * (d < 0))     # nothing inboard past the arm

    def cut_s(self, x, y):
        """the design's cut, smoothed along the crease (not across it), the smoothing fading out far outboard"""
        x = np.asarray(x, float); y = np.asarray(y, float); t, d, tg = self.frame(x, y)
        t, d = t.ravel(), d.ravel(); fd = np.interp(t, *FADE_D)
        sg = np.maximum(np.interp(t, *SIG_T), SIG_OUT * smoothstep((d - 2.0) / 4.0)) * np.clip((fd - d) / 10, 0, 1)
        acc = np.zeros(x.size); H = np.linspace(-2.5, 2.5, 11); W = np.exp(-H ** 2 / 2); W /= W.sum()
        for h, w in zip(H, W): acc += w * self.cut_raw(x.ravel() + h * sg * tg[:, 0], y.ravel() + h * sg * tg[:, 1])
        return acc.reshape(x.shape)

    # ---- the fold's line: where the smoothed cut is C0, smoothed along t; past the arm, moved outboard ----
    def _crossing(self):
        ft = np.arange(T_A, 300.5, 1.0); raw = []
        ds = np.arange(8, -45, -0.05)
        for t in ft:
            (k,), (n,) = self.at(t); P = k + ds[:, None] * n; v = self.cut_s(P[:, 0], P[:, 1]); b = np.where(v < C0)[0]
            if len(b) == 0 or b[0] == 0: raw.append(np.nan); continue
            j = b[0]; f = (v[j - 1] - C0) / (v[j - 1] - v[j]); raw.append(ds[j - 1] + f * (ds[j] - ds[j - 1]))
        raw = np.array(raw); ok = np.isfinite(raw)
        self.dx_raw = (ft, raw); self._dx = make_smoothing_spline(ft[ok], raw[ok], lam=2000.0)

    def dxs(self, t):
        t = np.asarray(t, float); s = self._dx
        b = s(np.clip(t, T_A, 300)) + np.where(t > 300, s.derivative()(300) * (t - 300), 0)
        return b + SHIFT_MAX * smoothstep((T_A - t) / SHIFT_LEN)

    def exit_t(self):
        """t where the fold's line leaves the body at the lower bout"""
        for t in np.arange(250, 330, 0.25):
            q = self.planned_line(np.array([t]))[0]
            if not shapely.contains_xy(self.body, q[0], q[1]): return float(t)
        return 300.0

    def frame_cut(self, x, y):
        x = np.asarray(x, float); y = np.asarray(y, float); t, d, _ = self.frame(x, y); cs = self.cut_s(x, y)
        arm = t < T_A + T_BLEND
        if arm.any():
            (k,), (n,) = self.at(T_A); dd = d[arm] - (self.dxs(t[arm]) - self.dxs(T_A)); Q = k + dd[:, None] * n
            b = smoothstep((T_A + T_BLEND - t[arm]) / T_BLEND); cs = cs.copy()
            cs[arm] = (1 - b) * cs[arm] + b * self.cut_s(Q[:, 0], Q[:, 1])
        return cs, t, d

    # ---- the fold's angle: the design's own slope there, eased so it never gets sharper further down ----
    def _fold(self):
        GT = np.arange(-50, self.L_CREASE + 170, 0.5); K, N = self.at(GT)
        def cut_at(du):
            Q = K + (self.dxs(GT) + du)[:, None] * N; return self.frame_cut(Q[:, 0], Q[:, 1])[0]
        cX = cut_at(0.0); n = (cut_at(0.05) - cut_at(-0.05)) / 0.1
        tgt = np.maximum.accumulate((gaussian_filter1d(n, 30) + EXTRA)[::-1])[::-1]
        t_exit = self.exit_t()
        r = smoothstep((GT - (t_exit - EXIT_RAMP)) / EXIT_RAMP)
        tgt = tgt + (np.tan(np.radians(EXIT_FOLD_DEG)) - tgt).clip(0) * r
        tgt = np.maximum(tgt, n + 2 * cX / ELL_MAX)
        ell = np.clip(2 * cX / np.maximum(tgt - n, 1e-6), ELL_MIN, ELL_MAX)
        self.GT, self.cX_v, self.n_v, self.tgt_v = GT, cX, n, tgt
        self.ell_v = np.exp(gaussian_filter1d(np.log(ell), 2))

    def T(self, x, y):
        """the tool's depth below the dome (negative: above it)"""
        cs, t, d = self.frame_cut(x, y); u = d - self.dxs(t)
        c = np.interp(t, self.GT, self.cX_v); L = np.interp(t, self.GT, self.ell_v)
        return cs - np.where(u < L, c * (1 - u / L) ** 2, 0.0)

    def z(self, x, y): x = np.asarray(x, float); y = np.asarray(y, float); return self.dome(x, y) - self.T(x, y)

    def planned_line(self, ts):
        K, N = self.at(ts); return K + self.dxs(ts)[:, None] * N

    def corner_line(self, ts):
        """where the floor stands LIFT above the dome, just inboard of the fold's line"""
        ts = np.asarray(ts, float); K, N = self.at(ts); lo, hi = np.full(len(ts), -3.0), np.zeros(len(ts))
        for _ in range(40):
            mid = (lo + hi) / 2; P = K + (self.dxs(ts) + mid)[:, None] * N; up = self.T(P[:, 0], P[:, 1]) < -LIFT
            lo = np.where(up, mid, lo); hi = np.where(up, hi, mid)
        return K + (self.dxs(ts) + (lo + hi) / 2)[:, None] * N


def knots():
    rho = np.r_[np.linspace(0, 14, KNOTS_IN[0] + 1), np.linspace(14, RHO1, KNOTS_IN[1] + 1)[1:]]
    inner = np.r_[(rho / RHO1 * W1)[1:], np.linspace(W1, 1, KNOTS_OUT + 1)[1:-1]]
    return np.r_[[0.0] * 4, inner, [1.0] * 4]


def rho_of(w, R):
    """mm from the corner at parameter w: linear over the first RHO1 mm (the same in every section), then stretched"""
    a = RHO1 / W1; return a * np.asarray(w, float) + (R - a) * np.clip((np.asarray(w, float) - W1) / (1 - W1), 0, None) ** 3


def build(tool):
    """sections and the corner rail"""
    ts = np.arange(-45, tool.L_CREASE + 165, 0.1); CL = tool.corner_line(ts)
    def corner_at(y): return float(np.interp(-y, -CL[:, 1], CL[:, 0])), float(np.interp(-y, -CL[:, 1], ts))
    def outline_x(y, xc):
        h = shapely.get_coordinates(LineString([(xc + 0.01, y), (xc - 400, y)]).intersection(tool.ring))
        return float(h[:, 0].min()) if len(h) else None
    # where the fold's line leaves the body low down: the last section is 8 mm past it
    for t in np.arange(250, 330, 0.5):
        q = tool.planned_line(np.array([t]))[0]
        if not shapely.contains_xy(tool.body, q[0], q[1]): y_exit = q[1]; break
    ys = [Y0]
    while ys[-1] > y_exit - 8: ys.append(ys[-1] - np.interp(ys[-1], *SPACING))
    # the field is used to 1.5 mm past the outline (at least 25 mm from the corner); then the floor carries on straight
    yy = np.arange(-120, 240, 0.5); xe = []
    for y in yy:
        xc, _ = corner_at(y); xo = outline_x(y, xc); c = xc - 25.0
        if xo is not None and xo < xc - 1: c = min(c, xo - 1.5)
        xe.append(max(c, XMIN))
    xe = gaussian_filter1d(minimum_filter1d(np.array(xe), 9), 6)
    kn = knots(); w = np.linspace(0, 1, 3001); wt = np.ones_like(w); wt[0] = wt[-1] = 1e4; secs = []
    for y in ys:
        xc, tc = corner_at(y); x_e = float(np.interp(y, yy, xe)); x_o = min(x_e - EXT, xc - RMIN); R = xc - x_o
        x = xc - rho_of(w, R); z = tool.z(x, np.full_like(x, y))
        h = 0.05; ze = tool.z(np.array([x_e, x_e + h]), np.array([y, y])); s = (ze[1] - ze[0]) / h
        z = np.where(x < x_e, ze[0] + s * (x - x_e), z)
        sz = make_lsq_spline(w, z, kn, k=3, w=wt); sx = make_lsq_spline(w, x, kn, k=3)
        sz.c[0], sz.c[-1], sx.c[0], sx.c[-1] = z[0], z[-1], x[0], x[-1]      # the ends exact: the rail meets the corner
        ins = shapely.contains_xy(tool.body, x, np.full_like(x, y))
        secs.append(dict(y=round(float(y), 4), t=round(tc, 2), corner=[xc, float(y), float(z[0])], x_field_end=x_e,
                         floor=[[float(a), float(y), float(b)] for a, b in zip(sx.c, sz.c)],
                         rise_end=[xc + INSIDE, float(y), float(z[0]) + RISE * INSIDE], top=TOP,
                         fit_err_mm=round(float(np.max(np.abs(sz(w) - z)[ins])) if ins.any() else 0.0, 4)))
    # the rail: through the corner line every RAIL_STEP mm, and through each section's corner exactly
    t_first, t_last = secs[0]["t"], secs[-1]["t"]
    rt = np.arange(t_first, t_last, RAIL_STEP); P = tool.corner_line(rt); Z = tool.z(P[:, 0], P[:, 1])
    pts = [list(p) + [z] for p, z in zip(P, Z)]
    cs = [s_["corner"] for s_ in secs]
    pts = [p for p in pts if min(abs(p[1] - c[1]) for c in cs) > 0.3] + cs
    pts = np.array(sorted(pts, key=lambda p: -p[1]))
    u = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))]; u /= u[-1]
    rs = make_interp_spline(u, pts, k=3)
    rail = dict(degree=3, knots=[float(k) for k in rs.t], points=[[float(a) for a in c] for c in rs.c])
    out = dict(name=tool.name, mode="smooth (15 Dec)", knots=[float(k) for k in kn], degree=3,
               settings=dict(C0=C0, LIFT=LIFT, EXTRA=EXTRA, RISE=RISE, INSIDE=INSIDE, TOP=TOP, SPACING=SPACING, Y0=Y0),
               sections=secs, rail_corner=rail, line_leaves_body_y=round(float(y_exit), 2))
    return out


def main():
    name = sys.argv[1]; tool = Tool(name); out = build(tool)
    path = os.path.join(OUT, f"{name}_smoothsections.json"); json.dump(out, open(path, "w"))
    s = out["sections"]
    print(json.dumps(dict(sections=len(s), y=[s[0]["y"], s[-1]["y"]], control_points_each=len(s[0]["floor"]),
                          rail_points=len(out["rail_corner"]["points"]), fit_err_in_body_max=max(x["fit_err_mm"] for x in s), file=os.path.relpath(path, ROOT))))


if __name__ == "__main__":
    main()
