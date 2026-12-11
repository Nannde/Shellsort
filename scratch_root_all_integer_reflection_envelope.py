"""All-integer single-row reflection sources, with paid orbit envelopes.

Adds E_q and D_q for EVERY integer q to 506's dyadic multirow library.
The one fixed connector is V_H=U_H+(H,). No all-input small-entry claim.
Frozen 506 source/verifier/audits are imported, never modified or rerun.
"""
from scratch_root_parameter_free_resonance_connector import (
    connector,inversion_count,block_state)


def full_connector(H):
    return connector(H)+(H,)


def single_reflection_state(q,kind,H,stage):
    """Direct one-child construction, not a call to an insertion sorter.

    Both kinds retain the same shrinking coordinate interval. E_1 is
    ordered, D_1 is removed by the final offset-zero pass.
    """
    if kind not in ('E','D') or not 1<=q<=H:
        raise ValueError('single-row E/D with 1<=q<=H required')
    word=full_connector(H)
    if not 0<=stage<=len(word):raise ValueError('invalid connector stage')
    if kind=='E':x=[2*q-2-2*i for i in range(q)]+[2*q-1-2*i for i in range(q)]
    else:x=[2*q-1-2*i for i in range(q)]+[2*q-2-2*i for i in range(q)]
    start=0;k=q;paid=0;trace=[]
    for g in word[:stage]:
        a=g-H;fee=0
        if a==0:
            assert k<=1
            if kind=='D' and k:
                i=start;j=q+start
                assert x[i]>x[j]
                x[i],x[j]=x[j],x[i];fee=1;k=0
        elif k>1 and a<k:
            assert k//2<=a and 2*a>=k
            fee=k-a
            for r in range(fee):
                i=start+r;j=q+start+r+a
                assert x[i]>x[j]
                x[i],x[j]=x[j],x[i]
            start+=fee;k=2*a-k
        trace.append(dict(offset=a,fee=fee,child_start=start,child_size=k))
        paid+=fee
    remaining=k//2 if kind=='E' else (k+1)//2
    return dict(state=tuple(x),paid=paid,remaining=remaining,child_size=k,
                child_start=start,trace=trace)


def local_profile(q,rows,kind,H,stage):
    if rows==1:return single_reflection_state(q,kind,H,stage)
    if kind!='E' or q<1 or q&(q-1) or rows<1:
        raise ValueError('multirow profiles require dyadic E; arbitrary multirow is unproved')
    p=len(connector(H));processed=q>=2 and stage>p-(q.bit_length()-1)
    n=q*rows;remaining=n//2 if q>=2 and not processed else 0
    paid=n//2 if processed else 0
    return dict(state=block_state(q,rows,processed),paid=paid,remaining=remaining)


def block_choices(n):
    """All 506 choices plus all-integer E/D single rows, without duplicates."""
    q=1
    while n%q==0:
        yield q,n//q,'E';q*=2
    if n&(n-1):yield n,1,'E'
    yield n,1,'D'


def reference_state(blocks,H=None,N=None,stage=0):
    blocks=tuple(blocks)
    if not blocks:raise ValueError('nonempty portfolio required')
    total=sum(q*t for q,t,k in blocks)
    if H is None:H=total
    if H!=total or H<1:raise ValueError('portfolio must partition H')
    if N is None:N=2*H
    if N<2*H:raise ValueError('N>=2H required')
    if not isinstance(stage,int) or not 0<=stage<=len(full_connector(H)):
        raise ValueError('invalid stage')
    left=[];right=[];base=0;paid=remaining=0
    for q,t,kind in blocks:
        if not isinstance(q,int) or not isinstance(t,int) or q<1 or t<1:
            raise ValueError('positive integer q,t required')
        local=local_profile(q,t,kind,H,stage);n=q*t
        left.extend(base+a for a in local['state'][:n])
        right.extend(base+a for a in local['state'][n:])
        paid+=local['paid'];remaining+=local['remaining'];base+=2*n
    y=tuple(left+right+list(range(2*H,N)))
    assert sorted(y)==list(range(N))
    return dict(reference=y,paid=paid,remaining=remaining,blocks=blocks,H=H,N=N,stage=stage)


def library_envelope(x,H,alpha=1,beta=1,stage=0):
    """Exact union-library potential, O(H^3 log(N+1)+N log(N+1)).

    NO sampled minima. Returns a literal reference witness and exact
    remaining fee. Potential evaluation is not Shellsort running time.
    """
    x=tuple(x);N=len(x)
    if sorted(x)!=list(range(N)) or not isinstance(H,int) or not 1<=2*H<=N:
        raise ValueError('rank permutation, 1<=2H<=N required')
    if any(not isinstance(v,int) or v<0 for v in (alpha,beta)):
        raise ValueError('nonnegative integer objective coefficients required')
    if not isinstance(stage,int) or not 0<=stage<=len(full_connector(H)):
        raise ValueError('invalid stage')
    col=[]
    for j in range(H):
        row=[0]
        for i in range(j):
            row.append(row[-1]+sum(x[a]>x[b] for a in (i,H+i) for b in (j,H+j)))
        col.append(row)
    cross=[[0]*(H+1) for _ in range(H+1)]
    for s in range(H):
        for t in range(s+1,H+1):cross[s][t]=cross[s][t-1]+col[t-1][s]
    profiles={}
    for n in range(1,H+1):
        for q,rows,kind in block_choices(n):
            local=local_profile(q,rows,kind,H,stage);positions=[0]*(2*n)
            for i,r in enumerate(local['state']):positions[r]=i
            profiles[n,q,rows,kind]=(positions,local['remaining'])
    dp=[None]*(H+1);dp[0]=0;back=[None]*(H+1);transitions=0
    for t in range(1,H+1):
        for s in range(t):
            n=t-s
            for q,rows,kind in block_choices(n):
                positions,fee=profiles[n,q,rows,kind]
                seq=[x[s+i] if i<n else x[H+s+i-n] for i in positions]
                inside=inversion_count(seq)
                value=dp[s]+alpha*(cross[s][t]+inside)+beta*fee
                if dp[t] is None or value<dp[t]:dp[t]=value;back[t]=(s,q,rows,kind)
                transitions+=1
    t=H;blocks=[]
    while t:
        s,q,rows,kind=back[t];blocks.append((q,rows,kind));t=s
    blocks=tuple(reversed(blocks));witness=reference_state(blocks,H,N,stage)
    positions=[0]*N
    for i,r in enumerate(witness['reference']):positions[r]=i
    distance=inversion_count([x[i] for i in positions])
    value=dp[H]+alpha*(inversion_count(x)-inversion_count(x[:2*H]))
    assert value==alpha*distance+beta*witness['remaining']
    return dict(status='EXACT_ALL_INTEGER_UNION_ENVELOPE',value=value,
                blocks=blocks,reference=witness['reference'],distance=distance,
                remaining=witness['remaining'],transitions=transitions,
                alpha=alpha,beta=beta,H=H,stage=stage,
                scope='single-row all-integer plus dyadic multirow; no small arbitrary-input bound')
