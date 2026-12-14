"""deviation.py: distance between a sampled spline and body-profile.dxf, overall and per span between named points."""
import json, math, sys, bisect, os
OUTLINE = os.path.expanduser("~/Documents/dev/fusion-luthier/projects/offset-fly/design/outline")
def dxf_pts(path):
    L=open(path).read().splitlines(); P=[(L[i].strip(),L[i+1].strip()) for i in range(0,len(L)-1,2)]
    k=next(i for i,(c,v) in enumerate(P) if c=='0' and v=='LWPOLYLINE')
    xs=[];ys=[]
    for c,v in P[k:]:
        if c=='0' and v=='ENDSEC': break
        if c=='10': xs.append(float(v))
        if c=='20': ys.append(float(v))
    return list(zip(xs,ys))
D=dxf_pts(__import__('os').path.join(OUTLINE, 'body-profile.dxf'))
def prep(poly):
    s=sorted(poly); return s,[q[0] for q in s]
def nearest(sp,xs,p,w=3.0):
    best=1e18
    while True:
        lo=bisect.bisect_left(xs,p[0]-w); hi=bisect.bisect_right(xs,p[0]+w)
        for q in sp[lo:hi]:
            d=(q[0]-p[0])**2+(q[1]-p[1])**2
            if d<best: best=d
        if best<=w*w or w>600: return math.sqrt(best)
        w*=2
def densify(S,step=0.1):
    out=[]
    for i in range(len(S)):
        a=S[i]; b=S[(i+1)%len(S)]; n=max(1,int(math.hypot(b[0]-a[0],b[1]-a[1])/step))
        out+= [(a[0]+(b[0]-a[0])*k/n, a[1]+(b[1]-a[1])*k/n) for k in range(n)]
    return out
sD,xD=prep(D)
def deviation(S, names=None, pts=None, per_span=False):
    sS,xS=prep(densify(S))
    d1=[nearest(sS,xS,p) for p in D]
    d2=[nearest(sD,xD,p) for p in S]
    res={'max':max(max(d1),max(d2)),'mean':sum(d1)/len(d1)}
    if per_span:
        idx=[min(range(len(D)),key=lambda k:(D[k][0]-p[0])**2+(D[k][1]-p[1])**2) for p in pts]
        n=len(D); spans=[]
        for k in range(len(pts)):
            i0=idx[k]; i1=idx[(k+1)%len(pts)]
            spans.append(max(d1[(i0+m)%n] for m in range(((i1-i0)%n)+1)))
        res['spans']=spans
    return res
if __name__=='__main__':
    T=json.load(open(sys.argv[1]))
    rows=[]
    for k,t in T['trials'].items():
        r=deviation([tuple(s) for s in t['samples']]); rows.append((r['max'],r['mean'],k))
    for r in sorted(rows): print('%-20s max %6.2f  mean %5.2f'%(r[2],r[0],r[1]))
