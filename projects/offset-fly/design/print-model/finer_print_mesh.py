"""Refine the body print file's top so it follows the exact surface (22 Dec 2026).

The 3D Builds export left long straight triangle edges on the carved top (up to 0.045 mm off along the old ridge line,
at full size), enough to show a faint trace of the line under side light. This splits those triangles and puts each new
point on the exact surface of the STEP file. No existing point moves, so the plate position and every other face stay as they were.

    python finer_print_mesh.py body_full_size.step 1_body.3mf out.3mf      (needs build123d, numpy; about 90 seconds)
"""
import re, sys, time, zipfile
from concurrent.futures import ProcessPoolExecutor
import numpy as np

SCALE, TURN = 0.8, np.radians(252.5)   # print size; how the body is turned on the plate
TOL, SHORTEST = 0.006, 0.6             # mm at full size: allowed miss, and the shortest edge worth splitting
Z_OF = None

def load(step):
    """vertical lookup onto the body's upper faces"""
    global Z_OF
    from build123d import import_step, Compound
    from OCP.IntCurvesFace import IntCurvesFace_ShapeIntersector
    from OCP.gp import gp_Lin, gp_Pnt, gp_Dir
    body = import_step(step); up = [f for f in body.faces() if f.bounding_box().max.Z > 30 and f.area > 50]
    hit = IntCurvesFace_ShapeIntersector(); hit.Load(Compound(up).wrapped, 1e-6)
    def z_of(x, y):
        hit.Perform(gp_Lin(gp_Pnt(float(x), float(y), 0), gp_Dir(0, 0, 1)), 0, 60)
        return max((hit.Pnt(i).Z() for i in range(1, hit.NbPnt() + 1)), default=np.nan)
    Z_OF = z_of; return body.bounding_box()

def cast(Q): return [Z_OF(*q) for q in Q]
def open_edges(T):
    E = np.sort(np.r_[T[:, :2], T[:, 1:], T[:, [2, 0]]], axis=1); return int((np.unique(E, axis=0, return_counts=True)[1] != 2).sum())

def main(step, src, dst):
    t0 = time.time(); z = zipfile.ZipFile(src); xml = z.read('3D/3dmodel.model').decode()
    V = np.array([[float(a) for a in q] for q in re.findall(r'<vertex x="([^"]+)" y="([^"]+)" z="([^"]+)"', xml)])
    T = np.array([[int(a) for a in q] for q in re.findall(r'<triangle v1="(\d+)" v2="(\d+)" v3="(\d+)"', xml)]); n0, nt = len(V), len(T)
    bb = load(step); M = np.array([[np.cos(TURN), np.sin(TURN)], [-np.sin(TURN), np.cos(TURN)]]); W = V[:, :2] / SCALE @ M
    t = np.array([(bb.min.X + bb.max.X) / 2, (bb.min.Y + bb.max.Y) / 2]) - (W.min(0) + W.max(0)) / 2
    P = np.c_[W + t, V[:, 2] / SCALE]; on_top = np.full(n0, -1.0); done = set()
    print(f'start: {n0} points, {nt} triangles, open edges {open_edges(T)}', flush=True)
    with ProcessPoolExecutor(8, initializer=load, initargs=(step,)) as pool:
        look = lambda Q: np.array([v for r in pool.map(cast, [Q[i:i + 400] for i in range(0, len(Q), 400)]) for v in r])
        for turn in range(6):
            N = np.cross(P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]]); A = np.maximum(np.linalg.norm(N, axis=1), 1e-12); nz = N[:, 2] / A
            U = T[(nz > 0.6) & (nz < 0.9999999) & (P[T][:, :, 2].min(1) > 24)]   # the carved top: not walls, not flat floors
            E = np.unique(np.sort(np.r_[U[:, :2], U[:, 1:], U[:, [2, 0]]], axis=1), axis=0)
            E = E[np.linalg.norm(P[E[:, 0]] - P[E[:, 1]], axis=1) > SHORTEST]; E = np.array([q for q in E.tolist() if tuple(q) not in done])
            if not len(E): break
            new = np.unique(E); new = new[on_top[new] < 0]
            if len(new): on_top[new] = np.nan_to_num(abs(look(P[new, :2]) - P[new, 2]), nan=9) < 0.02
            E = E[(on_top[E[:, 0]] == 1) & (on_top[E[:, 1]] == 1)]; done.update(map(tuple, E.tolist()))
            mid = (P[E[:, 0]] + P[E[:, 1]]) / 2; h = look(mid[:, :2]); miss = np.nan_to_num(abs(h - mid[:, 2])); s = (miss > TOL) & (miss < 0.3)
            print(f'round {turn}: {len(E)} edges checked, {s.sum()} split, {time.time() - t0:.0f} s', flush=True)
            if not s.any(): break
            at = {tuple(q): len(P) + n for n, q in enumerate(E[s].tolist())}; P = np.vstack([P, np.c_[mid[s, :2], h[s]]]); on_top = np.r_[on_top, np.ones(s.sum())]
            get = lambda a, b: at.get((a, b) if a < b else (b, a)); out = []
            for a, b, c in T.tolist():
                x, y, w = get(a, b), get(b, c), get(c, a); n = sum(q is not None for q in (x, y, w))
                if n == 0: out.append((a, b, c)); continue
                if n == 3: out += [(a, x, w), (x, b, y), (w, y, c), (x, y, w)]; continue
                while x is None or (n == 2 and y is None): a, b, c = b, c, a; x, y, w = y, w, x
                out += [(a, x, c), (x, b, c)] if n == 1 else [(x, b, y), (a, x, y), (a, y, c)]
            T = np.array(out)
    Q = np.c_[((P[n0:, :2] - t) @ M.T) * SCALE, P[n0:, 2] * SCALE]
    verts = ''.join(re.findall(r'<vertex [^>]*/>', xml)) + ''.join('<vertex x="%.5f" y="%.5f" z="%.6f"/>' % tuple(q) for q in Q)
    tris = ''.join('<triangle v1="%d" v2="%d" v3="%d"/>' % tuple(q) for q in T)
    xml = re.sub(r'<vertices>.*</vertices>', lambda m: '<vertices>' + verts + '</vertices>', xml, flags=re.S)
    xml = re.sub(r'<triangles>.*</triangles>', lambda m: '<triangles>' + tris + '</triangles>', xml, flags=re.S)
    with zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED) as o:
        for n in z.namelist():
            d = z.read(n)
            if n == '3D/3dmodel.model': d = xml
            if n == 'Metadata/Slic3r_PE_model.config': d = d.decode().replace(f'lastid="{nt - 1}"', f'lastid="{len(T) - 1}"')
            o.writestr(n, d)
    print(f'end: {len(P)} points, {len(T)} triangles, open edges {open_edges(T)}, {time.time() - t0:.0f} s')

if __name__ == '__main__': main(*sys.argv[1:4])
