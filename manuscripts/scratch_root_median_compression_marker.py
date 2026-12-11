"""Unregistered exact whole-compression marker experiment.

Literal underload counts, same real prefix and all initially legal markers.
No asymptotic bound is inferred. No registered artifacts are touched.
"""
from random import Random
from scratch_root_halfband_marker_probe import median,state_from_chips,marker_fees


def prefix(q,exponent=1.35,full_window=False):
    w=[r*(q+1) for r in range(q)];out=[];batches=[]
    while max(w)-q+1>q**exponent:
        c=max(w)-q+1;H=(c+1)//2
        basis=tuple(g for g in range(H,H+q) if g<w[g%q])
        if full_window:
            # Keep the regular interval tree. Already held passes are true
            # noops; deleting these never changes the actual shared history.
            tree=median(tuple(range(H,H+q)))
            word=tuple(g for g in tree if g<w[g%q])
        else:word=median(basis)
        assert word and all(g>=H for g in word)
        for g in word:
            assert 2*g>=c and 3*g>=c
            old=w[:];s=g%q
            w=[min(old[r],g+old[(r-s)%q]) for r in range(q)]
        assert max(w)-q+1<=H
        batches.append((c,H,len(word)));out.extend(word)
    return tuple(out),batches,max(w)-q+1


def trace(a,word,return_state=False):
    q=len(a);z=(2+a[-1]-a[0],)+tuple(1+a[r-1]-a[r] for r in range(1,q))
    residues=[r if z[r] else None for r in range(q)]
    fees=[0]*q
    for g in word:
        t,s=divmod(g,q);zz=(2+a[-1]-a[0],)+tuple(1+a[r-1]-a[r] for r in range(1,q))
        pp=[0]
        for v in zz+zz:pp.append(pp[-1]+v)
        e=tuple(s-t-(pp[q+r+1]-pp[q+r+1-s]) for r in range(q))
        u=tuple(max(0,v) for v in e)
        for j,r in enumerate(residues):
            if r is None:continue
            left=int(e[r]>=0);right=int(e[(r+s)%q]>0)
            assert left+right<=1
            fees[j]+=left;residues[j]=(r-s*left+s*right)%q
        a=tuple(a[r]-u[r]+u[(r+s)%q] for r in range(q))
        common=min(a);a=tuple(v-common for v in a)
    return (tuple(fees),a) if return_state else tuple(fees)


def dyadic_prefix(q,exponent=1.35):
    if q<2 or q&(q-1):raise ValueError('power of two q required')
    C=q*q;word=[];batches=[]
    residue_tree=median(tuple(range(q)))
    while C>q**exponent:
        H=C//2
        assert H%q==0
        batch=tuple(H+s for s in residue_tree)
        word.extend(batch);batches.append((C,H,q));C=H
    return tuple(word),batches,C


def run(q,trials=300):
    rng=Random(20261018+q);word,batches,c=prefix(q);worst=0;best=None;verified=0
    for tt in range(trials):
        z=[0]*q
        if tt<q:z[tt]=q+1
        else:
            support=rng.sample(range(q),rng.randrange(2,min(q,10)+1))
            for _ in range(q+1):z[rng.choice(support)]+=1
        a=state_from_chips(z);fees=trace(a,word)
        if tt<3 and q<=16:
            literal={r:f for r,f,d in marker_fees(a,word,min(word))}
            assert all(fees[r]==f for r,f in literal.items());verified+=len(literal)
        if max(fees)>worst:worst=max(fees);best=(tuple(z),fees.index(worst))
    print(dict(q=q,trials=trials,passes=len(word),batches=batches,conductor=c,
               max_marker=worst,witness=best,literal_crosschecks=verified,
               scope='sampled shared-base exact whole-prefix trajectories; no universal bound'),flush=True)


if __name__=='__main__':
    import sys
    for q in tuple(map(int,sys.argv[1:])) or (8,16,32,64,128,256):run(q)
