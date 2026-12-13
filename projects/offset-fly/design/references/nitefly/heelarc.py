import sys, json, math, copy
RUN="~/Documents/ci-sandbox/guitar-offset-fly/runs/2026-10-25-offset-fly"
sys.path.insert(0, RUN+"/editor"); sys.path.insert(0, RUN+"/template")
import numpy as np
from guitarshape import core
from shapely.geometry import Polygon, Point, LineString

def heel_arc(d, apex_x, tip, ten=1.0):
    segs = core.segments(d)
    mb = segs[0][0]; mt = segs[-2][3]
    dmb = math.atan2(*(segs[0][1]-segs[0][0])[::-1])       # outline leaves mouth_bass this way
    dmt = math.atan2(*(segs[-2][3]-segs[-2][2])[::-1])     # outline arrives at mouth_treble this way
    A = np.array([apex_x, tip]); dA = math.pi
    out = []
    for z0, a0, z1, a1 in ((mt, dmt, A, dA), (A, dA, mb, dmb)):
        ch = z1 - z0; L = float(np.hypot(*ch)); ang = math.atan2(ch[1], ch[0])
        th = core._wrap(a0 - ang); ph = core._wrap(ang - a1)
        r0 = core._hobby_rho(th, ph) / ten * L; r1 = core._hobby_rho(ph, th) / ten * L
        out.append((z0, z0 + r0*np.array([math.cos(a0), math.sin(a0)]), z1 - r1*np.array([math.cos(a1), math.sin(a1)]), z1))
    return out

def back_ring(d, apex_x, tip, ten=1.0, per_mm=2.0):
    segs = core.segments(d)[:-1] + heel_arc(d, apex_x, tip, ten)
    return core.sample(segs, per_mm), segs

def curvature(P):
    P = np.asarray(P); n=len(P)
    a=P[np.arange(n)-1]; b=P; c=P[(np.arange(n)+1)%n]
    ab=np.hypot(*(b-a).T); bc=np.hypot(*(c-b).T); ca=np.hypot(*(a-c).T)
    cr=(b-a)[:,0]*(c-b)[:,1]-(b-a)[:,1]*(c-b)[:,0]
    return 2*cr/(ab*bc*ca+1e-12)
