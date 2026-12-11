"""Independent forbidden-support feasibility audit: saturation vs exhaustive BFS."""
from collections import deque
from itertools import combinations
from pathlib import Path
import json


def close(S,g,n):
    T=set(S)|{g}
    while True:
        U=T|{a+b for a in T for b in T if a+b<n}
        if U==T:return frozenset(T)
        T=U


def ready(S,g,n):
    return g not in S and all(h>=n or h in S for h in (2*g,3*g))


def saturate(n,forbidden,reverse=False):
    S=frozenset({0});word=[]
    while True:
        candidates=[g for g in range(1,n) if g not in forbidden and ready(S,g,n)]
        if not candidates:break
        g=max(candidates) if reverse else min(candidates)
        S=close(S,g,n);word.append(g)
    fg={g for g in range(1,n) if ready(S,g,n)}
    assert fg<=forbidden
    if 1 not in S:
        holes=set(range(n))-S
        assert holes=={d for h in fg for d in range(1,h+1) if h%d==0}
    return S,word,fg


def bfs(n,forbidden):
    start=frozenset({0});seen={start};queue=deque([start])
    aggregate=set(start)
    while queue:
        S=queue.popleft();aggregate.update(S)
        for g in range(1,n):
            if g in forbidden or not ready(S,g,n):continue
            T=close(S,g,n)
            if T not in seen:seen.add(T);queue.append(T)
    return frozenset(aggregate),any(1 in S for S in seen),len(seen)


def main():
    counts=dict(forbidden_sets=0,exhaustive_reachable_states=0,
                impossible_certificates=0,possible_words=0)
    for n in range(2,11):
        for mask in range(1<<(n-1)):
            forbidden={g for g in range(1,n) if mask>>(g-1)&1}
            S,word,fg=saturate(n,forbidden)
            R,other,_=saturate(n,forbidden,True)
            union,possible,states=bfs(n,forbidden)
            assert S==R==union and (1 in S)==possible
            counts['forbidden_sets']+=1;counts['exhaustive_reachable_states']+=states
            if possible:
                assert word[-1]==1 and S==frozenset(range(n))
                counts['possible_words']+=1
            else:counts['impossible_certificates']+=1
    samples=[]
    for n,F in [(9,{8,9}),(10,{8,9}),(32,{16,27}),(32,{8,9}),
                (64,{h for h in range(5,64) if h!=6})]:
        S,word,fg=saturate(n,F)
        samples.append(dict(n=n,forbidden=sorted(F),possible=1 in S,
                            word=word,scans=sum(n-g for g in word),
                            residual_holes=sorted(set(range(n))-S),fundamental_cut=sorted(fg)))
    output=dict(status='PASS',counts=counts,samples=samples,
                scope='Feasibility only: saturation does not optimize scans or successful moves')
    Path(__file__).with_suffix('.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps(dict(status='PASS',counts=counts,samples=samples[:4])))


if __name__=='__main__':main()
