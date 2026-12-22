# Same METHODS on any district: py methods2.py villages.csv tag
import sys, math
from methods import *
def best_old(P):   # run all 8 old methods, hill-climb each, keep the best
    best=None
    for nm,fn in OLD:
        c,_=improve(fn(P),P)
        if best is None or cost(c,P)<cost(best,P): best=c; bn=nm
    return best,bn
def greedy(P,k):
    d=[1e9]*len(P); ch=[]
    for _ in range(k):
        best=None
        for q in P:
            t=sum(n*min(d[i],math.hypot(P[i][0]-q[0],P[i][1]-q[1])) for i,(x,y,n) in enumerate(P))
            if best is None or t<best[0]: best=(t,q)
        q=best[1]; ch.append((q[0],q[1])); d=[min(d[i],math.hypot(P[i][0]-q[0],P[i][1]-q[1])) for i in range(len(P))]
    return ch
f,tag=sys.argv[1],sys.argv[2]; P=pts(load(f))
writeplan(f"plan_{tag}_p0.csv",plan0(P)); c,bn=best_old(P); writeplan(f"plan_{tag}_old.csv",c); writeplan(f"plan_{tag}_agents.csv",greedy(P,50)); writeplan(f"plan_{tag}_vans.csv",greedy(P,125)); print(tag,bn)
