"""Fresh literal weighted-MR and logical-pair END identity calibration."""
from collections import defaultdict
from itertools import permutations
from random import Random


def direct_pass(x, gap):
    events=[]
    for p in range(gap,len(x)):
        k=p
        while k>=gap and x[k-gap]>x[k]:
            a,b=x[k-gap],x[k]
            events.append((a,b,gap))
            x[k-gap],x[k]=b,a
            k-=gap
    return events


def check(source, requests):
    n=len(source); direct=source[:]; compiled=source[:]
    held=[False]*n; held[0]=True
    all_events=[]; previous={}; repeats=0

    def add(g):
        for h in range(g,n):
            if held[h-g]: held[h]=True

    def acquire(g,origin):
        if g>=n or held[g]: return
        acquire(2*g,origin); acquire(3*g,origin)
        events=direct_pass(compiled,g)
        touched=set()
        for a,b,_ in events:
            assert a not in touched and b not in touched
            touched.update((a,b))
            all_events.append((a,b,g,origin))
        add(g)

    for c in requests:
        old=len(all_events)
        plain=direct_pass(direct,c)
        acquire(c,c)
        refined=all_events[old:]
        assert direct==compiled
        pspans=sorted(a-b for a,b,_ in plain)
        rspans=sorted(a-b for a,b,_,_ in refined)
        for d in range(1,n):
            assert sum(s>=d for s in rspans)<=sum(s>=d for s in pspans)
        pos=[0]*n
        for site,key in enumerate(compiled):pos[key]=site
        end=len(all_events)
        for a,b,_ in plain:
            sep=pos[b]-pos[a]
            assert sep<0 and sep%c==0
            ell=-sep//c
            assert 1<=ell<=a-b
            if (a,b) in previous:
                pc,pell,pstart=previous[(a,b)]
                assert pc!=c
                coefficients=defaultdict(int)
                for hi,lo,g,origin in all_events[pstart:end]:
                    assert g%origin==0
                    v=g//origin
                    if hi==b:coefficients[origin]+=v
                    if lo==b:coefficients[origin]-=v
                    if hi==a:coefficients[origin]-=v
                    if lo==a:coefficients[origin]+=v
                assert sum(k*v for k,v in coefficients.items())==pell*pc-ell*c
                assert coefficients[pc]==0
                coefficients[pc]-=pell
                coefficients[c]+=ell
                assert coefficients[pc]==-pell!=0
                assert sum(k*v for k,v in coefficients.items())==0
                repeats+=1
            previous[(a,b)]=(c,ell,end)
    assert direct==compiled==list(range(n))
    return len(all_events),repeats


def main():
    rng=Random(19101937)
    histories=moves=repeats=0
    for n in range(2,8):
        for p in permutations(range(n)):
            order=list(range(2,n));rng.shuffle(order);order.append(1)
            m,r=check(list(p),order)
            histories+=1;moves+=m;repeats+=r
    for n in [8,12,16,24,32,48,64]:
        for _ in range(80):
            p=list(range(n));rng.shuffle(p)
            order=rng.sample(range(2,n),min(15,n-2));order.append(1)
            m,r=check(p,order)
            histories+=1;moves+=m;repeats+=r
    print(dict(histories=histories,compiled_successes=moves,
               logical_repeated_pairs=repeats,
               status='all-tail weighted MR and nonzero END relation PASS'))


if __name__=='__main__':main()
