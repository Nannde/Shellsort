"""Exact affine-periodic complete sort with carried IDs and inversion fee.

QF's actual zero-flux residue alignment; the input need not be separable.
Root's scratch-root-oct28-exact-periodic-runner-quantile.md QF7 proves
the independent pair formula sum_(u<v)|q_v-q_u-1_(rank_v<rank_u)|.
profile_fee evaluates the equivalent directed future-pair counts by
quotient groups, without a quadratic loop over the saved true period.
"""
from math import gcd
from bisect import bisect_right


class Fenwick:
    def __init__(self,n):self.a=[0]*(n+1)
    def add(self,i):
        i+=1
        while i<len(self.a):self.a[i]+=1;i+=i&-i
    def prefix(self,i):
        s=0
        while i:s+=self.a[i];i-=i&-i
        return s


def profile_fee(q,rank):
    """Sum actual entry runner inversions per saved profile period.

    Ordered pair u,v contributes max(0,q[u]-q[v]+[rank[u]>rank[v]]
    -[v<=u]). Lower-quotient groups give the first three prefix sums;
    equal-quotient groups leave their ordinary rank inversions.
    """
    M=len(q);groups={}
    for u,x in enumerate(q):groups.setdefault(x,[]).append(u)
    fr=Fenwick(M);fi=Fenwick(M);count=totalq=fee=0
    for x,us in sorted(groups.items()):
        fee+=len(us)*(x*count-totalq)
        for u in us:
            fee+=fr.prefix(rank[u])-fi.prefix(u+1)
        if len(us)>1:
            ordered=sorted(rank[u] for u in us);compress={r:i for i,r in enumerate(ordered)}
            within=Fenwick(len(us));seen=0
            for u in us:
                z=compress[rank[u]]
                fee+=seen-within.prefix(z+1)
                within.add(z);seen+=1
        for u in us:fr.add(rank[u]);fi.add(u)
        count+=len(us);totalq+=x*len(us)
    assert fee>=0
    return fee


def fullpass(v,ids,g):
    P=len(v);d=gcd(P,g);M=P//d;L=g*M
    nv=[None]*P;ni=[None]*P;fee=0
    for r in range(d):
        positions=[(r+k*g)%P for k in range(M)]
        q=[];pairs=[]
        for k,s in enumerate(positions):
            a=k*g+v[s];x,res=divmod(a,L)
            q.append(x);pairs.append((res,k*g+ids[s]-L*x,k))
        sortedpairs=sorted(pairs);rank=[0]*M
        for a,(_,__,k) in enumerate(sortedpairs):rank[k]=a
        assert len(set((a,b) for a,b,_ in pairs))==M
        K=sum(q)
        for k,s in enumerate(positions):
            quotient,phase=divmod(k+K,M)
            res,b,_=sortedpairs[phase]
            nv[s]=L*quotient+res-k*g
            ni[s]=L*quotient+b-k*g
        fee+=profile_fee(q,rank)
    assert sum(nv)==sum(v) and sum(ni)==sum(ids)
    assert all((nv[r],ni[r])<(g+nv[(r+g)%P],g+ni[(r+g)%P]) for r in range(P))
    return nv,ni,fee


def robust_profile_counts(x,L,tau):
    """Outgoing entry pairs of raw margin >=tau, with true future indices."""
    M=len(x)
    bq=[];br=[];aq=[];ar=[]
    for value in x:
        q,r=divmod(value,L);bq.append(q);br.append(r)
        q,r=divmod(value-tau,L);aq.append(q);ar.append(r)
    groups={}
    for v,q in enumerate(bq):groups.setdefault(q,[]).append(v)
    querygroups={}
    for u,q in enumerate(aq):querygroups.setdefault(q,[]).append(u)
    residues=sorted(set(br));ri={r:i for i,r in enumerate(residues)}
    fr=Fenwick(len(residues));fi=Fenwick(M)
    ordered_b=sorted(groups.items());position=0;count=totalq=0;out=[0]*M
    for q,us in sorted(querygroups.items()):
        while position<len(ordered_b) and ordered_b[position][0]<q:
            oldq,vs=ordered_b[position]
            for v in vs:fr.add(ri[br[v]]);fi.add(v)
            count+=len(vs);totalq+=oldq*len(vs);position+=1
        for u in us:
            out[u]=q*count-totalq+fr.prefix(bisect_right(residues,ar[u]))-fi.prefix(u+1)
        vs=groups.get(q,[])
        if vs:
            er=sorted(set(br[v] for v in vs));ei={r:i for i,r in enumerate(er)}
            same=Fenwick(len(er));descending=sorted(vs,reverse=True);p=0
            for u in sorted(us,reverse=True):
                while p<len(descending) and descending[p]>u:
                    same.add(ei[br[descending[p]]]);p+=1
                out[u]+=same.prefix(bisect_right(er,ar[u]))
    assert all(w>=0 for w in out)
    return out


def robust_edges(v,g,tau):
    P=len(v);d=gcd(P,g);M=P//d;L=g*M
    total=maximum=0
    for r in range(d):
        positions=[(r+k*g)%P for k in range(M)]
        counts=robust_profile_counts([k*g+v[s] for k,s in enumerate(positions)],L,tau)
        total+=sum(counts);maximum=max(maximum,max(counts))
    return total,maximum


def audit():
    import importlib.util
    from random import Random
    spec=importlib.util.spec_from_file_location('wf','scratch-agent-oct28-algebra-global-exact-low-wave-fold-check.py')
    wf=importlib.util.module_from_spec(spec);spec.loader.exec_module(wf)
    rng=Random(281044);checks=values=marginchecks=0
    for P in (4,8,16,32,64):
        for trial in range(8):
            v=[rng.randrange(-4*P,4*P+1) for _ in range(P)];ids=[0]*P
            for g in (P+3,P//2+1,3,2,1):
                for tau in (1,g):
                    predicted=robust_edges(v,g,tau)
                    D=max(v)-min(v);out=[0]*P
                    for a in range(P):
                        for ell in range(1,D//g+2):
                            if v[a]-ell*g-v[(a+ell*g)%P]>=tau:out[a]+=1
                    assert predicted==(sum(out),max(out))
                    marginchecks+=1
                actual=fullpass(v,ids,g);reference=wf.fullpass(v,ids,g)
                assert actual==reference,(P,trial,g)
                v,ids,_=actual;checks+=1;values+=P
    return dict(exact_operator_comparisons=checks,exact_value_id_fee_checks=values,
                exact_robust_margin_count_checks=marginchecks)


if __name__=='__main__':
    import json
    print(json.dumps(audit()))
