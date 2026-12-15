"""viewer_data.py: the data for the 3D dome viewer (`tools/dome/viewer/index.html`): one triangle mesh of the body's
outline, and each version's top heights on it, plus the hardware outlines and the crease line draped on each top.

Each version is a grid in `top_grid.py`'s format (Fusion frame: X = x, Y = -y): today's measured top
(`fusion/state/top_grid.json`) or a proposal from `propose.py` (`design/dome/<name>_grid.json`). Heights are read by
bilinear interpolation of the 5 mm grid, which for a top this gentle is within a few thousandths of a millimetre.

Run in the venv with numpy, scipy and shapely:
  $PY viewer_data.py <out.json> "<id>|<name>|<caption>|<grid json>" ...
"""
import sys, os, json
import numpy as np, shapely
from shapely.geometry import Polygon, box, Point
from scipy.spatial import Delaunay, cKDTree

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.abspath(os.path.join(HERE, "..", "..", "..", "..", "projects", "offset-fly"))
sys.path.insert(0, os.path.join(HERE, "..", "outline"))
import hobby

out, specs = sys.argv[1], [a.split("|") for a in sys.argv[2:]]
d = hobby.load(os.path.join(PROJ, "design", "outline", "design.json"))
segs, _ = hobby.ring(d)
dense = np.array([hobby.point(s, j / 400) for s in segs for j in range(400)])
step = np.r_[0, np.cumsum(np.hypot(*np.diff(dense, axis=0).T))]
ring = np.array([dense[np.searchsorted(step, t)] for t in np.arange(0, step[-1], 1.5)])
body = Polygon(ring).buffer(0)
G = 4.0
x0, y0, x1, y1 = body.bounds
gx, gy = np.meshgrid(np.arange(x0, x1, G), np.arange(y0, y1, G))
pts = np.c_[gx.ravel(), gy.ravel()]
inner = body.buffer(-1.2)
pts = pts[shapely.contains_xy(inner, pts[:, 0], pts[:, 1])]
dense = os.environ.get("VIEWER_DENSE_NEAR")              # a json with "crease": 2 mm points over the whole scoop (within 70 mm, bass side)
if dense:
    cr = shapely.LineString(json.load(open(dense))["crease"])
    gx2, gy2 = np.meshgrid(np.arange(x0, x1, 2.0), np.arange(y0, y1, 2.0)); q = np.c_[gx2.ravel(), gy2.ravel()]
    zone = lambda Q: (shapely.distance(cr, shapely.points(Q)) < 70) & (Q[:, 0] < 0)      # the whole scoop, bass side
    q = q[shapely.contains_xy(inner, q[:, 0], q[:, 1]) & zone(q)]
    pts = np.vstack([pts[~zone(pts)], q])
    band = float(os.environ.get("VIEWER_FINE_BAND", "0"))  # mm each side of the crease meshed at 1 mm, the crease itself a row of points
    if band > 0:                                           # (a steep face on 2 mm triangles shades as streaks that aren't there)
        gx3, gy3 = np.meshgrid(np.arange(x0, x1, 1.0), np.arange(y0, y1, 1.0)); q3 = np.c_[gx3.ravel(), gy3.ravel()]
        near = lambda Q: shapely.distance(cr, shapely.points(Q)) < band
        q3 = q3[shapely.contains_xy(inner, q3[:, 0], q3[:, 1]) & near(q3) & (shapely.distance(cr, shapely.points(q3)) > 0.45)]
        on = np.array([cr.interpolate(t).coords[0] for t in np.arange(0, cr.length, 1.0)]); on = on[shapely.contains_xy(inner, on[:, 0], on[:, 1])]
        pts = np.vstack([pts[~near(pts)], q3, on])
V = np.vstack([ring, pts])
tri = Delaunay(V).simplices
cen = V[tri].mean(axis=1)
tri = tri[shapely.contains_xy(body, cen[:, 0], cen[:, 1])]
# orient every triangle counter-clockwise seen from above (design frame)
a, b, c = V[tri[:, 0]], V[tri[:, 1]], V[tri[:, 2]]
cw = ((b[:, 0] - a[:, 0]) * (c[:, 1] - a[:, 1]) - (b[:, 1] - a[:, 1]) * (c[:, 0] - a[:, 0])) < 0
tri[cw] = tri[cw][:, [0, 2, 1]]

def sampler(path):
    g = json.load(open(path))
    xs = np.array(g["xs"]); ys = -np.array(g["ys"])            # design y
    Z = np.array([[np.nan if v is None else v for v in row] for row in g["z"]], float)
    o = np.argsort(ys); ys = ys[o]; Z = Z[o]
    if np.isnan(Z).any():
        good = ~np.isnan(Z); GX, GY = np.meshgrid(xs, ys)
        _, n = cKDTree(np.c_[GX[good], GY[good]]).query(np.c_[GX[~good], GY[~good]]); Z[~good] = Z[good][n]
    from scipy.interpolate import RegularGridInterpolator   # cubic, so the shading shows the shape, not the grid's facets
    ip = RegularGridInterpolator((ys, xs), Z, method="cubic", bounds_error=False, fill_value=None)
    def f(P):
        P = np.atleast_2d(P)
        return ip(np.c_[np.clip(P[:, 1], ys[0], ys[-1]), np.clip(P[:, 0], xs[0], xs[-1])])
    return f

# hardware and the crease, as polylines in the design frame
def rect(x0, y0, x1, y1, r=0):
    g = box(x0 + r, y0 + r, x1 - r, y1 - r).buffer(r) if r else box(x0, y0, x1, y1)
    return np.asarray(g.exterior.coords)
def densify(P, ds=2.0):
    P = np.asarray(P, float); outp = [P[0]]
    for p, q in zip(P[:-1], P[1:]):
        n = max(int(np.hypot(*(q - p)) / ds), 1)
        outp += [p + (q - p) * k / n for k in range(1, n + 1)]
    return np.array(outp)
pocket = box(-28 + 6.35, -400, 28 - 6.35, -176 - 6.35).buffer(6.35).intersection(body)
lines = [("bridge plate", rect(-41.2, -22.85, 47.6, 17.15)),
         ("bridge pickup", rect(-43.6, -62.2, 43.6, -25.8, 4)), ("neck pickup", rect(-43.6, -158.2, 43.6, -121.8, 4)),
         ("neck pocket", np.asarray(pocket.exterior.coords)),
         ("volume", np.asarray(Point(80.0, 15.0).buffer(5.0).exterior.coords)), ("tone", np.asarray(Point(80.0, 62.0).buffer(5.0).exterior.coords)),
         ("toggle", np.asarray(Point(114.6, 38.5).buffer(3.25).exterior.coords))]
L = json.load(open(os.path.join(PROJ, "fusion", "state", "layout_now.json")))
crease = [c for c in L["LAYOUT_crease"]["curves"] if not c["construction"] and c["type"] != "SketchFixedSpline"]
cp = []
for c in crease:                                              # line, arc, line: chain them in order from the arm
    pts_ = [(x, -y) for x, y in c["pts"]]
    cp.append(pts_)
chain = [cp.pop(0)]
while cp:
    end = chain[-1][-1]
    k = min(range(len(cp)), key=lambda i: min(np.hypot(*np.subtract(cp[i][0], end)), np.hypot(*np.subtract(cp[i][-1], end))))
    seg = cp.pop(k)
    if np.hypot(*np.subtract(seg[-1], end)) < np.hypot(*np.subtract(seg[0], end)): seg = seg[::-1]
    chain.append(seg)
lines.append(("crease line", np.array([p for s in chain for p in s])))
lines = [(n, densify(P)) for n, P in lines]

opts = []
for oid, name, cap, path in specs:
    f = sampler(path)
    z = f(V)
    inside_z = z[len(ring):]
    crest = float(z.max())
    opts.append(dict(id=oid, name=name, caption=cap, z=[round(float(v), 2) for v in z],
                     lines={n: [round(float(v) + 0.25, 2) for v in f(P)] for n, P in lines},
                     stats=dict(crest=round(crest, 1), lowest=round(float(z.min()), 1),
                                within1=round(100 * float((inside_z > crest - 1).mean()), 1))))
json.dump(dict(note="offset-fly dome viewer data: design frame (x bass -, y neck -), mm; heights above the back.",
               outline="D-107", made=os.environ.get("VIEWER_MADE", "2026-12-14"), ring_n=len(ring), xy=[round(float(v), 2) for v in V.ravel()],
               tri=[int(v) for v in tri.ravel()], lines=[dict(name=n, xy=[round(float(v), 2) for v in P.ravel()]) for n, P in lines],
               options=opts), open(out, "w"), separators=(",", ":"))
print(out, len(V), "vertices", len(tri), "triangles", os.path.getsize(out) // 1024, "KB")
