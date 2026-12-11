"""Exact complete-pass fiber lift and multi-child paid reference grammar.

Extends 508's matching roots to arbitrary g-chain lengths. A root's output
is a true rank-separated partition with each child length <=g; all within-
chain preimages are allowed and their minimum is exact, without enumerating
factorial fibers. No unrestricted asymptotic complexity theorem is claimed.
"""
from functools import lru_cache
from scratch_root_parameter_free_resonance_connector import inversion_count
from scratch_root_coherent_word_grammar_potential import standardize,distance,cross_count


def validate(x):
    x=tuple(x)
    if not x or sorted(x)!=list(range(len(x))):raise ValueError('nonempty rank permutation required')
    return x


def complete_pass(x,g):
    """Exact ordinary insertion output/fees via chain inversions and records."""
    if not isinstance(g,int) or g<1:raise ValueError('positive integer gap required')
    x=tuple(x);a=list(x);W=records=0
    for r in range(min(g,len(x))):
        chain=x[r::g];W+=inversion_count(chain)
        low=None
        for v in chain:
            if low is None or v<low:records+=1;low=v
        a[r::g]=sorted(chain)
    return tuple(a),W,W+len(x)-records,max(0,len(x)-g)


def canonical_lift(x,z,g):
    """The source-dependent exact-cost/isometric preimage of a g-sorted z.

    Preserves each g-chain's relative input pattern from x; NOT guaranteed
    to preserve additional retained orders of x. Those need separate checks.
    """
    x=validate(x);z=validate(z)
    if len(x)!=len(z) or not isinstance(g,int) or g<1:
        raise ValueError('same length and positive integer gap required')
    if any(z[i]>z[i+g] for i in range(len(z)-g)):
        raise ValueError('target must really be g-sorted')
    y=list(z)
    for r in range(min(g,len(x))):
        sites=list(range(r,len(x),g));order=sorted(sites,key=x.__getitem__)
        for j,site in enumerate(order):y[site]=z[sites[j]]
    return tuple(y)


class WorkLimit(Exception):pass


def grammar_envelope(x,word,state_limit=200000):
    """Exact full-chain union grammar minimum: actual reference W + rank d.

    Root partition minimization uses a shortest path with child sizes<=g.
    State/recursion exhaustion yields UNKNOWN/None, never a guessed value.
    """
    x=validate(x);word=tuple(word)
    if any(not isinstance(g,int) or g<1 for g in word):raise ValueError('positive integer gaps required')
    if not isinstance(state_limit,int) or state_limit<1:raise ValueError('positive state limit required')
    used=free=segments=roots=0;T=len(word)

    @lru_cache(None)
    def solve(a,t):
        nonlocal used,free,segments,roots
        used+=1
        if used>state_limit:raise WorkLimit
        n=len(a)
        if n==1 or t==T:return inversion_count(a),tuple(range(n)),0,('terminal',)
        g=word[t]
        if g>=n:
            v,y,r,_=solve(a,t+1);return v,y,r,('skip',g)
        best=inversion_count(a);witness=tuple(range(n));fee=0;choice=('identity',)
        for h in range(1,n):
            vL,yL,rL,_=solve(standardize(a[:h]),t)
            vR,yR,rR,_=solve(standardize(a[h:]),t)
            v=cross_count(a,h)+vL+vR;free+=1
            if v<best:
                best=v;witness=yL+tuple(h+r for r in yR);fee=rL+rR;choice=('free_split',h)
        after,W,_,_=complete_pass(a,g)
        # cross[s][t] = # inverted post-state pairs i<s<=j<t, independent
        # of how the already processed prefix was partitioned.
        col=[]
        for j in range(n):
            row=[0]
            for i in range(j):row.append(row[-1]+(after[i]>after[j]))
            col.append(row)
        cross=[[0]*(n+1) for _ in range(n+1)]
        for s in range(n):
            for v in range(s+1,n+1):cross[s][v]=cross[s][v-1]+col[v-1][s]
        dp=[None]*(n+1);back=[None]*(n+1);dp[0]=0
        for v in range(1,n+1):
            for s in range(max(0,v-g),v):
                val,ref,rf,_=solve(standardize(after[s:v]),t+1)
                candidate=dp[s]+cross[s][v]+val;segments+=1
                if dp[v] is None or candidate<dp[v]:
                    dp[v]=candidate;back[v]=(s,ref,rf)
        roots+=1
        if W+dp[n]<best:
            v=n;parts=[];rfee=0
            while v:
                s,ref,rf=back[v];parts.append((s,v,ref));rfee+=rf;v=s
            parts.reverse();post=tuple(s+r for s,v,ref in parts for r in ref)
            assert all(post[i]<post[i+g] for i in range(n-g))
            best=W+dp[n];witness=canonical_lift(a,post,g);fee=W+rfee
            choice=('full_chain_root',g,tuple(v-s for s,v,ref in parts))
        return best,witness,fee,choice
    try:value,witness,fee,choice=solve(x,0)
    except (WorkLimit,RecursionError) as err:
        return dict(status='UNKNOWN',value=None,reference=None,explored=used,
                    state_limit=state_limit,reason=type(err).__name__+'; no guessed bound')
    d=distance(x,witness)
    assert value==fee+d and value<=inversion_count(x)
    return dict(status='EXACT_FULL_CHAIN_GRAMMAR_ENVELOPE',value=value,reference=witness,
                reference_moves=fee,distance=d,choice=choice,states=used,
                free_split_candidates=free,root_segment_candidates=segments,
                full_chain_roots=roots,word=word,
                scope='all-chain paid structural upper; final worst/INPUT-mean budget open')
