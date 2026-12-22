import numpy as np, re, sys
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from stp import ents, refs
from scipy.interpolate import BSpline
def pt(i): return [float(v) for v in re.search(r'\(([-\d.E+]+),([-\d.E+]+),([-\d.E+]+)\)',ents[i]).groups()]
def surface(i):
    s=ents[i]; a=s.index('(('); b=s.index('))'); net=[refs(r) for r in s[a:b+1].split('),(')]
    deg=[int(v) for v in re.match(r"B_SPLINE_SURFACE_WITH_KNOTS\('',(\d+),(\d+)",s).groups()]
    g=re.findall(r'\(([^()]*)\)',s[b+2:]); mu,mv=[[int(v) for v in q.split(',')] for q in g[:2]]; ku,kv=[[float(v) for v in q.split(',')] for q in g[2:4]]
    P=np.array([[pt(q) for q in r] for r in net])
    return dict(net=net,P=P,du=deg[0],dv=deg[1],U=np.repeat(ku,mu),V=np.repeat(kv,mv))
def ev(S,u,v,nu=0,nv=0):
    Bu=BSpline(S['U'],np.eye(S['P'].shape[0]),S['du']); Bv=BSpline(S['V'],np.eye(S['P'].shape[1]),S['dv'])
    if nu: Bu=Bu.derivative(nu)
    if nv: Bv=Bv.derivative(nv)
    return np.einsum('ui,ijk,vj->uvk',Bu(u),S['P'],Bv(v),optimize=True)
if __name__=='__main__':
    for k in (15,24):
        S=surface(k); P=S['P']; print(k,P.shape,P.reshape(-1,3).min(0),P.reshape(-1,3).max(0),S['U'][[0,-1]],S['V'][[0,-1]])
    S=surface(24); P=S['P']
    for i in (0,300,600,900,1142): print(i,P[i,::14].round(2).tolist())
    f=ents[2396]; print(f)
    lp=refs(f)[0]; el=ents[refs(ents[lp])[0]]; print(el)
    for oe in refs(el):
        ec=refs(ents[oe])[-1] if ents[oe].startswith('ORIENTED') else oe
        e=ents[ec]; r=refs(e); print(oe,ec,pt(refs(ents[r[0]])[0]),pt(refs(ents[r[1]])[0]),ents[r[2]][:60])
        users=[i for i,x in ents.items() if x.startswith('ORIENTED_EDGE') and '#%d,'%ec in x]
        print('   used by',users)
