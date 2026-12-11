"""Actual interchangeable H-chain prefix, with unchanged Gray suffix.

Costed full words, not free H-sorted inputs. No registered validator runs.
"""
import json
from random import Random
from scratch_root_oct27_gray_residue_record_compiler import bands,word,literal,gray_rank,retained,helpers
from verify_root_oct27_gray_wholeword_witnesses import gray
from scratch_joint_history_oct19_apery_wholeword import entry


def pratt(m):
    gs=set()
    a=1
    while a<m:
        z=a
        while z<m:
            gs.add(z);z*=3
        a*=2
    return sorted(gs,reverse=True)


def split(n,b):
    H,C,bi=next(bands(n,b,True))
    compact,detail=word(n,b,True)
    j=0
    while j<len(compact) and compact[j]%H==0:j+=1
    # If H=1 there is no cross-residue suffix: the entire word is its
    # acquisition prefix, exactly as the completed-barrier interpretation.
    return H,compact[:j],compact[j:]


def execute(a,gs):
    w=c=s=0
    for g in gs:
        if g>=len(a):continue
        dw,dc=literal(a,g);w+=dw;c+=dc;s+=len(a)-g
    return dict(moves=w,comparisons=c,scans=s)


def replace(n,b,local):
    H,old,suffix=split(n,b)
    assert all(1<=g<(n+H-1)//H for g in local)
    return [H*g for g in local if H*g<n]+suffix


def same_input(a,b,local):
    n=len(a)
    H,old,suffix=split(n,b)
    base=a[:];alternative=a[:]
    old_cost=execute(base,old)
    new_cost=execute(alternative,[H*g for g in local])
    assert base==alternative
    assert all(base[i]<base[i+H] for i in range(n-H))
    suffix_cost=execute(base,suffix)
    alternative_suffix=execute(alternative,suffix)
    assert suffix_cost==alternative_suffix and base==list(range(n)) and alternative==base
    for metric in old_cost:
        assert (old_cost[metric]+suffix_cost[metric])-(new_cost[metric]+alternative_suffix[metric])==old_cost[metric]-new_cost[metric]
    return dict(n=n,bits=b,H=H,old_prefix=old_cost,new_prefix=new_cost,suffix=suffix_cost)


def apery_chain(m,k):
    base,_=entry(k)
    q=len(base)
    vals=[base[i%q]+q*(i//q) for i in range(m)]
    ranks={x:i for i,x in enumerate(sorted(vals))}
    return [ranks[x] for x in vals]


def source_witness(n,b,k):
    H,old,suffix=split(n,b)
    assert n%H==0 and H>=2
    m=n//H
    local=apery_chain(m,k)
    source=[H*local[j]+r for j in range(m) for r in range(H)]
    a=source[:]
    counts=execute(a,old)
    assert a==list(range(n))
    assert execute(a,suffix)['moves']==0
    for g in old:
        z=g//H
        while z%2==0:z//=2
        while z%3==0:z//=3
        assert z==1
    runner=local[:]
    local_counts=execute(runner,[g//H for g in old])
    assert counts['moves']==H*local_counts['moves']
    assert local_counts['moves']>0
    return dict(n=n,H=H,chain_length=m,k=k,moves=counts['moves'],
                nonunit_moves=counts['moves'],unit_moves=0,suffix_moves=0,
                comparisons=counts['comparisons'],scope='finite all-moves-in-prefix witness; asymptotics require AW/MR theorem')


if __name__=='__main__':
    rng=Random(271033)
    checks=[]
    for n in (9,17,33,65,100,129):
        for b in (1,2,3,4):
            H,_,_=split(n,b)
            m=(n+H-1)//H
            a=list(range(n));rng.shuffle(a)
            for local in ([1],pratt(m)):
                checks.append(same_input(a,b,local))
    witnesses=[]
    for L in range(9,15):
        n=1<<L;b=max(1,L-(L-1).bit_length())
        H,_,_=split(n,b);m=n//H
        k=1
        while 20*3**(k+1)<=m:k+=1
        witnesses.append(source_witness(n,b,k))
    with open('scratch-root-oct27-gray-prefix-module-audit.json','w',encoding='utf-8') as f:
        json.dump(dict(histories=checks,witnesses=witnesses,scope='literal prefix substitutions and compatible source constructions'),f,indent=2)
    print(json.dumps(dict(substitution_histories=len(checks),witnesses=witnesses)))
