"""Fresh static SAME-population recursion probe; no fee theorem assumed."""
from itertools import combinations
from random import Random


def psi(left, right):
    return sum(1/(a-b) for a in left for b in right if a>b)


def bill(p, m):
    l0=p[:m]; r0=p[m:2*m]
    l1=p[2*m:3*m]; r1=p[3*m:]
    z0=sorted(l0+r0); z1=sorted(l1+r1)
    parent=psi(l0+l1, r0+r1)
    early=psi(l0,r0)+psi(l1,r1)
    late=psi(z0[:m],z1[m:])+psi(z1[:m],z0[m:])
    return early+late-parent, (parent,early,late)


def main():
    for m in [1,2]:
        base=tuple(range(4*m)); best=(-1,None,None); count=0
        for l0 in combinations(base,m):
            a=[x for x in base if x not in l0]
            for r0 in combinations(a,m):
                b=[x for x in a if x not in r0]
                for l1 in combinations(b,m):
                    r1=[x for x in b if x not in l1]
                    p=list(l0+r0+l1+tuple(r1))
                    inc,parts=bill(p,m); count+=1
                    if inc>best[0]: best=(inc,p,parts)
        print('exact',m,count,best,flush=True)
    rng=Random(19101933)
    for m in [4,8,16,32]:
        p=list(range(4*m)); rng.shuffle(p)
        value,parts=bill(p,m); best=(value,p[:],parts)
        for run in range(4):
            rng.shuffle(p); value,parts=bill(p,m)
            for _ in range(3000):
                i,j=rng.sample(range(4*m),2)
                p[i],p[j]=p[j],p[i]
                trial,parts=bill(p,m)
                if trial+1e-10>=value: value=trial
                else: p[i],p[j]=p[j],p[i]
                if value>best[0]: best=(value,p[:],bill(p,m)[1])
        print('hill',m,'increase/m',best[0]/m,'parts',best[2],
              'population',best[1],flush=True)


if __name__=='__main__':main()
