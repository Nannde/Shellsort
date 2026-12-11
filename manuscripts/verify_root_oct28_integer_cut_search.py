"""Exact integer-only lower certificate for generated finite support cuts.

No numerical solver. Branch-and-bound returns UNKNOWN on explicit limits.
Checks cuts against their actual semigroup states and returned words by
independent full set closure. A completed search certifies this class only.
"""
from pathlib import Path
import json
import time


def setclose(S,g,n):
    T=set(S)|{g}
    while True:
        U=T|{a+b for a in T for b in T if a+b<n}
        if U==T:return T
        T=U


def certify(row,seconds=15,node_limit=500000):
    n=row['n'];solution=row['solution']
    if solution is None:return dict(n=n,status='NO_CANDIDATE')
    word=solution['word'];S={0}
    for g in word:
        assert g not in S and all(h>=n or h in S for h in (2*g,3*g))
        S=setclose(S,g,n)
    assert S==set(range(n))
    price=sum(n-g for g in word);assert price==solution['scans']
    cuts=[]
    for item in row['cuts']:
        gaps=item['gaps'];state=item['state']
        if state is None:
            assert len(gaps)==1
            h=gaps[0];holes={d for d in range(1,h+1) if h%d==0}
            S=set(range(n))-holes
        else:S={i for i in range(n) if state>>i&1}
        assert 0 in S and 1 not in S
        assert all(a+b>=n or a+b in S for a in S for b in S)
        actual=[g for g in range(1,n) if g not in S and all(h>=n or h in S for h in (2*g,3*g))]
        assert gaps==actual
        cuts.append(sum(1<<(g-1) for g in gaps))
    cuts=tuple(set(cuts));weights=[n-g for g in range(1,n)]
    deadline=time.monotonic()+seconds;nodes=0;lower_prunes=0;forced=0
    def bits(mask):
        while mask:
            b=mask&-mask;yield b;b0=b;mask^=b0
    def weight(bit):return weights[bit.bit_length()-1]
    def prove(cs,allowed,budget):
        nonlocal nodes,lower_prunes,forced
        nodes+=1
        if nodes>node_limit or time.monotonic()>deadline:raise TimeoutError
        while True:
            cs=tuple(set(c&allowed for c in cs))
            if 0 in cs:return True
            if not cs:return budget<0
            singleton=next((c for c in cs if c&(c-1)==0),None)
            if singleton is None:break
            forced+=1;budget-=weight(singleton)
            if budget<0:return True
            cs=tuple(c for c in cs if not c&singleton)
            allowed^=singleton
        # Valid integer dual packing: never overload a gap's available cost.
        residual=weights.copy();lower=0
        for c in sorted(cs,key=lambda c:(c.bit_count(),min(weight(b) for b in bits(c)))):
            delta=min(residual[b.bit_length()-1] for b in bits(c))
            lower+=delta
            for b in bits(c):residual[b.bit_length()-1]-=delta
        if lower>budget:lower_prunes+=1;return True
        branch=min(cs,key=lambda c:c.bit_count())
        remaining=allowed
        for bit in sorted(bits(branch),key=weight):
            # Disjoint cases: this is the first chosen bit of the ordered cut.
            if weight(bit)<=budget:
                sub=tuple(c for c in cs if not c&bit)
                if not prove(sub,remaining^bit,budget-weight(bit)):return False
            remaining^=bit
        return True
    try:
        impossible=prove(cuts,(1<<(n-1))-1,price-1)
        status='EXACT_OPTIMUM_CERTIFIED' if impossible else 'LOWER_CERTIFICATE_INSUFFICIENT'
    except TimeoutError:status='UNKNOWN_LIMIT'
    return dict(n=n,status=status,verified_word=word,verified_scan_upper=price,
                cuts=len(cuts),nodes=nodes,dual_bound_prunes=lower_prunes,forced_steps=forced)


if __name__=='__main__':
    rows=json.loads(Path('scratch_root_oct28_matching_cut_search.json').read_text())
    result=[certify(row) for row in rows]
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    for row in result:print(json.dumps(row),flush=True)
