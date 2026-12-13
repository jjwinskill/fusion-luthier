"""Clean up the first fit (fly_gold_fit_raw.json) against the patched outline. Writes fly_gold_fit.json.

Steps, in order (each one checked on the photo with overlay.py):
1. Drop the knot that sat in the old mask's notch under the bass horn, then refit everything,
   adding a point at the worst spot each round, until the armpit is within 1 mm (or 4 rounds).
2. Bass armpit: put a knot on the rounded corner below the horn (one knot can't turn that corner
   without a kink) and refit the knots around it.
3. Treble side: the raw fit had three knots within 2.5 mm chasing a dark wood-grain line, which
   left a small spur. Drop them, refit, then add one knot on the S-bend below the treble waist.
   That fit uses the 97th percentile instead of the worst point, so the grain line can't pull it.
"""
import json, sys, time, math, copy, os
import numpy as np
sys.path.insert(0, "~/Documents/ci-sandbox/guitar-offset-fly/runs/2026-10-25-offset-fly/template")
from guitarshape import core, fit
from guitarshape.fit import _pack, _unpack, resample
from scipy.spatial import cKDTree
from scipy.optimize import minimize

T = json.load(open("fly_gold_outline.json"))
REF_RAW = np.array(T["outline"])
REF = resample(REF_RAW, 1.0)
TREE = cKDTree(REF)


def box_of(bx):
    x0, x1, y0, y1 = bx
    return REF[(REF[:, 0] > x0) & (REF[:, 0] < x1) & (REF[:, 1] > y0) & (REF[:, 1] < y1)]


ARMPIT = (-1e9, -80, -300, -120)      # mm, guitarshape frame
TREBLE = (90, 200, -140, 80)


def local_fit(d0, free, bx, robust=False):
    rb = box_of(bx)
    x0, names = _pack(d0)
    mask = np.zeros(len(x0), bool)
    for n in free:
        i = names.index(n)
        mask[4 * i:4 * i + 4] = True

    def build(z):
        x = x0.copy(); x[mask] = z
        return _unpack(x, names, d0)

    def loss(z):
        try:
            pts = core.outline(build(z), per_mm=1.5)
        except Exception:
            return 1e6
        t = cKDTree(pts)
        db, _ = t.query(rb)
        da, _ = TREE.query(pts); dr, _ = t.query(REF)
        dall = np.r_[da, dr]
        worst = np.percentile(db, 97) if robust else db.max()
        return float(dall.mean() + 0.5 * np.percentile(dall, 95) + db.mean() + 0.5 * worst)

    res = minimize(loss, x0[mask], method="Powell", options={"maxiter": 8000, "xtol": 1e-2, "ftol": 1e-5})
    return build(res.x)


def err(d, bx):
    dd, _ = cKDTree(core.outline(d, per_mm=2)).query(box_of(bx))
    return dd.mean(), dd.max()


def knot_on_ref(near, travel_neg_y=None):
    """A knot on the traced edge nearest `near`, pointing along it."""
    _, i = TREE.query(near)
    p = REF[i]; t = REF[(i + 4) % len(REF)] - REF[i - 4]
    ang = math.degrees(math.atan2(t[1], t[0]))
    if travel_neg_y is not None and (t[1] > 0) == travel_neg_y:
        ang += 180
    return {"x": round(float(p[0]), 2), "y": round(float(p[1]), 2), "dir": round(ang, 1), "tension": 1.0}


d = json.load(open("fly_gold_fit_raw.json"))
d["extra"] = [e for e in d["extra"] if e["name"] != "detail_2"]
print("start:", fit.compare(d, REF_RAW), "armpit mean/max %.2f/%.2f" % err(d, ARMPIT), flush=True)

# 1
for r in range(4):
    t = time.time()
    d, _ = fit.fit(d, REF_RAW, iters=6000)
    c = fit.compare(d, REF_RAW); pm, px = err(d, ARMPIT)
    print(f"round {r}: {len(d['extra'])} extra, {time.time() - t:.0f}s, {c}, armpit {pm:.2f}/{px:.2f}", flush=True)
    if r == 3 or (px <= 1.0 and c["visible_hausdorff"] <= 3.0 and c["mean"] <= 0.6):
        break
    d = fit.add_point_at_worst(d, REF_RAW)
under = [e["name"] for e in d["extra"] if e["after"] == "shoulder_bass"]
d = local_fit(d, ["shoulder_bass", *under, "waist_bass"], ARMPIT)

# 2
sb = d["landmarks"]["shoulder_bass"]
corner = knot_on_ref([sb["x"], sb["y"]])
if math.cos(math.radians(corner["dir"])) < 0:      # shoulder -> waist runs toward +x
    corner["dir"] = round(corner["dir"] + 180, 1)
corner.update(after="shoulder_bass", name="pit_corner")
first = next(i for i, e in enumerate(d["extra"]) if e["after"] == "shoulder_bass")
d["extra"].insert(first, corner)
under = [e["name"] for e in d["extra"] if e["after"] == "shoulder_bass"]
d = local_fit(d, ["shoulder_bass", *under, "waist_bass"], ARMPIT)
print("armpit mean/max %.2f/%.2f" % err(d, ARMPIT), flush=True)
# that leaves shoulder_bass 1.5 mm from the corner knot (two dots on top of each other in the
# editor): slide it 12 mm back up the horn's outer edge, hold it there, and refit around it
c = d["extra"][first]
_, ic = TREE.query([c["x"], c["y"]])
step = -1 if REF[(ic - 5) % len(REF)][1] < REF[ic][1] else 1
p = REF[(ic + step * 12) % len(REF)]
d["landmarks"]["shoulder_bass"].update(x=round(float(p[0]), 2), y=round(float(p[1]), 2))
x0, names = _pack(d)
free = {"shoulder_bass": [2, 3], "horn_bass_tip": [2, 3], "waist_bass": [0, 1, 2, 3], **{n: [0, 1, 2, 3] for n in under}}
sel = np.zeros(len(x0), bool)
for n, ks in free.items():
    for k in ks:
        sel[4 * names.index(n) + k] = True
rb = box_of(ARMPIT)


def loss2(z):
    x = x0.copy(); x[sel] = z
    try:
        pts = core.outline(_unpack(x, names, d), per_mm=1.5)
    except Exception:
        return 1e6
    t = cKDTree(pts); db, _ = t.query(rb); da, _ = TREE.query(pts); dr, _ = t.query(REF)
    dall = np.r_[da, dr]
    return float(dall.mean() + 0.5 * np.percentile(dall, 95) + db.mean() + 0.5 * db.max())


res = minimize(loss2, x0[sel], method="Powell", options={"maxiter": 8000, "xtol": 1e-2, "ftol": 1e-5})
xb = x0.copy(); xb[sel] = res.x
d = _unpack(xb, names, d)
print("armpit, shoulder spaced out: mean/max %.2f/%.2f" % err(d, ARMPIT), flush=True)

# 3
d["extra"] = [e for e in d["extra"] if e["after"] != "bout_treble"]
d = local_fit(d, ["bout_treble", "waist_treble"], TREBLE)
d["extra"].append({**knot_on_ref([124.3, -64.8], travel_neg_y=True), "after": "bout_treble", "name": "treble_s"})
d = local_fit(d, ["bout_treble", "treble_s", "waist_treble"], TREBLE, robust=True)
print("treble mean/max %.2f/%.2f (the max is the grain line, ignored)" % err(d, TREBLE), flush=True)

# tidy names: detail_1.. in ring order
for n, k in enumerate([k for k in core.knots(d) if k.name not in core.RING], 1):
    e = next(e for e in d["extra"] if e["name"] == k.name and not e.get("_renamed"))
    e["name"] = f"detail_{n}"; e["_renamed"] = True
for e in d["extra"]:
    e.pop("_renamed")
d["name"] = "Parker Fly (fitted to the gold photo)"
print("final:", fit.compare(d, REF_RAW), "extras:", [(e["name"], e["after"]) for e in d["extra"]])
json.dump(d, open("fly_gold_fit.json", "w"), indent=1)
