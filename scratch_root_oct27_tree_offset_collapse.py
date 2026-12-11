"""Common paid word for independently signed dyadic-tree offsets.

Not an all-input normalization theorem: exact original tree geometry is
specified and verified. No per-branch schedule decisions are made.
"""
import json
from random import Random
from scratch_root_oct27_signed_affine_collapse import schedule
from scratch_joint_history_oct19_apery_wholeword import held,pass_matching
from scratch_root_oct27_gray_prefix_module import execute


def tree_offsets(coefficients,root=0):
    levels=[[root]]
    for j,cs in enumerate(coefficients):
        a=1<<j
        assert len(cs)==a and all(c%2 for c in cs)
        out=[0]*(2*a)
        for r,c in enumerate(cs):
            d=a*((c-1)//2)
            out[r]=levels[-1][r]-d
            out[r+a]=levels[-1][r]+d
            assert (out[r]+out[r+a])//2==levels[-1][r]
            assert 1+(out[r+a]-out[r])//a==c
        levels.append(out)
    return levels


def lift_offsets(offsets,period=None):
    q=len(offsets) if period is None else period
    a=len(offsets)
    assert q%a==0
    lift=[None]*q
    for m in range(q):
        position=m+offsets[m%a]
        r=position%q
        assert lift[r] is None
        lift[r]=m+r-position
    return lift


def verify(centers,errors,coefficients,root=0,n=None):
    levels=tree_offsets(coefficients,root)
    for j,cs in enumerate(coefficients):
        assert all(abs(abs(c)-centers[j])<=2*errors[j] for c in cs)
    q=1<<len(coefficients)
    original=lift_offsets(levels[-1]);state=original[:]
    gs,stages=schedule(centers,errors)
    finite=None
    D=max(abs(x-i) for i,x in enumerate(original))
    if n is not None:
        finite=[original[i%q]+q*(i//q) for i in range(n)]
        target=sorted(finite)
    p=steps=W=C=S=interior=0
    for stage in stages:
        j=stage['bit'];scale=1<<j
        for g in [stage['coarse']]+stage['cleanup']:
            h=scale*g
            assert held(state,2*h) and held(state,3*h)
            state,w,u=pass_matching(state,h)
            assert w<=q//2
            p+=1
            if finite is not None:
                fee=execute(finite,[h]);W+=fee['moves'];C+=fee['comparisons'];S+=fee['scans']
                assert all(abs(x-i)<=D for i,x in enumerate(finite))
                for i in range(2*D*p,n-2*D*p):
                    assert finite[i]==state[i%q]+q*(i//q)
                    interior+=1
        # This exact array equality is the essential shared-population check:
        # after normalizing a level its predetermined PARENT means remain.
        assert state==lift_offsets(levels[j],q)
        steps+=q
    assert state==[i-root for i in range(q)] and held(state,1)
    out=dict(k=len(coefficients),period=q,passes=p,level_site_checks=steps,D=D)
    if finite is not None:
        cleanup=execute(finite,[1]);assert finite==target
        assert W+cleanup['moves']<=n*p/2+8*D*D*(p+1)**2
        out.update(n=n,moves=W+cleanup['moves'],comparisons=C+cleanup['comparisons'],
                   scans=S+cleanup['scans'],cleanup_moves=cleanup['moves'],interior_checks=interior)
    return out


if __name__=='__main__':
    rng=Random(271035);periodic=[];finite=[]
    for k in range(1,10):
        centers=[3**(k-j) for j in range(k)]
        errors=[min(2,(m-3)//4) for m in centers]
        for trial in range(24):
            cs=[[rng.choice((-1,1))*(centers[j]+2*rng.randint(-errors[j],errors[j]))
                 for r in range(1<<j)] for j in range(k)]
            root=rng.randrange(-20,21)
            periodic.append(verify(centers,errors,cs,root))
            if k<=5 and trial<3:
                finite.append(verify(centers,errors,cs,root,n=20000))
    out=dict(periodic=periodic,finite=finite,seed=271035,
             scope='independent tree-node signs/errors; exact state normalization, not arbitrary inputs')
    with open('scratch-root-oct27-tree-offset-collapse-audit.json','w',encoding='utf-8') as f:
        json.dump(out,f,indent=2)
    print(json.dumps(dict(periodic_profiles=len(periodic),level_site_checks=sum(r['level_site_checks'] for r in periodic),
                         finite_histories=len(finite),finite_moves=sum(r['moves'] for r in finite),
                         interior_checks=sum(r['interior_checks'] for r in finite))))
