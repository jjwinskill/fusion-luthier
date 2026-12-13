"""Free stress test for the body (13 Dec): linear elastic finite elements (scikit-fem) with wood modelled as
orthotropic: grain (L) along the body's length (y), radial (R) through the thickness (z, flat-sawn), tangential
(T) across (x). Units: mm, N, MPa.

Material values: USDA Forest Products Laboratory, Wood Handbook (FPL-GTR-282), 12% moisture. Elastic ratios are
the handbook's for sugar maple; for alder, which the ratio table doesn't list, those of yellow-poplar, a similar
light diffuse-porous hardwood. Wood varies 20-30% board to board, so use the results comparatively (against
today's uncarved horn) rather than as absolute guarantees."""
import numpy as np
import scipy.sparse.linalg as spla
from skfem import (MeshTet, Basis, ElementVector, ElementTetP1, ElementTetP2, BilinearForm, asm, condense, solve,
                   LinearForm)
from skfem.helpers import sym_grad

# E_L (MPa), ratios E_R/E_L, E_T/E_L, G_LR/E_L, G_LT/E_L, G_RT/E_L, Poisson nu_LR, nu_LT, nu_RT,
# bending strength MOR (MPa), tension across the grain (MPa), density (g/cm3)
WOODS = {
    "red alder":         dict(EL=9500,  ER=0.092, ET=0.043, GLR=0.075, GLT=0.069, GRT=0.011, nLR=0.318, nLT=0.392, nRT=0.703, MOR=68,  Tperp=2.9, rho=0.41),
    "soft (red) maple":  dict(EL=11300, ER=0.132, ET=0.065, GLR=0.111, GLT=0.063, GRT=0.022, nLR=0.424, nLT=0.476, nRT=0.774, MOR=92,  Tperp=None, rho=0.54),
    "hard (sugar) maple": dict(EL=12600, ER=0.132, ET=0.065, GLR=0.111, GLT=0.063, GRT=0.022, nLR=0.424, nLT=0.476, nRT=0.774, MOR=109, Tperp=None, rho=0.63),
    "isotropic test":    dict(EL=10000, iso=0.3),
}


def stiffness(w):
    """6x6 stiffness in global Voigt order (xx, yy, zz, yz, xz, xy; engineering shear), x = T, y = L, z = R."""
    if "iso" in w:
        E, nu = w["EL"], w["iso"]
        lam = E * nu / ((1 + nu) * (1 - 2 * nu)); mu = E / (2 * (1 + nu))
        C = np.zeros((6, 6)); C[:3, :3] = lam; C[range(3), range(3)] += 2 * mu; C[3, 3] = C[4, 4] = C[5, 5] = mu
        return C
    EL = w["EL"]; ER, ET = w["ER"] * EL, w["ET"] * EL
    GLR, GLT, GRT = w["GLR"] * EL, w["GLT"] * EL, w["GRT"] * EL
    nLR, nLT, nRT = w["nLR"], w["nLT"], w["nRT"]
    # compliance in material axes order (L, R, T, RT, LT, LR)
    S = np.zeros((6, 6))
    S[0, 0], S[1, 1], S[2, 2] = 1 / EL, 1 / ER, 1 / ET
    S[0, 1] = S[1, 0] = -nLR / EL; S[0, 2] = S[2, 0] = -nLT / EL; S[1, 2] = S[2, 1] = -nRT / ER
    S[3, 3], S[4, 4], S[5, 5] = 1 / GRT, 1 / GLT, 1 / GLR
    Cm = np.linalg.inv(S)
    # global (x=T, y=L, z=R): normal order (T, L, R) = material indices (2, 0, 1);
    # shears: yz = L-R (5), xz = T-R (3), xy = T-L (4)
    perm = [2, 0, 1, 5, 3, 4]
    return Cm[np.ix_(perm, perm)]


def voigt(e):
    return [e[0, 0], e[1, 1], e[2, 2], 2 * e[1, 2], 2 * e[0, 2], 2 * e[0, 1]]


def solve_static(points, tets, C, fixed_nodes, loads, order=2):
    """points (n,3) mm, tets (m,4); fixed_nodes: node indices clamped; loads: list of (node_indices, force_vector N)
    spread evenly over the nodes. Returns (basis, displacement u, element stresses (m,6) at centroids)."""
    m = MeshTet(points.T.astype(float), tets.T.astype(np.int64))
    if order == 2:
        m = m  # P2 basis on the linear mesh
    e = ElementVector(ElementTetP2() if order == 2 else ElementTetP1())
    ib = Basis(m, e, intorder=2 if order == 2 else 1)

    @BilinearForm
    def a(u, v, w):
        Eu, Ev = voigt(sym_grad(u)), voigt(sym_grad(v))
        out = 0
        for i in range(6):
            si = sum(C[i, j] * Eu[j] for j in range(6))
            out = out + si * Ev[i]
        return out

    K = asm(a, ib)
    f = np.zeros(K.shape[0])
    nd = ib.nodal_dofs                       # (3, n_vertices) dof indices at mesh vertices
    for nodes, F in loads:
        nodes = np.asarray(nodes)
        for k in range(3):
            f[nd[k, nodes]] += F[k] / len(nodes)
    D = np.concatenate([nd[:, fixed_nodes].ravel()] + ([ib.edge_dofs[:, np.isin(m.edges, fixed_nodes).all(axis=0)].ravel()] if order == 2 else []))
    Kc, fc, x, I = condense(K, f, D=D)
    sol = spla.spsolve(Kc.tocsc(), fc) if Kc.shape[0] < 400000 else spla.cg(Kc, fc, rtol=1e-8, maxiter=20000)[0]
    u = x.copy(); u[I] = sol
    # stresses at element centroids
    cb = Basis(m, e, intorder=1)            # one point per element (centroid for linear tets)
    ue = cb.interpolate(u)
    eps = sym_grad(ue)
    E6 = np.array([np.asarray(v)[:, 0] for v in voigt(eps)])     # (6, m)
    sig = (C @ E6).T
    return ib, u, sig, m


def displacement_at(ib, u, nodes):
    nd = ib.nodal_dofs
    return np.array([u[nd[k, nodes]].mean() for k in range(3)])


def solve_multi(points, tets, C, fixed_nodes, load_sets, order=2):
    """Like solve_static, but assembles and factorises once, then solves every load set (a list of lists of
    (node_indices, force)). Returns (basis, mesh, [ (u, element stresses) per load set ])."""
    import time
    from scipy.sparse.linalg import splu
    t0 = time.time()
    m = MeshTet(points.T.astype(float), tets.T.astype(np.int64))
    e = ElementVector(ElementTetP2() if order == 2 else ElementTetP1())
    ib = Basis(m, e, intorder=2 if order == 2 else 1)
    Cl = C.tolist()

    @BilinearForm
    def a(u, v, w):
        Eu, Ev = voigt(sym_grad(u)), voigt(sym_grad(v))
        out = 0
        for i in range(6):
            si = Cl[i][0] * Eu[0]
            for j in range(1, 6):
                if Cl[i][j] != 0.0:
                    si = si + Cl[i][j] * Eu[j]
            out = out + si * Ev[i]
        return out

    K = asm(a, ib)
    nd = ib.nodal_dofs
    D = [nd[:, fixed_nodes].ravel()]
    if order == 2:
        D.append(ib.edge_dofs[:, np.isin(m.edges, fixed_nodes).all(axis=0)].ravel())
    D = np.unique(np.concatenate(D))
    I = np.setdiff1d(np.arange(K.shape[0]), D)
    Kc = K[I][:, I].tocsc()
    t1 = time.time()
    lu = splu(Kc, permc_spec="COLAMD")
    t2 = time.time()
    cb = Basis(m, e, intorder=1)
    out = []
    for loads in load_sets:
        f = np.zeros(K.shape[0])
        for nodes, F in loads:
            nodes = np.asarray(nodes)
            for k in range(3):
                f[nd[k, nodes]] += F[k] / len(nodes)
        u = np.zeros(K.shape[0]); u[I] = lu.solve(f[I])
        eps = sym_grad(cb.interpolate(u))
        E6 = np.array([np.asarray(v)[:, 0] for v in voigt(eps)])
        out.append((u, (C @ E6).T))
    print(f"   [{K.shape[0]} dofs: assemble {t1 - t0:.0f} s, factorise {t2 - t1:.0f} s, {len(load_sets)} solves {time.time() - t2:.0f} s]", flush=True)
    return ib, m, out
