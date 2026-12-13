"""Check the solver against beam theory: a 200 x 40 x 40 mm cantilever along y, 100 N down at the tip."""
import sys, numpy as np, gmsh
sys.path.insert(0, "~/Documents/ci-sandbox/guitar-offset-fly/runs/2026-10-25-offset-fly/drawings/strength")
import fea
L, b, h, P = 200.0, 40.0, 40.0, 100.0
gmsh.initialize(); gmsh.option.setNumber("General.Terminal", 0)
gmsh.model.occ.addBox(0, 0, 0, b, L, h); gmsh.model.occ.synchronize()
gmsh.option.setNumber("Mesh.MeshSizeMax", 6.0); gmsh.model.mesh.generate(3)
_, coords, _ = gmsh.model.mesh.getNodes(); pts = coords.reshape(-1, 3)
et, tags, conn = gmsh.model.mesh.getElements(3); tets = conn[0].reshape(-1, 4).astype(int) - 1
gmsh.finalize()
# gmsh node tags are 1..n in order here
fixed = np.where(pts[:, 1] < 1e-6)[0]; tip = np.where(pts[:, 1] > L - 1e-6)[0]
I = b * h ** 3 / 12
for name in ("isotropic test", "red alder"):
    C = fea.stiffness(fea.WOODS[name])
    ib, u, sig, m = fea.solve_static(pts, tets, C, fixed, [(tip, np.array([0, 0, -P]))])
    d = fea.displacement_at(ib, u, tip)[2]
    EL = fea.WOODS[name]["EL"]
    G = EL / 2.6 if name.startswith("iso") else fea.WOODS[name]["GLR"] * EL
    beam = P * L ** 3 / (3 * EL * I) + P * L / (5 / 6 * G * b * h)          # bending + shear (Timoshenko)
    root = (m.p[1, m.t].mean(axis=0) < 15) & (m.p[1, m.t].mean(axis=0) > 5)
    smax = np.abs(sig[root, 1]).max()
    print(f"{name}: tip deflection FEA {abs(d):.4f} mm vs beam theory {beam:.4f} ({abs(d)/beam - 1:+.1%}); "
          f"bending stress near the root FEA {smax:.2f} MPa vs {6 * P * (L - 10) / (b * h * h):.2f} MPa at 10 mm out; {len(pts)} nodes")
