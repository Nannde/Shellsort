"""Paid source-specific rough collapse of the AW periodic input.

Not a general-input complexity upper. No frozen verifiers are run.
"""
import json
from scratch_joint_history_oct19_apery_wholeword import entry,held,pass_matching
from scratch_root_oct27_gray_prefix_module import apery_chain,execute


def requests(k):
    top=[2**j*3**(k-j) for j in range(k)]
    collapse=[]
    for j in range(k-1,-1,-1):
        d=k-j
        collapse.append(2**j*((3**d+(-1)**d)//2))
        if d%2==0:collapse.append(2**j)
    return top,collapse


def periodic(k):
    a,_=entry(k)
    q=len(a)
    top,collapse=requests(k)
    total=0
    states=[]
    for g in top+collapse:
        assert held(a,2*g) and held(a,3*g)
        a,w,u=pass_matching(a,g)
        assert w<=q//2
        total+=w
        states.append(dict(gap=g,moves_per_period=w))
    assert held(a,1)
    assert all(a[r]-r==a[0] for r in range(q))
    return dict(k=k,period=q,passes=len(top+collapse),moves_per_period=total,
                translation=a[0],states=states)


def finite(k,m):
    lift,_=entry(k)
    q=len(lift)
    source=[lift[i%q]+q*(i//q) for i in range(m)]
    a=source[:]
    top,collapse=requests(k)
    W=C=scans=0
    # Check actual finite matching rather than assume it from infinite lifts.
    matching=True
    D=3**(k+1)
    infinite=lift[:]
    agreement_checks=0
    for t,g in enumerate(top+collapse,1):
        parents=all(a[i]<a[i+h] for h in (2*g,3*g) for i in range(max(0,m-h)))
        matching &= parents
        cost=execute(a,[g]);W+=cost['moves'];C+=cost['comparisons'];scans+=cost['scans']
        infinite,_,_=pass_matching(infinite,g)
        assert all(abs(x-i)<=D for i,x in enumerate(a))
        radius=2*D*t
        for i in range(radius,m-radius):
            assert a[i]==infinite[i%q]+q*(i//q)
            agreement_checks+=1
    before=a[:]
    cleanup=execute(a,[1])
    assert a==sorted(source)
    S=sum(top+collapse)
    # Finite edge effects CAN break matching; pay them explicitly instead
    # of transferring the infinite matching property to the whole array.
    p=len(top+collapse)
    assert cleanup['moves']<=4*D*D*(p+1)**2
    assert W<=m*p/2+4*D*D*p*(p+1)
    return dict(k=k,n=m,passes=len(top+collapse)+1,matching_before_cleanup=matching,
                prefix_moves=W,cleanup_moves=cleanup['moves'],moves=W+cleanup['moves'],
                comparisons=C+cleanup['comparisons'],scans=scans+cleanup['scans'],
                maximum_final_raw_displacement=max(abs(v-i) for i,v in enumerate(before)),
                radius_sum=S,raw_interior_agreement_checks=agreement_checks)


if __name__=='__main__':
    infinite=[periodic(k) for k in range(1,13)]
    finite_results=[finite(k,100*(k+1)**2*9**k) for k in range(1,4)]
    finite_results += [finite(k,2000+137*k) for k in range(4,8)]
    with open('scratch-root-oct27-apery-rough-collapse-audit.json','w',encoding='utf-8') as f:
        json.dump(dict(periodic=infinite,finite=finite_results,
                       scope='explicit AW source only; no arbitrary input bound'),f,indent=2)
    print(json.dumps(dict(periodic_levels=len(infinite),finite=finite_results)))
