"""Exact finite q,q+1 half-window inversion-component cover diagnostic."""
from itertools import permutations
from random import Random


def held(x,g):return all(x[i]<x[i+g] for i in range(len(x)-g))


def defects(x,q,H):
    n=len(x);adj=[set() for _ in x];edges=set();sources=set();sinks=set()
    for g in range(H,H+q):
        for i in range(n-g):
            j=i+g
            if x[i]>x[j]:
                edges.add((i,j));sources.add(i);sinks.add(j);adj[i].add(j);adj[j].add(i)
    assert not(sources&sinks)
    visited=set();bad=[]
    for v in sources|sinks:
        if v in visited:continue
        component={v};todo=[v];visited.add(v)
        while todo:
            r=todo.pop()
            for s in adj[r]:
                if s not in visited:visited.add(s);component.add(s);todo.append(s)
        for s in component&sources:
            for t in component&sinks:
                if x[s]>x[t] and (s,t) not in edges:bad.append((s,t,tuple(sorted(component))))
    return bad


def run(top=9):
    cases=0
    for n in range(4,top+1):
        witness=None
        for x in permutations(range(n)):
            for q in range(2,n):
                if not(held(x,q) and held(x,q+1)):continue
                for H in range(q,min(n,q*(q-1)//2+1)):
                    if not all(held(x,g) for g in range(2*H,n)):continue
                    cases+=1;bad=defects(x,q,H)
                    if bad:witness=dict(n=n,q=q,H=H,x=x,bad=bad);break
                if witness:break
            if witness:break
        print(dict(n=n,cases=cases,first_bad_component=witness),flush=True)
        if witness:break


def periodic_run():
    from bisect import bisect_left,bisect_right
    rng=Random(20261017944)
    for q in (8,16,32,64):
        H=q*(q-1)//2;n=4*q*(q-1);tested=0
        for trial in range(30):
            z=[0]*q;sites=rng.sample(range(q),rng.randint(1,min(q,12)))
            for _ in range(q):z[rng.choice(sites)]+=1
            a=[0]
            for r in range(1,q):a.append(a[-1]+1-z[r])
            x=[i-q*a[i%q] for i in range(n)]
            assert all(held(x,g) for g in (q,q+1,2*H,3*H))
            adj=[[] for _ in x];sources=set();sinks=set()
            for g in range(H,H+q):
                for i in range(n-g):
                    j=i+g
                    if x[i]>x[j]:sources.add(i);sinks.add(j);adj[i].append(j);adj[j].append(i)
            assert not(sources&sinks)
            visited=set();bad=None
            for v in sources:
                if v in visited:continue
                comp=[v];todo=[v];visited.add(v)
                while todo:
                    r=todo.pop()
                    for s in adj[r]:
                        if s not in visited:visited.add(s);comp.append(s);todo.append(s)
                sk=sorted(set(comp)&sinks);vals=[x[s] for s in sk]
                pre=[];suf=[0]*len(sk)
                for value in vals:pre.append(min(pre[-1],value) if pre else value)
                for j in range(len(sk)-1,-1,-1):suf[j]=min(suf[j+1],vals[j]) if j+1<len(sk) else vals[j]
                for s in set(comp)&sources:
                    lo=bisect_left(sk,s+H);hi=bisect_right(sk,s+H+q-1)
                    if lo and pre[lo-1]<x[s] or hi<len(sk) and suf[hi]<x[s]:
                        bad=dict(q=q,trial=trial,z=z,source=s,source_value=x[s],component_size=len(comp),sinks=sk);break
                if bad:break
            tested+=1
            if bad:print(dict(periodic_cover=bad),flush=True);return
        print(dict(q=q,periodic_sources=tested,no_bad_component_found=True),flush=True)


def explicit_second_band():
    from heapq import heapify,heappush,heappop
    q=16;H=56;n=87;adj=[[] for _ in range(n)];deg=[0]*n
    for g in (q,q+1):
        for i in range(n-g):adj[i].append(i+g);deg[i+g]+=1
    for source in (0,15):
        for sink in (71,86):adj[sink].append(source);deg[source]+=1
    todo=[i for i,d in enumerate(deg) if not d];heapify(todo);order=[]
    while todo:
        v=heappop(todo);order.append(v)
        for w in adj[v]:
            deg[w]-=1
            if not deg[w]:heappush(todo,w)
    print(dict(explicit_q=q,H=H,n=n,topological_vertices=len(order)),flush=True)
    if len(order)<n:return
    x=[0]*n
    for rank,position in enumerate(order):x[position]=rank
    assert held(x,q) and held(x,q+1)
    assert all(held(x,g) for g in range(2*H,n))
    bad=defects(x,q,H)
    assert bad
    print(dict(explicit_actual_ordinary=x,source_sink_values=[x[i] for i in (0,15,71,86)],bad=bad),flush=True)


if __name__=='__main__':
    import sys
    if '--second-band' in sys.argv:explicit_second_band()
    else:periodic_run() if '--periodic' in sys.argv else run()
