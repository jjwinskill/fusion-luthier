import sys, json, copy
RUN="~/Documents/ci-sandbox/guitar-offset-fly/runs/2026-10-25-offset-fly"
sys.path.insert(0, RUN+"/editor"); sys.path.insert(0, RUN+"/template")
import extra
d=json.load(open(RUN+"/editor/edits/og_revisited_2_echo.json"))
L=d["landmarks"]
L["mouth_bass"].update(y=-240.0, dir=144.0, tension=0.9)
L["mouth_treble"].update(dir=-102.0, tension=0.9)
n=d["hardware"]["neck"]
n.pop("tongue_end_r", None)
n.update(tongue_shape="arc", tongue_tip_y=-248.3, tongue_apex_x=-10.0, screws=copy.deepcopy(extra.ARC_DEFAULT))
d["name"]="og_revisited_2 final: echoed bass horn, NiteFly heel arc"
json.dump(d,open("final_candidate.json","w"),indent=1)
a=extra.analyse(d)
nk=a["neck"]
print("pass",a["pass"],a["gate_fails"],a["brief_fails"]); print("warn",a["warnings"])
print("size",a["width"],a["height"],"horn",{s:(a["horn"][s] or {}).get("index") for s in ("bass","treble")})
print("neck",nk["verdict"],nk["heel_mm"],"under",nk["wood_under_pocket_mm"])
for s in nk["screws"]: print("  ",s)
e=extra.analyse(json.load(open(RUN+"/editor/edits/og_revisited_2_echo.json")))
print("echo horn",{s:(e["horn"][s] or {}).get("index") for s in ("bass","treble")}, "size",e["width"],e["height"], e["neck"]["heel_mm"])
