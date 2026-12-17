"""dxf_r12.py (runs outside Fusion): write sampled sketch contours as plain R12 DXF, one closed POLYLINE per contour,
one layer per route named by what it is and its depth (e.g. NECK_POCKET_D15.9_PROV, _BACK). Rescued from the 15 Dec
(offset-fly) export run; its input is the JSON of sampled curves a read-only Fusion script writes (see
playbooks/shop/export-package.md, P18 step 4). Usage: python dxf_r12.py out.dxf curves.json[:only] ...
"""
"""Write layered R12 DXFs (closed POLYLINEs, mm) from geom_*.json sampled in Fusion.
usage: write_dxf.py out.dxf geom.json[:SKETCH,SKETCH...] ...   (layer names from LAYERS)"""
import json, math, sys
def fmt(v): s = ("%.4f" % v).rstrip("0").rstrip("."); return s if s not in ("-0", "") else "0"
def D(v): return fmt(v)
def layer_for(name, p):
    t = {"LAYOUT_outline": "OUTLINE_THRU",
         "TOP_neck_pocket": "NECK_POCKET_D%s_PROV" % D(p["pocket_d"]),
         "TOP_pu_neck": "PU_NECK_D%s_PROV" % D(p["pu_d_neck"]),
         "TOP_pu_bridge": "PU_BRIDGE_D%s_PROV" % D(p["pu_d_bridge"]),
         "TOP_wire_well": "WIRE_WELL_D%s_PROV" % D(p["well_d"]),
         "TOP_trem_slot": "TREM_SLOT_D%s_PROV" % D(p["trem_top_d"]),
         "TOP_arm_notch": "ARM_NOTCH_D%s_PROV" % D(p["notch_d"])}
    return t.get(name) or p.get("_layers", {}).get(name)
def chain(curves, tol=0.01):
    cs = [c["pts"] for c in curves]; out = list(cs.pop(0)); worst = 0.0
    while cs:
        e = out[-1]; best = None
        for i, c in enumerate(cs):
            for rev in (False, True):
                s = c[-1] if rev else c[0]; d = math.dist(e[:2], s[:2])
                if best is None or d < best[0]: best = (d, i, rev)
        d, i, rev = best; worst = max(worst, d); c = cs.pop(i)
        out += (c[::-1] if rev else c)[1:]
    gap = math.dist(out[0][:2], out[-1][:2]); worst = max(worst, gap)
    if gap < 1e-3: out.pop()
    return out, worst
def write(path, contours):
    """contours: list of (layer, [(x,y),...])"""
    xs = [p[0] for _, c in contours for p in c]; ys = [p[1] for _, c in contours for p in c]
    layers = []; [layers.append(l) for l, _ in contours if l not in layers]
    L = ["0", "SECTION", "2", "HEADER", "9", "$ACADVER", "1", "AC1009", "9", "$INSUNITS", "70", "4", "9", "$MEASUREMENT", "70", "1",
         "9", "$EXTMIN", "10", fmt(min(xs)), "20", fmt(min(ys)), "30", "0", "9", "$EXTMAX", "10", fmt(max(xs)), "20", fmt(max(ys)), "30", "0",
         "0", "ENDSEC", "0", "SECTION", "2", "TABLES",
         "0", "TABLE", "2", "LTYPE", "70", "1", "0", "LTYPE", "2", "CONTINUOUS", "70", "0", "3", "Solid line", "72", "65", "73", "0", "40", "0", "0", "ENDTAB",
         "0", "TABLE", "2", "LAYER", "70", str(len(layers) + 1), "0", "LAYER", "2", "0", "70", "0", "62", "7", "6", "CONTINUOUS"]
    for i, l in enumerate(layers):
        L += ["0", "LAYER", "2", l, "70", "0", "62", str(i % 6 + 1), "6", "CONTINUOUS"]
    L += ["0", "ENDTAB", "0", "ENDSEC", "0", "SECTION", "2", "ENTITIES"]
    for l, c in contours:
        L += ["0", "POLYLINE", "8", l, "66", "1", "10", "0", "20", "0", "30", "0", "70", "1"]
        for x, y in c: L += ["0", "VERTEX", "8", l, "10", fmt(x), "20", fmt(y), "30", "0"]
        L += ["0", "SEQEND", "8", l]
    L += ["0", "ENDSEC", "0", "EOF"]
    open(path, "w", newline="\r\n").write("\n".join(L) + "\n")
if __name__ == "__main__":
    out = sys.argv[1]; contours = []; rep = []
    for arg in sys.argv[2:]:
        f, _, only = arg.partition(":"); g = json.load(open(f)); suffix = g.get("suffix", "")
        for name, info in g["sketches"].items():
            if only and name not in only.split(","): continue
            for lp in info["loops"]:
                lay = lp.get("layer") or (layer_for(name, g["params"]) + suffix)
                pts, gap = chain(lp["curves"])
                contours.append((lay, [(p[0], p[1]) for p in pts]))
                rep.append((lay, len(pts), round(gap, 4), round(info["maxdev_mm"], 4), lp["outer"]))
    write(out, contours)
    for r in rep: print(r)
