"""Exact bounded-action fold-word feasibility, with certified locked prefix.

Finite search only. Resource exhaustion is UNKNOWN, never infeasible.
"""
from pathlib import Path
import json
import time


def solve(M,K,seconds=20,state_limit=1000000):
    assert M>=1 and 1<=K<255
    start=time.monotonic();seen=set();nodes=0;max_good=0;best_word=[1]
    cap=K+1
    def search(q,A,word):
        nonlocal nodes,max_good,best_word
        nodes+=1
        if nodes>state_limit or time.monotonic()-start>seconds:raise TimeoutError
        bad=next((e for e in range(1,M+1) if A[e]>K),M+1)
        if bad-1>max_good:max_good=bad-1;best_word=word
        if bad==M+1:return word
        for p in range(q+2,min(2*bad,2*M),2):
            r=(p-1)//2
            if A[r]>=K:continue
            B=bytes(min(cap,(e+r)//p+A[abs(e-p*((e+r)//p))]) for e in range(M+1))
            key=(p,B)
            if key in seen:continue
            seen.add(key)
            found=search(p,B,[p]+word)
            if found:return found
        return None
    try:
        found=search(1,bytes(min(cap,e) for e in range(M+1)),[1])
        status='FEASIBLE' if found else 'INFEASIBLE'
    except TimeoutError:
        found=None;status='UNKNOWN'
    return dict(M=M,K=K,status=status,nodes=nodes,states=len(seen),
                maximum_feasible_prefix_seen=max_good,best_word=best_word,
                solution=found,seconds=time.monotonic()-start)


if __name__=='__main__':
    cases=[(2,1),(5,2),(14,3),(41,4),(122,5)]
    rows=[]
    for M,K in cases:
        result=solve(M,K);rows.append(result);print(json.dumps(result),flush=True)
    Path(__file__).with_suffix('.json').write_text(json.dumps(rows,indent=2)+'\n')
