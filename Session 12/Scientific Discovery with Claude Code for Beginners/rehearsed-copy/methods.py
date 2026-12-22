# The old-rules methods (5 fixed branches). usage: py methods.py villages.csv tag
import csv, sys, math, random
from score import score
def load(f): return list(csv.DictReader(open(f)))
def pts(V): return [(float(r["x_km"]), float(r["y_km"]), int(r["people"])) for r in V]
def cost(plan, P):
    return sum(n*min(math.hypot(x-bx,y-by) for bx,by in plan) for x,y,n in P)/sum(n for *_,n in P)
def wmedian(G, it=60):   # Weiszfeld geometric median
    cx=sum(x*n for x,y,n in G)/sum(n for *_,n in G); cy=sum(y*n for x,y,n in G)/sum(n for *_,n in G)
    for _ in range(it):
        w=[(n/max(1e-6,math.hypot(x-cx,y-cy)),x,y) for x,y,n in G]; s=sum(a for a,_,_ in w)
        cx,cy=sum(a*x for a,x,_ in w)/s, sum(a*y for a,_,y in w)/s
    return (cx,cy)
def assign(plan,P,k=5):
    g=[[] for _ in plan]
    for p in P: g[min(range(len(plan)),key=lambda i:math.hypot(p[0]-plan[i][0],p[1]-plan[i][1]))].append(p)
    return g
def plan0(P): return [(x,y) for x,y,n in sorted(P,key=lambda p:-p[2])[:5]]
def geographer(P, seed=1):    # weighted k-means, best of 20 starts
    rnd=random.Random(seed); best=None
    for _ in range(20):
        c=[(x,y) for x,y,n in rnd.sample(P,5)]
        for _ in range(40):
            g=assign(c,P); c=[(sum(x*n for x,y,n in G)/sum(n for *_,n in G), sum(y*n for x,y,n in G)/sum(n for *_,n in G)) if G else c[i] for i,G in enumerate(g)]
        if best is None or cost(c,P)<cost(best,P): best=c
    return best
def postman(P, seed=1):       # k-means groups, then geometric median per group
    c=geographer(P,seed)
    for _ in range(10): c=[wmedian(G) if G else c[i] for i,G in enumerate(assign(c,P))]
    return c
def ant(P, seed=1):
    rnd=random.Random(seed); c=[(x,y) for x,y,n in rnd.sample(P,5)]; cur=cost(c,P); ph=[1.0]*5; step=8.0
    for t in range(4000):
        i=rnd.choices(range(5),weights=ph)[0]; s=step*(1-t/4000)+0.3
        n=list(c); n[i]=(min(60,max(0,c[i][0]+rnd.gauss(0,s))),min(60,max(0,c[i][1]+rnd.gauss(0,s))))
        v=cost(n,P)
        if v<cur: c,cur=n,v; ph[i]+=1
        ph=[max(0.2,p*0.999) for p in ph]
    return c
def shopkeeper(P):            # greedy add, in villages
    c=[]
    for _ in range(5):
        c.append(min(((x,y) for x,y,n in P),key=lambda q:cost(c+[q],P)))
    return c
def physicist(P): return [(30,30),(15,15),(45,15),(15,45),(45,45)]
def statistician(P, seed=1):
    rnd=random.Random(seed); best=None
    for _ in range(5000):
        c=[(rnd.uniform(0,60),rnd.uniform(0,60)) for _ in range(5)]
        if best is None or cost(c,P)<cost(best,P): best=c
    return best
def economist(P):             # swap to any village while it helps
    c=shopkeeper(P); cur=cost(c,P); imp=True
    while imp:
        imp=False
        for i in range(5):
            for x,y,n in P:
                t=c[:i]+[(x,y)]+c[i+1:]; v=cost(t,P)
                if v<cur-1e-9: c,cur,imp=t,v,True
    return c
def gardener(P):              # split by population into 5 equal-people strips/blocks, branch at each block's median
    def split(G,k,ax):
        if k==1: return [G]
        G=sorted(G,key=lambda p:p[ax]); tot=sum(p[2] for p in G); kl=k//2; acc=0; j=0
        while acc<tot*kl/k: acc+=G[j][2]; j+=1
        return split(G[:j],kl,1-ax)+split(G[j:],k-kl,1-ax)
    return [wmedian(G) for G in split(P,5,0)]
OLD=[("Geographer: weighted k-means",geographer),("Postman: cluster medians",postman),("Ant biologist: reinforced scouts",ant),
("Shopkeeper: greedy one at a time",shopkeeper),("Physicist: even spread",physicist),("Statistician: best of 5000 random",statistician),
("Economist: swap to better village",economist),("Gardener: equal people per branch",gardener)]
def improve(plan,P):          # small changes until it stops improving
    c=list(plan); cur=cost(c,P); step=4.0; moves=0
    while step>0.005:
        better=False
        for i in range(5):
            for dx,dy in ((step,0),(-step,0),(0,step),(0,-step),(step,step),(-step,-step),(step,-step),(-step,step)):
                n=list(c); n[i]=(min(60,max(0,c[i][0]+dx)),min(60,max(0,c[i][1]+dy))); v=cost(n,P)
                if v<cur-1e-9: c,cur,better=n,v,True; moves+=1
        if not better: step/=2
    return c,moves
def writeplan(name,c): open(name,"w").write("".join(f"{x:.3f},{y:.3f}\n" for x,y in c))
if __name__=="__main__":
    f,tag=sys.argv[1],sys.argv[2]; P=pts(load(f)); res=[("Plan 0: 5 biggest villages",plan0)]+OLD
    for k,(nm,fn) in enumerate(res):
        c=fn(P); writeplan(f"plan_{tag}_{k}.csv",c); print(k,nm,f"{cost(c,P):.3f}")
