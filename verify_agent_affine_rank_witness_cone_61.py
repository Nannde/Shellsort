"""Independent exact rank-witness audit for a max-branch rising-core cone."""
from fractions import Fraction as F
from pathlib import Path
import json
import random
from verify_agent_affine_closed_cost_61 import cycles_fold
from verify_agent_affine_trimmed_core_61 import arm, rank_periodic
from verify_agent_affine_nested_anchor_search_61 import unimodal


def rising_path(v,extended=False):
    d=len(v)
    if max(v)==min(v):return 0,[v[0]]
    if extended:
        f=next(a for a in range(d) if v[a]==max(v) and v[(a+1)%d]<max(v))
        L=len(arm(v))
        a=f+L
        return a,[v[(a+j)%d] for j in range(d-L+1)]
    a=next(a for a in range(d) if v[a]==min(v) and v[(a+1)%d]>min(v))
    values=[v[a]]
    while values[-1]!=max(v):
        a+=1
        values.append(v[a%d])
    return a-len(values)+1,values


def excursion(path):
    best=F(0)
    lo=path[0] if path else F(0)
    for x in path:
        best=max(best,x-lo)
        lo=min(lo,x)
    return best


def audit(v,q,reflected,extended=False):
    d=len(v)
    a,values=rising_path(v,extended)
    if extended:assert all(z<0 for z in arm(v))
    if len(values)==1:return dict(blocks=0,core_main=0,whole_main=0,reset=0)
    R=[F(a+j)-F(z,q) for j,z in enumerate(values)]
    assert all(-1<=R[j+1]-R[j]<=1 for j in range(len(R)-1))
    I=(min(R),max(R))
    assert I[1]-I[0]<d
    Rc=R[1:-1]
    Ac=excursion(Rc)
    A=excursion(R)
    eta=sum(max(0,-z-q) for z in arm(v))/F(q)
    phase_fall=[F(a+len(values)-1+k)-F(v[(a+len(values)-1+k)%d],q)
                for k in range(d-len(values)+2)]
    output=cycles_fold(v,q)
    if extended:assert all(z<0 for z in arm(output))
    b,w=rising_path(output,extended)
    if len(w)==1:return dict(blocks=0,core_main=0,whole_main=0,reset=0)
    # Trim two shoulder edges: retain vertices numbered 1 through len(w)-2.
    T=[F(b+j)-F(z,q) for j,z in enumerate(w)]
    counts=dict(blocks=0,core_main=0,whole_main=0,reset=0)
    for i in range(1,len(w)-2):
        for j in range(i+1,len(w)-1):
            lo,hi=T[i],T[j]
            candidates=[(lo+k*d,hi+k*d) for k in range(-4,5)]
            J=next(((x,y) for x,y in candidates if I[0]<=x<=y<=I[1]),None)
            assert J is not None
            lo,hi=J
            t=hi-lo
            ell=j-i
            assert ell>=t
            defect=t-F(ell,2)
            assert defect<=max(A/2,4+eta/4)
            if reflected:assert defect<=max(Ac/2,4+eta/4)
            counts['blocks']+=1
            P=R
            if reflected and Rc:
                inside=min(Rc)<=lo<=hi<=max(Rc)
                endpoints_inside=min(Rc)<=R[0]<=max(Rc) and min(Rc)<=R[-1]<=max(Rc)
                if R[-1]>=R[0] or endpoints_inside:
                    assert inside
                if inside:P=Rc
                else:
                    assert R[-1]<R[0]
                    assert R[0]>=max(Rc) and R[-1]<=min(Rc)
                    assert A==Ac
            elif reflected and not Rc:
                assert t<=1
                counts['reset']+=1
                continue
            lower_seen=False
            forward=False
            for x in P:
                if lower_seen and x>=hi:
                    forward=True
                    break
                lower_seen=lower_seen or x<=lo
            if forward:
                assert t<=excursion(P)
                assert defect<=excursion(P)/2
                counts['core_main' if P is Rc else 'whole_main']+=1
            else:
                clip=lambda z:min(hi,max(lo,z))
                e=clip(P[-1])-clip(P[0])
                nR=sum(lo<=x<=hi for x in P)
                assert nR>=2*t+e-3
                ew=clip(R[-1])-clip(R[0])
                nF=sum(any(lo<=x+k*d<=hi for k in [-2,-1,0,1,2]) for x in phase_fall)
                assert nF>=(t-ew-eta)/2-2
                if P is Rc:
                    assert abs(e-ew)<=2
                    assert nR+nF==ell+1
                    assert nR+nF>=2*t-eta/2-6
                    assert defect<=F(7,2)+eta/4
                else:
                    shared=sum(lo<=x<=hi for x in [R[0],R[-1]])
                    assert nR+nF-shared==ell+1
                    assert nR+nF-shared>=2*t-eta/2-7
                    assert defect<=4+eta/4
                counts['reset']+=1
    return counts


def profile(rng,d,q):
    C=d//2-1
    L=rng.choice(list(range(3,d,2)))
    P=d-L
    shoulder=F(q*rng.randrange(1,1001),1000)
    offset=rng.choice([-1,1])*4*d
    down=[shoulder]+[F(q+offset)]*(L-2)+[shoulder]
    total=sum(down)
    random_weight=lambda:rng.choice([0,0,rng.randrange(1,1001)])
    first=[random_weight() for _ in range(P//2)]
    weights=first+[random_weight()]+first[::-1]
    if not sum(weights):return None
    up=[total*x/sum(weights) for x in weights]
    if max(up)>2*q-4*d:return None
    a=(C+d-L)//2
    value=total/2
    real=[None]*d
    real[a%d]=value
    for j,z in enumerate(down):
        value-=z
        real[(a+j+1)%d]=value
    for j,z in enumerate(up[:-1]):
        value+=z
        real[(a+L+j+1)%d]=value
    v=rank_periodic(real)
    if v is None:return None
    assert unimodal(v) and all(v[a]+v[(C-a)%d]==0 for a in range(d))
    return v


def main():
    rng=random.Random(2026101120)
    totals=dict(profiles=0,minimal_profiles=0,extended_profiles=0,blocks=0,core_main=0,whole_main=0,reset=0)
    for d in [8,16,32,64]:
        q=d*10000-1
        for trial in range(300):
            v=profile(rng,d,q)
            if v is None:continue
            for extended in [False,True]:
                row=audit(v,q,True,extended)
                totals['profiles']+=1
                totals['extended_profiles' if extended else 'minimal_profiles']+=1
                for key,val in row.items():totals[key]+=val
    # Exact saturated-core/lattice-plateau profiles force the reset branch.
    H=[-9,-10,-6,-2,2,6,10,9,7,5,3,1,-1,-3,-5,-7]
    for s in range(2,66):
        q=32*s-1
        v=[((q+1)//2)*x+(7-2*a if a<8 else 0) for a,x in enumerate(H)]
        for extended in [False,True]:
            row=audit(v,q,True,extended)
            totals['profiles']+=1
            totals['extended_profiles' if extended else 'minimal_profiles']+=1
            for key,val in row.items():totals[key]+=val
    result=dict(all_checks_passed=True,counts=totals,seed=2026101120,
                scope='generic local rank-witness max-branch audit; no orbit closure theorem claimed')
    Path('scratch-agent-affine-rank-witness-cone-audit-61.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result))


if __name__=='__main__':main()
