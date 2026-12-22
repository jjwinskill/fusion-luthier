# Smooth the ridge below the crease (v2): scoop + the round-over it runs into. z of control points only.
import numpy as np, sys, re
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from surf import *; from chk_curve import curve
from rim import nearest, normal
from scipy.interpolate import LinearNDInterpolator, RegularGridInterpolator, make_interp_spline, interp1d
from scipy import ndimage as nd, sparse as sp
from scipy.sparse.linalg import spsolve
from scipy.spatial import cKDTree
SC,DM,RO,LW=surface(24),surface(15),surface(19),surface(16)
Y0,Y1=126.0,80.0; LMAX=54.0; h=1.0; S0=-14.0
sm=lambda q:(lambda q:q*q*q*(10-15*q+6*q*q))(np.clip(q,0,1))
u=np.linspace(*SC['U'][[0,-1]],700); v=np.linspace(*SC['V'][[0,-1]],900); Q=ev(SC,u,v).reshape(-1,3)
D=ev(DM,np.linspace(*DM['U'][[0,-1]],700),np.linspace(*DM['V'][[0,-1]],700)).reshape(-1,3)
xs=np.arange(-165,-20+h/2,h); ys=np.arange(-75,170+h/2,h); X,Y=np.meshgrid(xs,ys)
Hs=LinearNDInterpolator(Q[:,:2],Q[:,2])(X,Y); Hd=LinearNDInterpolator(D[:,:2],D[:,2])(X,Y)
def ecurve(i,n):
    C,kn=curve(refs(ents[i])[2]); return C(np.linspace(kn[0],kn[-1],n))
R=ecurve(1328,1500); T1=ecurve(1430,20); T2=ecurve(1431,120)
if np.linalg.norm(T2[0]-R[-1])>1: T2=T2[::-1]
if np.linalg.norm(T1[0]-R[-1])>1e-3: T1=T1[::-1]
R=R if R[0,1]>R[-1,1] else R[::-1]
def even(P,st=0.05):
    a=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; k=np.r_[True,np.diff(a)>1e-9]; m=int(a[-1]/st)+2
    return np.c_[tuple(np.interp(np.linspace(0,a[-1],m),a[k],P[k,c]) for c in range(3))]
R,T1,T2=ecurve(1328,20000),ecurve(1430,200),ecurve(1431,2000)
R=R if R[0,1]>R[-1,1] else R[::-1]; T1=T1 if np.linalg.norm(T1[0]-R[-1])<np.linalg.norm(T1[-1]-R[-1]) else T1[::-1]; T2=T2 if np.linalg.norm(T2[0]-T1[-1])<np.linalg.norm(T2[-1]-T1[-1]) else T2[::-1]
R,T1,T2=even(R),even(T1),even(T2); nT=len(R)+len(T1)-1
RR=np.r_[R,T1[1:],T2[1:]]                       # ridge from the armpit down through the round-over
s=np.r_[0,np.cumsum(np.hypot(*np.diff(RR[:,:2],axis=0).T))]
tn=np.gradient(RR[:,:2],s,axis=0); tn=nd.gaussian_filter1d(tn,30,axis=0); tn/=np.linalg.norm(tn,axis=1)[:,None]; nh=np.c_[tn[:,1],-tn[:,0]]; nh*=np.sign(-nh[:,0])[:,None]
tree=cKDTree(RR[:,:2])
def coords(P):
    d,i=tree.query(P); a=((P-RR[i,:2])*nh[i]).sum(1); return np.where(d<2,a,d*np.sign(a)),i
sg,ix=coords(np.c_[X.ravel(),Y.ravel()]); sg=sg.reshape(X.shape); ix=ix.reshape(X.shape); yr=RR[ix,1]
# rim curve = inner edge of the round-over
rim=[]
for i in range(1448,1478):
    rim.append(ecurve(i,60))
rim=np.concatenate(rim); rt=cKDTree(rim[:,:2]); avail=rt.query(R[:,:2])[0]
Lr=5+(LMAX-5)*sm((122-R[:,1])/(122-58)); L=np.minimum(Lr,np.maximum(avail-1.5,1)); L=nd.gaussian_filter1d(L,60); L=np.r_[L,np.full(len(RR)-len(R),L[-1])]
Lf=L[ix]
inside=(sg>0)&(sg<Lf)&(Y<150)&(yr>-46)&~np.isnan(Hs)
Hfix=np.where(sg<=0,Hd,nd.gaussian_filter(np.where(np.isnan(Hs),Hd,Hs),2.0))
ny,nx=X.shape; N=nx*ny; I=np.arange(N).reshape(ny,nx)
def dop(k):
    ky,kx=k.shape; base=I[:ny-ky+1,:nx-kx+1].ravel(); r=np.arange(base.size); A=sp.csr_matrix((r.size,N))
    for a in range(ky):
        for b in range(kx):
            if k[a,b]: A=A+sp.csr_matrix((np.full(r.size,k[a,b]),(r,base+a*nx+b)),shape=(r.size,N))
    return A
d1=np.array([[-1,1.]]); d2=np.array([[1,-2,1.]]); d3=np.array([[-1,3,-3,1.]])
E=sum(w*(A.T@A) for w,A in ((w,dop(k)) for w,k in [(1,d3),(1,d3.T),(3,d2.T@d1),(3,d1.T@d2)]))
ins=inside.ravel(); fx=np.nan_to_num(Hfix.ravel()); sol=spsolve(E[ins][:,ins].tocsc(),-E[ins][:,~ins]@fx[~ins]); Hn=fx.copy(); Hn[ins]=sol; Hn=Hn.reshape(ny,nx)
Tn=RegularGridInterpolator((ys,xs),Hn,method='cubic',bounds_error=False,fill_value=np.nan)
FAR=lambda n,l: sm((l-n)/np.minimum(16,l*0.6))
# slope step J across the ridge, from the surfaces themselves
def slope(Sf,p):
    q,_=nearest(Sf,p); n=normal(Sf,q); return -n[:2]/n[2]
kk=np.r_[np.arange(0,len(R)-20,60),len(R)-1,np.arange(nT+2,len(RR),10)]; J=[]
for k in kk:
    p=RR[k]
    if p[1]>0: J.append(0); continue
    a=slope(SC if k<nT else RO,p); b=slope(DM if k<len(R) else LW,p); J.append(((a-b)*nh[k]).sum())
J=np.array(J); bad=(J<-0.175)|((J>-0.05)&(RR[kk,1]<-1)); J[bad]=np.interp(kk[bad],kk[~bad],J[~bad]); print('slope step near the end:',[(round(float(RR[k,1]),1),round(float(j),3)) for k,j in zip(kk,J) if RR[k,1]<2])
Jf=nd.gaussian_filter1d(np.interp(np.arange(len(RR)),kk,J),12)
# correction profile at S0, scaled down the ridge from there
k0=np.argmin(abs(R[:,1]-S0)); nn=np.linspace(0,L[k0],200); pp=RR[k0,:2]+nh[k0]*nn[:,None]
Hsi=LinearNDInterpolator(Q[:,:2],Q[:,2]); prof=(Tn(pp[:,::-1])-Hsi(pp))*FAR(nn,L[k0]); prof[0]=0; prof=np.nan_to_num(prof)
print('profile at y=%g, width %.1f: slope %.3f vs step %.3f, peak %.3f'%(S0,L[k0],prof[2]/nn[2],-Jf[k0],prof.max()))
J0=-Jf[k0]; pf=make_interp_spline(nn,nd.gaussian_filter1d(np.r_[-prof[1:20][::-1],prof],2,mode='nearest')[19:],k=3)
def dzf(P3):
    """height change at surface points"""
    P=P3[:,:2]; n,i=coords(P); y=RR[i,1]; l=L[i]
    wtop=sm((Y0-y)/(Y0-Y1)); num=np.where(n<l,wtop*np.where(n>0,FAR(n,l),1)*(np.nan_to_num(Tn(P[:,::-1]),nan=0)-P3[:,2]),0); num[np.isnan(Tn(P[:,::-1]))]=0
    m=n*(-Jf[i])/J0; ext=np.where(m>=0,np.where(m<nn[-1],pf(np.clip(m,0,nn[-1])),0),m*pf(0,1))
    b=sm((y-(-26))/(S0-(-26)))
    q=rt.query(P)[0]; out=P3[:,2]<rimz(P)-1e-6
    return np.where(b>0,b*num,0)+(1-b)*ext, q
rimz=lambda P: rim[rt.query(P)[1],2]
def grev(K,d): return np.clip(np.array([K[i+1:i+d+1].mean() for i in range(len(K)-d-1)]),K[0],K[-1])
def move(Sf,extra=None):
    gu,gv=grev(Sf['U'],Sf['du']),grev(Sf['V'],Sf['dv']); G=ev(Sf,gu,gv); z,q=dzf(G.reshape(-1,3)); n,i=coords(G.reshape(-1,3)[:,:2])
    if extra: z=z*extra(G.reshape(-1,3),q)
    z[n<-3]=0
    z=z.reshape(G.shape[:2]); Bu=BSpline(Sf['U'],np.eye(len(gu)),Sf['du'])(gu); Bv=BSpline(Sf['V'],np.eye(len(gv)),Sf['dv'])(gv)
    d=np.linalg.solve(Bv,np.linalg.solve(Bu,z).T).T; d[abs(d)<2e-6]=0; return d
dS=move(SC); dR=move(RO,lambda G,q:(1-sm((q-3.5)/5.0)))
# no change on the round-over above the zone where it runs into the ridge: the scoop's own change must be zero there too
print('scoop: max %.3f min %.3f; round-over: max %.3f min %.3f'%(dS.max(),dS.min(),dR.max(),dR.min()))
new={}
for Sf,d in ((SC,dS),(RO,dR)):
    for a,row in enumerate(Sf['net']):
        for b_,p in enumerate(row):
            if d[a,b_]: new[p]=Sf['P'][a,b_]+[0,0,d[a,b_]]
SC2={**SC,'P':SC['P']+np.dstack([0*dS,0*dS,dS])}; RO2={**RO,'P':RO['P']+np.dstack([0*dR,0*dR,dR])}
# shared edges and corner points
for i in list(range(1448,1489)):
    c=refs(ents[i])[2]; st=ents[c]; g=re.findall(r'\(([^()]*)\)',st[st.index('(')+1:]); cp=refs(g[0]); mu=[int(x) for x in g[1].split(',')]; kn=[float(x) for x in g[2].split(',')]; K=np.repeat(kn,mu); CP=np.array([pt(q) for q in cp])
    gu=grev(K,3); P=BSpline(K,CP,3)(gu); z,q=dzf(P); n,_=coords(P[:,:2]); z[n<-3]=0; d=np.linalg.solve(BSpline(K,np.eye(len(gu)),3)(gu),z); 
    if abs(d).max()<2e-6: continue
    for p,w,dd in zip(cp,CP,d): new[p]=w+[0,0,dd]
    for vtx,k in zip(refs(ents[i])[:2],(0,-1)): new[refs(ents[vtx])[0]]=CP[k]+[0,0,d[k]]
# checks
ang=lambda a,b:np.degrees(np.arccos(min(1,abs(a@b))))
for k in np.r_[[np.argmin(abs(R[:,1]-y)) for y in (150,130,124,118,112,106,100,94,88,82,76,60,40,20,0,-15,-25,-32,-38,-43,-46)],len(R)+8,np.arange(nT+3,len(RR),20)]:
    p=RR[k]; A,A2=(SC,SC2) if k<nT else (RO,RO2); B=DM if k<len(R) else LW; q,_=nearest(A,p); q2,off=nearest(A2,p); qb,_=nearest(B,p)
    print('y %6.1f z %.1f break before %5.2f after %5.2f | off %.4f'%(p[1],p[2],ang(normal(A,q),normal(B,qb)),ang(normal(A2,q2),normal(B,qb)),off))
for i in range(1448,1456):
    P=ecurve(i,7); st=ents[refs(ents[i])[2]]; g=re.findall(r'\(([^()]*)\)',st[st.index('(')+1:]); cp=refs(g[0]); K=np.repeat([float(x) for x in g[2].split(',')],[int(x) for x in g[1].split(',')]); P=BSpline(K,np.array([new.get(q,np.array(pt(q))) for q in cp]),3)(np.linspace(K[0],K[-1],7))
    r=[(nearest(SC2,p),nearest(RO2,p)) for p in P[1:-1:2]]; print('rim edge',i,'off scoop %.4f off round-over %.4f, break %.2f'%(max(a[1] for a,b in r),max(b[1] for a,b in r),max(ang(normal(SC2,a[0]),normal(RO2,b[0])) for a,b in r)))
if len(sys.argv)>1:
    t=open(__import__('os').environ['M09_STEP']).read(); n=[0]
    def rep(m):
        p=int(m[1])
        if p not in new: return m[0]
        n[0]+=1; return "#%d=CARTESIAN_POINT(%s,(%.12f,%.12f,%.12f));"%(p,m[2],*new[p])
    t2=re.sub(r"#(\d+)=CARTESIAN_POINT\(('[^']*'),\s*\([^()]*\)\);",rep,t); open(sys.argv[1],'w').write(t2); print('wrote',sys.argv[1],'to change',len(new),'changed',n[0])
