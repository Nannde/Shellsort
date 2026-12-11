"""Exact binary arbitrary-target charge, static bridge, and height diagnostics."""
import itertools
import json
import math
import random
from pathlib import Path
from verify_agent_keyspan_monotonicity_61 import gap_sort, potential


def sorted_at(a,g): return all(x<=y for x,y in zip(a,a[g:]))


def bridge(a,d):
    z=[sum(not a[i] for i in range(r,len(a),d)) for r in range(d)]
    zz=sum(z)
    exact=(d-1)*zz-2*sum(r*z[r] for r in range(d))-d*sum(v*v for v in z)+zz*zz
    assert 2*d*potential(a,d)-2*potential(a,1)==exact
    assert 2*d*potential(a,d)<=2*potential(a,1)+d*len(a)


def target(a,d,p,g):
    b=gap_sort(a,g)
    k=sum(x and not y for x,y in zip(a,b))
    drop=potential(a,d)-potential(b,d)
    assert drop>=0
    assert g*potential(a,g)<=(d-1)*p*k+d*drop
    c=[-sum(not a[i] for i in range(r,len(a),d)) for r in range(d)]
    pairs=[]
    for r in range(min(g,len(a))):
        src=[i for i in range(r,len(a),g) if a[i] and not b[i]]
        dst=[i for i in range(r,len(a),g) if b[i] and not a[i]]
        assert len(src)==len(dst)
        pairs.extend(zip(src,dst))
    assert sum((v-u)//g for u,v in pairs)==potential(a,g)
    for u,v in pairs:
        assert u<v
        tg=v-u
        j=tg%d
        alpha=(tg-j*p)//d
        assert (tg-j*p)%d==0
        assert v//d-u//d+c[v%d]-c[u%d]>=alpha


def filter_random(n,gaps,rng):
    a=[0]*n
    # Choose a random physical boundary plus random seeds, then close upward.
    boundary=rng.randrange(n+1)
    for i in range(n):
        a[i]=int(i>=boundary and rng.random()<.25)
        if any(i>=g and a[i-g] for g in gaps): a[i]=1
    return a


def static(a,m,gaps,weights):
    assert sorted_at(a,m) and all(sorted_at(a,g) for g in gaps)
    ell=[sum(not a[i] for i in range(r,len(a),m)) for r in range(m)]
    z=sum(ell)
    u=[len(range(r,z,m)) for r in range(m)]
    edge=0.0
    cc=0.0
    for g,w in zip(gaps,weights):
        step=math.ceil(g/m)
        assert all(ell[(r+g)%m]-ell[r]<=step for r in range(m))
        edge+=w*sum(abs(ell[(r+g)%m]-ell[r]) for r in range(m))
        cc+=w*step
    lam=2*min(sum(w*math.sin(math.pi*t*g/m)**2 for g,w in zip(gaps,weights)) for t in range(1,m))
    assert lam>1e-12
    assert edge<=2*m*cc+1e-8
    mean=z/m
    assert sum(abs(x-mean) for x in ell)<=4*m*cc/lam+1e-8
    e=sum((not a[i]) for i in range(z,len(a)))
    assert 2*e==sum(abs(x-y) for x,y in zip(ell,u))
    assert potential(a,1)<=len(a)*e
    for d in (1,2,4,8,16):
        assert potential(a,d)<=len(a)*m/d*(2*cc/lam+.5)+len(a)/2+1e-8


def main():
    bridge_count=charge_count=0
    for n in range(1,9):
        for a in itertools.product((0,1),repeat=n):
            for d in range(1,6):
                bridge(a,d)
                bridge_count+=1
                for p in range(1,n+3,d):
                    if not sorted_at(a,p): continue
                    for g in range(1,n+2):
                        target(a,d,p,g)
                        charge_count+=1
    rng=random.Random(61247)
    height_count=0
    for m in (4,8,16,32):
        gaps=list(range(m+1,2*m))
        weights=[1/len(gaps)]*len(gaps)
        for _ in range(100):
            a=filter_random(12*m,[m]+gaps,rng)
            static(a,m,gaps,weights)
            height_count+=1
    # Exact summation by parts on several synthetic nonincreasing trajectories.
    rescalings=0
    for _ in range(100):
        values=sorted([rng.randrange(1000) for _ in range(12)],reverse=True)
        lhs=sum((2**b)*(values[b]-values[b+1]) for b in range(11))
        rhs=values[0]+sum((2**(b-1))*values[b] for b in range(1,11))
        assert lhs==rhs-(2**10)*values[11]
        rescalings+=1
    audit=dict(all_checks_passed=True,exact_binary_bridge_checks=bridge_count,
        exhaustive_retained_target_charge_checks=charge_count,
        finite_height_interface_checks=height_count,
        exact_rescaling_checks=rescalings,
        scope='Binary exact charge and static bridge; spectral height interface conditional on actual retained generators and certified gap; no rank lift.')
    Path('scratch-agent-binary-history-charge-interface-audit-61.json').write_text(json.dumps(audit,indent=2)+'\n')
    print(json.dumps(audit,indent=2))


if __name__=='__main__': main()
