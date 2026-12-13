import json, sys, time, copy
import numpy as np
sys.path.insert(0, "~/Documents/ci-sandbox/guitar-offset-fly/runs/2026-10-25-offset-fly/template")
from guitarshape import core, fit
RUN = "~/Documents/ci-sandbox/guitar-offset-fly/runs/2026-10-25-offset-fly"
T = json.load(open("fly_gold_outline.json"))
ref = np.array(T["outline"]); mouth = [tuple(p) for p in T["mouth"]]
seed = core.load(f"{RUN}/seeds/parker_fly.json")
named = fit.landmarks_from_outline(ref, mouth=mouth)
d = copy.deepcopy(seed)
for k, v in named.items():
    if k in d["landmarks"]:
        d["landmarks"][k]["x"], d["landmarks"][k]["y"] = float(v["x"]), float(v["y"])
d["landmarks"]["mouth_bass"].update(x=mouth[0][0], y=mouth[0][1]); d["landmarks"]["mouth_treble"].update(x=mouth[1][0], y=mouth[1][1])
d["extra"] = []
print("seed:", fit.compare(d, ref))
best = None
for round_ in range(6):
    t = time.time()
    d, loss = fit.fit(d, ref, iters=6000)
    c = fit.compare(d, ref)
    print(f"round {round_}: {len(d.get('extra', []))} extra points, {time.time()-t:.0f}s, {c}", flush=True)
    best = copy.deepcopy(d)
    json.dump(best, open("fly_gold_fit_raw.json", "w"), indent=1)
    if c["visible_hausdorff"] <= 3.0 and c["mean"] <= 1.0:
        break
    d = fit.add_point_at_worst(d, ref)
