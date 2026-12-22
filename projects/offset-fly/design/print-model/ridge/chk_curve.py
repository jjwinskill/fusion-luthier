from surf import *
def curve(i):
    s=ents[i]; a=s.index('('); g=re.findall(r'\(([^()]*)\)',s[a+1:]); cp=[pt(q) for q in refs(g[0])]; mu=[int(x) for x in g[1].split(',')]; kn=[float(x) for x in g[2].split(',')]
    return BSpline(np.repeat(kn,mu),np.array(cp),3),kn
