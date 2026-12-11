"""One fixed word for signed, uncertain dyadic-affine position profiles.

No all-permutation bound. Actual finite insertion retains boundary costs.
"""
import json
from itertools import product
from random import Random
from scratch_joint_history_oct19_apery_wholeword import held,pass_matching
from scratch_root_oct27_gray_prefix_module import execute


def inverse_lift(coefficients,translation=0):
    k=len(coefficients);q=1<<k
    lift=[None]*q
    for bits in range(q):
        position=translation+sum((1<<j)*coefficients[j] for j in range(k) if bits>>j&1)
        r=position%q
        assert lift[r] is None
        lift[r]=bits+r-position
    assert all(x is not None for x in lift)
    return lift


def schedule(centers,errors):
    result=[];stages=[]
    for j in range(len(centers)-1,-1,-1):
        m,e=centers[j],errors[j]
        assert m>=3 and m%2==1 and e>=0 and 4*e<=m-3
        q=(m+1)//2
        if q%2==0:q+=1
        bound=2*e+4
        p=1
        while p<bound:p*=3
        cleanup=[]
        while p>1:
            p//=3
            cleanup.append(p)
        local=[q]+cleanup
        result.extend((1<<j)*g for g in local)
        stages.append(dict(bit=j,center=m,error=e,coarse=q,cleanup=cleanup))
    return result,stages


def verify_profile(centers,errors,coefficients,translation=0):
    for m,e,c in zip(centers,errors,coefficients):
        assert c%2 and abs(abs(c)-m)<=2*e
    a=inverse_lift(coefficients,translation)
    q=len(a)
    gs,stages=schedule(centers,errors)
    weights=coefficients[:]
    offset=translation
    cursor=0;steps=0;W=0
    for stage in stages:
        j=stage['bit'];scale=1<<j
        for g in [stage['coarse']]+stage['cleanup']:
            assert gs[cursor]==scale*g;cursor+=1
            assert held(a,2*scale*g) and held(a,3*scale*g)
            old=weights[j]
            if old-1>g:
                weights[j]-=2*g;offset+=scale*g
            elif 1-old>g:
                weights[j]+=2*g;offset-=scale*g
            a,w,u=pass_matching(a,scale*g);W+=w
            assert a==inverse_lift(weights,offset)
            assert w in (0,q//2)
            steps+=1
        assert weights[j]==1
    assert held(a,1) and all(a[r]-r==a[0] for r in range(q))
    return dict(passes=steps,period=q,moves_per_period=W,translation=offset)


def finite(centers,errors,coefficients,n,translation=0):
    lift=inverse_lift(coefficients,translation);q=len(lift)
    source=[lift[i%q]+q*(i//q) for i in range(n)]
    a=source[:]
    gs,stages=schedule(centers,errors)
    D=max(abs(x-i) for i,x in enumerate(lift))
    assert D>=1
    periodic=lift[:];W=C=S=agreement=0
    for t,g in enumerate(gs,1):
        fee=execute(a,[g]);W+=fee['moves'];C+=fee['comparisons'];S+=fee['scans']
        periodic,_,_=pass_matching(periodic,g)
        assert all(abs(x-i)<=D for i,x in enumerate(a))
        for i in range(2*D*t,n-2*D*t):
            assert a[i]==periodic[i%q]+q*(i//q)
            agreement+=1
    cleanup=execute(a,[1]);assert a==sorted(source)
    p=len(gs)
    assert W<=n*p/2+4*D*D*p*(p+1)
    assert cleanup['moves']<=4*D*D*(p+1)**2
    return dict(n=n,coefficients=coefficients,passes=p+1,D=D,
                prefix_moves=W,cleanup_moves=cleanup['moves'],
                moves=W+cleanup['moves'],comparisons=C+cleanup['comparisons'],
                scans=S+cleanup['scans'],agreement_checks=agreement)


if __name__=='__main__':
    rng=Random(271034);count=steps=0
    for k in range(1,6):
        centers=[3**(k-j) for j in range(k)]
        errors=[min(2,(m-3)//4) for m in centers]
        for signs in product((-1,1),repeat=k):
            for trial in range(8):
                coeff=[s*(m+2*rng.randint(-e,e)) for s,m,e in zip(signs,centers,errors)]
                result=verify_profile(centers,errors,coeff)
                count+=1;steps+=result['passes']
    # Independent exact finite runs on several sign/error combinations,
    # all sharing one fixed schedule per specified profile class.
    fin=[]
    for k in (2,3,4):
        centers=[3**(k-j) for j in range(k)]
        errors=[min(1,(m-3)//4) for m in centers]
        for trial in range(4):
            coeff=[rng.choice((-1,1))*(m+2*rng.randint(-e,e)) for m,e in zip(centers,errors)]
            fin.append(finite(centers,errors,coeff,10000))
    with open('scratch-root-oct27-signed-affine-collapse-audit.json','w',encoding='utf-8') as f:
        json.dump(dict(periodic_profiles=count,periodic_passes=steps,finite=fin,
                       scope='uniform signed-affine class, not all input permutations'),f,indent=2)
    print(json.dumps(dict(periodic_profiles=count,periodic_passes=steps,
                         finite_histories=len(fin),finite_moves=sum(r['moves'] for r in fin),
                         finite_agreement=sum(r['agreement_checks'] for r in fin))))
