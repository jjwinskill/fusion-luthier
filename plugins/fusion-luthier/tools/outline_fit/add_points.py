"""add_points.py [tol_mm]: for each span missing body-profile.dxf by more than tol, add a named point (fit_N) on the
drawing at the worst spot, with the drawing's tangent, into fit-work/design_work.json, after the span's start point."""
import json, math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import deviation as dev3
STATE=os.path.join(dev3.OUTLINE,'fit-work','state.json'); WORK=os.path.join(dev3.OUTLINE,'fit-work','design_work.json')
st=json.load(open(STATE)); names=st['names']; pts=[tuple(p) for p in st['points']]
r=dev3.deviation([tuple(s) for s in st['samples']], names, pts, per_span=True)
print('full check: max %.3f mean %.3f'%(r['max'], r['mean']))
D=dev3.D; n=len(D)
idx=[min(range(n),key=lambda k:(D[k][0]-p[0])**2+(D[k][1]-p[1])**2) for p in pts]
sS,xS=dev3.prep(dev3.densify([tuple(s) for s in st['samples']]))
work=json.load(open(WORK)); ex=work['extra']; lm=work['landmarks']
anchor_of={e['name']:e['after'] for e in ex}
new=[]; tol=float(sys.argv[1]) if len(sys.argv)>1 else 0.5
for k in range(len(pts)):
    if r['spans'][k] <= tol: continue
    i0=idx[k]; i1=idx[(k+1)%len(pts)]; L=((i1-i0)%n)
    best=None
    for m in range(1, L):
        i=(i0+m)%n; d=dev3.nearest(sS,xS,D[i])
        if best is None or d>best[0]: best=(d,i)
    d,i=best
    a=D[(i-4)%n]; b=D[(i+4)%n]; thf=math.degrees(math.atan2(b[1]-a[1], b[0]-a[0]))
    start=names[k]
    if start=='floor_apex': print('skip: span after floor_apex needs special handling (%.2f mm)'%d); continue
    anchor = start if start in lm else anchor_of[start]
    new.append({'x': round(D[i][0],2), 'y': round(-D[i][1],2), 'dir': round(-thf,1), 'tension': 1.0, 'after': anchor, 'name': None, '_start': start, '_dev': round(d,2)})
# insert into the extra list right after the span's start point (or before the anchor's first extra if the start is a landmark)
count=sum(1 for e in ex if e['name'].startswith('fit_'))
for p in new:
    count+=1; p['name']='fit_%d'%count
    start=p.pop('_start'); dv=p.pop('_dev')
    if start in lm:
        pos=next((j for j,e in enumerate(ex) if e['after']==start), len(ex))
    else:
        pos=next(j for j,e in enumerate(ex) if e['name']==start)+1
    ex.insert(pos, p); print('add', p['name'], 'after', start, 'dev %.2f mm at'%dv, (p['x'],p['y']))
json.dump(work, open(WORK,'w'), indent=1)
print('extra points now:', len(ex))
