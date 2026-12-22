import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from surf import *; from chk_curve import curve
from scipy.optimize import least_squares
def edges(fid):
    out={}
    for b in refs(ents[fid])[:-1]:
        for oe in refs(ents[refs(ents[b])[0]]): out[refs(ents[oe])[-1]]=oe
    return out
faces={i:refs(e)[-1] for i,e in ents.items() if e.startswith('ADVANCED_FACE') and 'B_SPLINE_SURFACE' in ents[refs(e)[-1]]}
for a in (faces if __name__=='__main__' else []):
    print(a,faces[a],len(edges(a)),{b:[c for c in edges(a) if c in edges(b)] for b in faces if b!=a and set(edges(a))&set(edges(b))} if a in(2396,2391,2388,2390,2389) else '')
def nearest(S,p,n=60):
    u=np.linspace(*S['U'][[0,-1]],n*3); v=np.linspace(*S['V'][[0,-1]],n*6); G=ev(S,u,v); d=np.linalg.norm(G-p,axis=2); i,j=np.unravel_index(d.argmin(),d.shape)
    lo=[S['U'][0],S['V'][0]]; hi=[S['U'][-1],S['V'][-1]]
    r=least_squares(lambda q:ev(S,q[:1],q[1:])[0,0]-p,np.clip([u[i],v[j]],np.array(lo)+1e-9,np.array(hi)-1e-9),bounds=(lo,hi),xtol=1e-14,ftol=1e-14,x_scale=[hi[0]-lo[0],hi[1]-lo[1]]); return r.x,np.sqrt(2*r.cost)
def normal(S,q): n=np.cross(ev(S,q[:1],q[1:],1,0)[0,0],ev(S,q[:1],q[1:],0,1)[0,0]); n/=np.linalg.norm(n); return n
if __name__=='__main__':
    sf={k:surface(s) for k,s in faces.items()}
    E=set(edges(2396))
    done=set()
    for a in (2391,2396,2388):
        for b in faces:
            for c in set(edges(a))&set(edges(b)):
                if a==b or c in done: continue
                done.add(c)
                if not ents[refs(ents[c])[2]].startswith('B_SPL'): print('other',c,ents[refs(ents[c])[2]][:40]); continue
                C,kn=curve(refs(ents[c])[2]); P=C(np.linspace(kn[0],kn[-1],5))
                if P[:,0].max()>-95 or P[:,1].max()>-20: continue
                for p in P[::2]:
                    qa,da=nearest(sf[a],p); qb,db=nearest(sf[b],p); m=abs(normal(sf[a],qa)@normal(sf[b],qb)); print(a,b,'edge',c,p.round(2),'break %.2f'%np.degrees(np.arccos(min(1,m))),'off %.4f %.4f'%(da,db))
