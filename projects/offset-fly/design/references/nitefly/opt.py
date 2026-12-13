import sys, json, math, copy
sys.path.insert(0,'.')
from heelarc import *
from nitefly_ref import EDGE
from scipy.optimize import minimize
d0=json.load(open(RUN+"/editor/edits/og_revisited_2_echo.json"))
yr=-185.5
E=np.array([(x,yr-f) for x,f in EDGE]); Eline=LineString(E[2:13])   # the arc part under/near the neck
def build(v):
    mb_y, mb_dir, mb_t, mt_dir, mt_t, ax = v
    d=copy.deepcopy(d0); L=d["landmarks"]
    L["mouth_bass"].update(y=float(mb_y), dir=float(mb_dir), tension=float(mb_t)); L["mouth_treble"].update(dir=float(mt_dir), tension=float(mt_t))
    return d, ax
def chain_of(d, ax, tip=-248.3):
    segs=core.segments(d); arc=heel_arc(d,ax,tip,1.0)
    return [segs[-2]]+arc+[segs[0]], arc
def cost(v, verbose=False):
    if not (0.9<=v[2]<=3 and 0.9<=v[4]<=3): return 1e3
    d,ax=build(v); ch,arc=chain_of(d,ax)
    P=core.sample(ch,3.0); P=np.vstack([P,ch[-1][3]])
    k=curvature(P)[2:-2]
    dk=np.diff(k)
    fair=np.mean(dk**2)*1e4
    peak=max(0,np.abs(k).max()-0.08)**2*1e3
    A=core.sample(arc,2.0); dev=np.mean([Eline.distance(Point(p)) for p in A])
    sc=np.sum(np.diff(np.sign(np.where(abs(k)<2e-3,0,k)))!=0)
    c=fair+peak+0.3*dev**2+ (5*(sc-2) if sc>2 else 0)
    if verbose: print(f"fair {fair:.3f} peak {np.abs(k).max():.3f} dev {dev:.2f} sc {sc} -> {c:.3f}")
    return c
best=None
for x0 in ([-239,142,1.2,-105,1.2,-6],[-238,145,1.0,-110,1.0,-6],[-240,140,1.5,-100,1.5,-4]):
    r=minimize(cost,x0,method='Nelder-Mead',options=dict(maxiter=1500,xatol=0.05,fatol=1e-4))
    print([round(t,2) for t in r.x]); cost(r.x,True)
    if best is None or r.fun<best.fun: best=r
json.dump([float(t) for t in best.x],open('best.json','w'))
