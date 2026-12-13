import sys, json, math
RUN="~/Documents/ci-sandbox/guitar-offset-fly/runs/2026-10-25-offset-fly"
sys.path.insert(0, RUN+"/editor"); sys.path.insert(0, RUN+"/template"); sys.path.insert(0, ".")
import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon as MPoly
import extra
from guitarshape import core
from nitefly_ref import EDGE, SCREWS
E0=json.load(open(RUN+"/editor/edits/og_revisited_2_echo.json")); F=json.load(open(RUN+"/editor/edits/og_revisited_2_final.json"))
yr=-185.5
INK="#1d1b18"; MUTE="#8a857c"; PINK="#c2185b"; GREEN="#1a7f37"; FILL="#efe9dd"
def screws(d):
    body=extra.cut_body(d); pat={**extra.pocket_info(d)["screws"]}
    pat={**{"arc":extra.ARC_DEFAULT,"diamond":extra.DIAMOND_DEFAULT}.get(pat.get("type"),extra.SCREWS_DEFAULT),**pat}
    return extra.screw_points(d,pat,body), pat
def neck(ax, y0=-176, y1=-300):
    ax.plot([-28,-28],[y0,y1],color=MUTE,lw=.8,ls=(0,(4,3))); ax.plot([28,28],[y0,y1],color=MUTE,lw=.8,ls=(0,(4,3)))
    ax.plot([-28,28],[y0,y0],color=MUTE,lw=.8,ls=(0,(4,3)))
fig=plt.figure(figsize=(17,11)); gs=fig.add_gridspec(2,2,width_ratios=[1.75,1],hspace=0.12,wspace=0.04)
axs=[fig.add_subplot(gs[0,0]),fig.add_subplot(gs[1,0]),fig.add_subplot(gs[:,1])]
# 1. NiteFly
ax=axs[0]; Ed=np.array([(x,yr-f) for x,f in EDGE])
neck(ax); ax.plot(Ed[:,0],Ed[:,1],color=PINK,lw=2)
for k,(x,f) in SCREWS.items():
    ax.add_patch(Circle((x,yr-f),4.2,color=PINK)); ax.text(x+5.5,yr-f+1.5,k,fontsize=8,color=INK)
ax.annotate("arc peaks 62 mm ahead\nof the rear pair",xy=(-6,yr-61.8),xytext=(-70,-262),fontsize=8,color=INK,arrowprops=dict(arrowstyle='-',color=MUTE,lw=.7))
ax.annotate("bass line still rising\nwhere it meets the neck",xy=(-28.9,yr-54),xytext=(-95,-222),fontsize=8,color=INK,arrowprops=dict(arrowstyle='-',color=MUTE,lw=.7))
ax.annotate("treble line runs up\nalong the neck",xy=(26,yr-25),xytext=(38,-232),fontsize=8,color=INK,arrowprops=dict(arrowstyle='-',color=MUTE,lw=.7))
ax.text(0,-178.5,"neck pocket (dashed): 56 mm wide",ha='center',fontsize=7.5,color=MUTE)
ax.set_title("1  NiteFly heel, traced from back photos of a 2006 NiteFly V4 and a 1998 NFV2 (flipped to the front view)",fontsize=11,loc='left',color=INK)
# 2. before / after
ax=axs[1]
P0=core.outline(E0,2.0); P1=core.outline(F,2.0)
T0=extra.tongue_poly(E0); T1=extra.tongue_poly(F)
ax.plot(P0[:,0],P0[:,1],color=MUTE,lw=1.3,label="echo (before)")
x,y=T0.exterior.xy; ax.plot(x,y,color=MUTE,lw=1,ls=(0,(3,2)))
for n,sx,sy in screws(E0)[0]: ax.add_patch(Circle((sx,sy),2.6,fill=False,ec=MUTE,lw=1))
neck(ax)
ax.plot(P1[:,0],P1[:,1],color=INK,lw=2,label="final (after)")
A=core.sample(extra.heel_arc(F),2.0); A=np.vstack([A,extra.heel_arc(F)[-1][3]]); ax.plot(A[:,0],A[:,1],color=INK,lw=1.6,ls=(0,(4,2)),label="floor edge under the neck (after)")
ax.plot(Ed[:,0],Ed[:,1],color=PINK,lw=1.2,ls=(0,(1,1.5)),label="NiteFly heel (photo trace)")
for n,sx,sy in screws(F)[0]:
    ax.add_patch(Circle((sx,sy),10,fill=False,ec=GREEN,lw=.8,ls=(0,(2,2)))); ax.add_patch(Circle((sx,sy),4.2,color=GREEN))
for nm in ("mouth_bass","mouth_treble"):
    L=F["landmarks"][nm]; ax.plot(L["x"],L["y"],'o',ms=6,mfc='white',mec=INK)
ax.annotate("bass mouth up 12 mm;\nthe cutaway dips, then\nrises into the neck",xy=(-28,-240),xytext=(-98,-205),fontsize=8,color=INK,arrowprops=dict(arrowstyle='-',color=MUTE,lw=.7))
ax.annotate("treble cutaway sweeps\nup into the neck",xy=(34,-195),xytext=(44,-224),fontsize=8,color=INK,arrowprops=dict(arrowstyle='-',color=MUTE,lw=.7))
ax.legend(loc='upper right',fontsize=8.5,frameon=False)
ax.set_title("2  Where the neck meets the body: before and after",fontsize=11,loc='left',color=INK)
for a in axs[:2]:
    a.set_aspect('equal'); a.set_xlim(-105,95); a.set_ylim(-172,-272); a.axis('off')
# 3. back view of the cut body
ax=axs[2]
B=extra.cut_body(F); x,y=B.exterior.xy
ax.add_patch(MPoly(np.c_[-np.array(x),y],closed=True,fc=FILL,ec=INK,lw=1.4))
for n,sx,sy in screws(F)[0]: ax.add_patch(Circle((-sx,sy),4.2,color=GREEN))
ax.add_patch(MPoly([(-28,-176),(28,-176),(28,-345),(-28,-345)],closed=True,fc='#7d766a',alpha=0.18,ec=MUTE,lw=.8,ls=(0,(4,3))))
ax.text(0,-336,"neck (dashed)",ha='center',fontsize=8,color=MUTE)
ax.set_aspect('equal'); x0,y0,x1,y1=B.bounds; ax.set_xlim(-x1-8,-x0+8); ax.set_ylim(y1+8,-350); ax.axis('off')
ax.set_title("3  The body as cut, from the back",fontsize=11,loc='left',color=INK)
pat=screws(F)[1]
fig.text(0.02,0.04,("Final: the bass horn echoing the treble, a 1° neck pitch with the neck square to the body, and the NiteFly heel. "
  "Screws: rear pair 38.1 mm across, 9.5 mm in from the pocket end; front pair 14 mm in from the arc "
  "(bass 14.5 mm and treble 8.8 mm off the centre line).\nAll four are at least 14 mm from an edge; the dashed rings show the 10 mm they need."),fontsize=9.5,color=INK)
fig.savefig(RUN+"/editor/edits/og_revisited_2_final.png",dpi=110,bbox_inches='tight',facecolor='white')
print("ok")
