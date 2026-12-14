"""bends.py: where an outline changes bending direction (ignoring near-straight stretches), on a 2 mm resample.
Used to compare the Fusion spline with body-profile.dxf (P34 step 5's comb rule, numerically)."""
import math
def resample(poly, step=2.0):
    out=[poly[0]]; acc=0; n=len(poly)
    for i in range(1,n+1):
        a=poly[i-1]; b=poly[i%n]; L=math.hypot(b[0]-a[0],b[1]-a[1])
        while acc+L>=step:
            t=(step-acc)/L; a=(a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t); out.append(a); L=math.hypot(b[0]-a[0],b[1]-a[1]); acc=0
        acc+=L
    return out
def bends(poly, thr=1/3000, k=3):
    R=resample(poly); n=len(R); c=[]
    for i in range(n):
        a=R[(i-k)%n]; b=R[i]; e=R[(i+k)%n]
        ab=math.dist(a,b); be=math.dist(b,e); ae=math.dist(a,e)
        cr=(b[0]-a[0])*(e[1]-b[1])-(b[1]-a[1])*(e[0]-b[0])
        c.append(2*cr/(ab*be*ae) if ab*be*ae else 0)
    sg=[(i,1 if v>thr else -1) for i,v in enumerate(c) if abs(v)>thr]
    return [R[sg[j][0]] for j in range(len(sg)) if sg[j][1]!=sg[j-1][1]]
