"""Independent selected-stage compatible-input checks and exact h=8 law."""
from collections import deque
from fractions import Fraction
from itertools import permutations
from math import factorial
from verify_agent_pratt_primitive_affine_bands_61 import affine_band
from verify_agent_pratt_static_eligible_inventory_61 import pratt_word


def chains(band,q):
    groups={}
    for u in band:
        groups.setdefault(u%q,[]).append(u)
    return list(groups.values())


def selected_input(band,word,q):
    arcs={u:set() for u in band}
    chosen=[]
    for r in word:
        if r<=q:
            continue
        for chain in chains(band,r):
            for v,u in zip(chain,chain[1:]):
                arcs[v].add(u)
    for chain in chains(band,q):
        for i in range(0,len(chain)-1,2):
            v,u=chain[i:i+2]
            assert u-v==q
            arcs[u].add(v)
            chosen.append((v,u))
    incoming={u:0 for u in band}
    for u,targets in arcs.items():
        for v in targets:
            incoming[v]+=1
    queue=deque(u for u in band if incoming[u]==0)
    order=[]
    while queue:
        u=queue.popleft()
        order.append(u)
        for v in arcs[u]:
            incoming[v]-=1
            if incoming[v]==0:
                queue.append(v)
    assert len(order)==len(band)
    x={u:rank for rank,u in enumerate(order)}
    for r in word:
        if r<=q:
            continue
        for chain in chains(band,r):
            values=[x[u] for u in chain]
            assert values==sorted(values)
    inversions=sum(x[v]>x[u] for chain in chains(band,q)
                   for i,v in enumerate(chain) for u in chain[i+1:])
    assert inversions==len(chosen)
    e=sum(max(0,len(c)-1) for c in chains(band,q))
    assert 2*inversions>=e
    for v,u in chosen:
        assert x[v]>x[u]
    return len(chosen)


def main():
    stages=swaps=0
    for h in pratt_word(129):
        full=affine_band(h)
        for B in (max(full)+1,max(full)//2+1):
            band=sorted(u for u in full if u<B)
            word=pratt_word(B)
            for q in word:
                if q<=h or not any(len(c)>1 for c in chains(band,q)):
                    continue
                swaps+=selected_input(band,word,q)
                stages+=1
    band=sorted(affine_band(8));index={u:i for i,u in enumerate(band)}
    edgeword=[(q,index[v],index[v+q]) for q in pratt_word(max(band)+1)
              if q>8 for v in band if v+q in index]
    totals=[0]*len(edgeword)
    for perm in permutations(range(8)):
        x=list(perm)
        for i,(q,v,u) in enumerate(edgeword):
            if x[v]>x[u]:
                totals[i]+=1
                x[v],x[u]=x[u],x[v]
    mean=Fraction(sum(totals),factorial(8))
    assert mean==Fraction(611,105)
    last=[Fraction(c,factorial(8)) for (q,v,u),c in zip(edgeword,totals) if q==9]
    assert last==[Fraction(1,4),Fraction(2,7),Fraction(29,140),
                 Fraction(29,140),Fraction(2,7),Fraction(1,4)]
    assert sum(last)==Fraction(52,35)
    print(f'PASS: {stages} selected-stage DAG constructions with {swaps} exact '
          f'target swaps; all 40320 h=8 assignments, mean {mean}')
    print('No asymptotic uniform-random fraction claim or aggregate static realization claim.')


if __name__=='__main__':
    main()
