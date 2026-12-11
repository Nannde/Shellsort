"""Exact two-sorted worst-MOVE optimizer, not just maximum edge action.

Search budgets produce UNKNOWN with a valid incumbent upper, not optimality.
"""
from time import monotonic


def worst(profile,m,through=None):
    stop=m if through is None else through
    total=best=0
    for j in range(1,stop+1):
        total+=profile[j]
        best=max(best,total+(m-j)*profile[j])
    return best


def optimize(m,seconds=20,nodes_limit=2000000,fixed_prefix=None):
    assert m>=1
    start=monotonic();best=m*(m+1)//2;winner=[1]
    if fixed_prefix is not None:
        best=float('inf');winner=None
    seeds=[]
    for base in [2,3,5]:
        for offset in ([-1,1] if base==2 else [0]):
            q=base;gaps={1}
            while q+offset<2*m:
                if q+offset>1 and (q+offset)%2:gaps.add(q+offset)
                q*=base
            seeds.append(sorted(gaps,reverse=True))
    for w in seeds:
        profile=[]
        for e in range(m+1):
            total=0
            for q in w:
                d=(e+(q-1)//2)//q;total+=abs(d)
                e=abs(e-q*d)
            profile.append(total)
        value=worst(profile,m)
        if (fixed_prefix is None or all(profile[j]==fixed_prefix[j]
                for j in range(len(fixed_prefix)))) and value<best:
            best=value;winner=w
    seen=set();nodes=prunes=0
    def search(q,A,word):
        nonlocal best,winner,nodes,prunes
        nodes+=1
        if nodes>nodes_limit or monotonic()-start>seconds:raise TimeoutError
        value=worst(A,m)
        if (fixed_prefix is None or all(A[j]==fixed_prefix[j]
                for j in range(len(fixed_prefix)))) and value<best:
            best=value;winner=word
        # Prefix [0,floor(q/2)+1] is fixed by EVERY possible outer gap.
        # At a child with leading p, this larger locked prefix is reevaluated.
        # Existing terminal-domination normal form (Oct11): p=q+2 is
        # unnecessary unless the smaller gap is the final1. The initial
        # gap2m-1 is likewise dominated after the terminal suffix is paid.
        for p in range(q+(2 if q==1 else 4),max(2,2*m-2),2):
            r=(p-1)//2
            if fixed_prefix is not None and any(A[j]!=fixed_prefix[j]
                    for j in range(min(r,len(fixed_prefix)-1)+1)):
                prunes+=1;break
            locked=worst(A,m,through=r)
            if locked>=best:
                # Larger p only enlarges the suffix prefix left fixed.
                prunes+=1;break
            B=tuple((e+r)//p+A[abs(e-p*((e+r)//p))] for e in range(m+1))
            if fixed_prefix is not None and any(B[j]!=fixed_prefix[j]
                    for j in range(min(r+1,len(fixed_prefix)-1)+1)):
                prunes+=1;continue
            # Starting r+1 is also fixed by every STILL larger gap.
            if worst(B,m,through=min(m,r+1))>=best:
                prunes+=1;continue
            state=(p,B[:r+1])
            if state in seen:continue
            seen.add(state);search(p,B,[p]+word)
    try:
        search(1,tuple(range(m+1)),[1]);status=('EXACT_MOVE_OPTIMUM' if fixed_prefix is None
                                              else 'EXACT_CONSTRAINED_MOVE_OPTIMUM')
    except TimeoutError:status='UNKNOWN'
    return dict(m=m,n_even=2*m,n_odd=2*m+1,status=status,
                fixed_prefix_length=0 if fixed_prefix is None else len(fixed_prefix),
                move_upper=best,word=winner,nodes=nodes,prunes=prunes,
                seconds=monotonic()-start)


if __name__=='__main__':
    import json
    from pathlib import Path
    rows=[]
    for m in [4,8,12,16,24,32,48,64]:
        row=optimize(m);rows.append(row);print(json.dumps(row),flush=True)
        if row['status']=='UNKNOWN':break
    Path(__file__).with_suffix('.json').write_text(json.dumps(rows,indent=2)+'\n')
