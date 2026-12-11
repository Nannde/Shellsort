"""Exploratory perfect-matching inverse search, not an all-r theorem."""
from itertools import product
import json

def val(x,i):return x[i%4]+4*(i//4)
def sorted_at(x,h):return all(val(x,i+h)>x[i] for i in range(4))
def options(q):
    if q%2:
        cycle=[j*q%4 for j in range(4)]
        return [(cycle[phase],cycle[phase+2]) for phase in range(2)]
    return [(a,b) for a in (0,2) for b in (1,3)]
def preimage(x,q,starts):
    sign={r:1 for r in starts}
    for r in starts:sign[(r+q)%4]=-1
    assert len(sign)==4
    return tuple(val(x,r+sign[r]*q) for r in range(4))

def search(R):
    word=tuple(sorted([q for j in range(R) for q in (3**j,2*3**j)],reverse=True))
    visits=0;history=[]
    def dfs(j,x):
        nonlocal visits
        visits+=1
        if j<0:return x,history.copy()
        q=word[j];assert sorted_at(x,q)
        for starts in options(q):
            y=preimage(x,q,starts)
            if not all(sorted_at(y,h) for h in (4,3**R)+word[:j]):continue
            history.append((q,starts,y))
            out=dfs(j-1,y)
            if out:return out
            history.pop()
        return None
    out=dfs(len(word)-1,(0,1,2,3))
    return dict(R=R,nodes=visits,found=bool(out),window=out[0] if out else None,history=out[1] if out else None)
if __name__=='__main__':
    for R in range(1,16):print(json.dumps(search(R)),flush=True)
