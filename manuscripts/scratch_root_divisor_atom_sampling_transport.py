"""All divisor atoms: retained-gap sampling, actual pair transport and signed flux.

No uniform-image reset; the same fixed word and original input feed every atom.
No asymptotic matching bound is claimed by this finite exact proof interface.
"""
from math import gcd


def atom_inversions(x,d):
    return sum(x[i]>x[j] for i in range(len(x))
               for j in range(i+d,len(x),d))


def held(x,q):
    return all(x[i]<x[i+q] for i in range(len(x)-q))


def sampling(x,q,g):
    N=len(x)
    if not (0<q<N and 0<g<N and held(x,q)):
        raise ValueError("require legal gaps and genuinely q-held entry")
    d=gcd(q,g);Q=q//d;G=g//d
    J=[0]+[sum(x[i]>x[i+a*g] for i in range(N-a*g))
           for a in range(1,(N-1)//g+1)]
    weights=[0]+[min(G-1,(a*G+Q-1)//Q-1) for a in range(1,len(J))]
    W=sum(J);T=sum(w*j for w,j in zip(weights,J))
    I=atom_inversions(x,d);R=I-W-T
    assert R>=0
    return dict(d=d,Q=Q,G=G,W=W,T=T,R=R,I=I,
                lagCounts=J,lagWeights=weights)


def swap_flux(x,i,j,d):
    """Exact BEFORE-to-AFTER change in same-residue inversion inventory."""
    if not 0<=i<j<len(x) or x[i]<=x[j]:
        raise ValueError("require an actual inverted comparator")
    hi=x[i];lo=x[j];u=i%d;v=j%d
    if u==v:
        middle=sum(lo<x[k]<hi and k%d==u for k in range(i+1,j))
        return dict(delta=-1-2*middle,internal=True,B=middle,U=0,D=0)
    U=sum(lo<x[k]<hi and k%d==u for k in range(i))
    U+=sum(lo<x[k]<hi and k%d==v for k in range(j+1,len(x)))
    D=sum(lo<x[k]<hi and k%d==v for k in range(i))
    D+=sum(lo<x[k]<hi and k%d==u for k in range(j+1,len(x)))
    D+=sum(lo<x[k]<hi and k%d in (u,v) for k in range(i+1,j))
    return dict(delta=U-D,internal=False,B=0,U=U,D=D)


def pass_trace(x,g,atoms):
    a=list(x);N=len(a);W=C=0
    B={d:0 for d in atoms};F={d:0 for d in atoms}
    for i in range(g,N):
        j=i
        while j>=g:
            C+=1
            if a[j-g]<a[j]:break
            for d in atoms:
                f=swap_flux(a,j-g,j,d)
                if g%d==0:
                    assert f["internal"]
                    B[d]+=f["B"]
                else:
                    assert not f["internal"]
                    F[d]+=f["delta"]
            a[j-g],a[j]=a[j],a[j-g];W+=1;j-=g
    return tuple(a),W,C,B,F


def whole_word(x,word,atoms):
    N=len(x);atoms=tuple(sorted(set(atoms)))
    if any(not 0<d<N for d in atoms):raise ValueError("illegal atom")
    initial={d:atom_inversions(x,d) for d in atoms}
    current=tuple(x);passed=[];records=[];Wtotal=Ctotal=0
    for index,g in enumerate(word):
        yes=[False]*N;yes[0]=True
        for h in range(1,N):
            yes[h]=any(h>=b and yes[h-b] for b in passed)
        before={d:atom_inversions(current,d) for d in atoms}
        selected={d:[] for d in atoms}
        # Choose the smallest already-held q for each gcd atom.
        # Selection depends on the fixed acquired gap set, not the keys.
        for q in range(1,N):
            if yes[q]:
                d=gcd(q,g)
                if d in selected and not selected[d]:
                    selected[d].append(sampling(current,q,g))
        y,W,C,B,F=pass_trace(current,g,atoms)
        after={d:atom_inversions(y,d) for d in atoms}
        for d in atoms:
            if g%d==0:assert before[d]-after[d]==W+2*B[d]
            else:assert after[d]-before[d]==F[d]
            if selected[d]:
                s=selected[d][0]
                assert s["W"]==W and before[d]==s["I"]
                assert 2*B[d]+after[d]==s["T"]+s["R"]
        records.append(dict(g=g,W=W,C=C,B=B,F=F,after=after,selected=selected))
        current=y;passed.append(g);Wtotal+=W;Ctotal+=C
    final={d:atom_inversions(current,d) for d in atoms};ledgers={}
    for d in atoms:
        internal=[r for r in records if r["g"]%d==0]
        chosen=[r for r in internal if r["selected"][d]]
        Win=sum(r["W"] for r in internal)
        flux=sum(r["F"][d] for r in records if r["g"]%d)
        transport=sum(r["selected"][d][0]["T"] for r in chosen)
        slack=sum(r["selected"][d][0]["R"] for r in chosen)
        reserve=sum(r["after"][d] for r in chosen)
        otherB=sum(r["B"][d] for r in internal if not r["selected"][d])
        rhs=initial[d]-final[d]+flux+reserve-2*otherB
        assert Win+transport+slack==rhs
        ledgers[d]=dict(Winternal=Win,T=transport,R=slack,
                        initial=initial[d],final=final[d],
                        flux=flux,reserve=reserve,otherB=otherB,rhs=rhs)
    return dict(output=current,W=Wtotal,C=Ctotal,records=records,ledgers=ledgers)


def time_weighted_identity(trace,weights):
    """Time-varying atom weights with the full actual inventory repricing fee."""
    atoms=tuple(trace["ledgers"]);records=trace["records"]
    if len(weights)!=len(records)+1:
        raise ValueError("one boundary weight vector per checkpoint required")
    if any(any(w.get(d,0)<0 for d in atoms) for w in weights):
        raise ValueError("nonnegative weights required")
    P0=sum(weights[0].get(d,0)*trace["ledgers"][d]["initial"] for d in atoms)
    PT=sum(weights[-1].get(d,0)*trace["ledgers"][d]["final"] for d in atoms)
    paid=transport=slack=flux=repricing=reserve=otherB=0
    covered=True
    for j,r in enumerate(records):
        prev=weights[j];nxt=weights[j+1]
        if sum(prev.get(d,0) for d in atoms if r["g"]%d==0)<1:
            covered=False
        for d in atoms:
            w=prev.get(d,0)
            repricing+=(nxt.get(d,0)-w)*r["after"][d]
            if r["g"]%d:
                flux+=w*r["F"][d]
            else:
                paid+=w*r["W"]
                if r["selected"][d]:
                    s=r["selected"][d][0]
                    transport+=w*s["T"];slack+=w*s["R"]
                    reserve+=w*r["after"][d]
                else:
                    otherB+=w*r["B"][d]
    rhs=P0-PT+flux+repricing+reserve-2*otherB
    assert paid+transport+slack==rhs
    if covered:assert trace["W"]+transport+slack<=rhs
    return dict(paid=paid,T=transport,R=slack,initial=P0,terminal=PT,
                flux=flux,repricing=repricing,reserve=reserve,otherB=otherB,
                rhs=rhs,covered=covered)
