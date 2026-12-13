import sys, json, math
RUN="~/Documents/ci-sandbox/guitar-offset-fly/runs/2026-10-25-offset-fly"
sys.path.insert(0, RUN+"/editor"); sys.path.insert(0, RUN+"/template")
import numpy as np, ezdxf
from shapely.geometry import Polygon
import extra
from guitarshape import core
doc=ezdxf.readfile(RUN+"/editor/edits/og_revisited_2_final/body-profile.dxf")
pl=[e for e in doc.modelspace() if e.dxftype()=="LWPOLYLINE"][0]
P=np.array([(x,-y) for x,y,*_ in pl.get_points()])
print("profile pts",len(P),"bounds",P.min(0).round(1),P.max(0).round(1))
# turning angle at each vertex, report the sharpest within 30 mm of the mouths
v1=P-np.roll(P,1,0); v2=np.roll(P,-1,0)-P
ang=np.degrees(np.arctan2(v1[:,0]*v2[:,1]-v1[:,1]*v2[:,0],(v1*v2).sum(1)))
for nm,(mx,my) in {"mouth_bass":(-28,-240),"mouth_treble":(28,-201.77)}.items():
    m=np.hypot(P[:,0]-mx,P[:,1]-my)<6
    i=np.argmax(abs(ang)*m); print(nm,"sharpest turn within 6 mm:",round(ang[i],2),"deg at",P[i].round(2), " seg len", round(float(np.hypot(*v1[i])),2))
d=json.load(open(RUN+"/editor/edits/og_revisited_2_final.json"))
print("lock:", d.get("outline_lock",{}).get("by"))
a=json.load(open(RUN+"/editor/edits/og_revisited_2_final/check.json")); print(a["pass"], a["brief_fails"], a["neck"]["verdict"])
