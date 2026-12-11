"""Executable dyadic punctured refinement, with same-checkpoint helpers."""
import json
from collections import Counter
from random import Random

from scratch_root_oct27_paid_defect_acquisition import literal,held
from scratch_root_oct27_shared_defect_reserve import closure,mass,punctured_witness


def phases(gens,levels):
    h=min(gens)
    assert h%(1<<levels)==0
    for k in range(1,levels+1):
        m=1<<k;p=h//m
        targets=sorted({a+j*p for a in gens for j in range(1,m,2)},reverse=True)
        yield p,targets


def ternary(g,n):
    if g>=n:return []
    out=[]
    while g<n:
        out.append(g);g*=3
    return out[::-1]


def execute(source,gens,levels):
    n=len(source);h=min(gens);x=list(source)
    prefix=[0,0,0]
    for g in gens:
        x,f=literal(x,g);prefix=[a+b for a,b in zip(prefix,f)]
    current=list(gens)
    rows=[];total=[0,0,0];direct_moves=0
    for p,targets in phases(gens,levels):
        initial=mass(x,p);phasefees=[0,0,0];requests=skipped=0
        missing_center=not (p>=n or closure(current,n)[p])
        missing_double=not (2*p>=n or closure(current,n)[2*p])
        for g in targets:
            if g>=n:continue
            S=closure(current,n)
            assert S[g-p] and (g+p>=n or S[g+p])
            assert held(x,g-p) and held(x,g+p)
            if S[g]:skipped+=1;continue
            expected,ordinary=literal(x,g)
            direct_moves+=ordinary[0]
            before=mass(x,p);modulemoves=0
            for step in ternary(g,n):
                assert held(x,2*step) and held(x,3*step)
                assert held(x,step-p) and held(x,step+p)
                old=mass(x,p)
                x,f=literal(x,step)
                assert f[0]<=n//2
                assert f[0]<=old-mass(x,p)
                phasefees=[a+b for a,b in zip(phasefees,f)]
                modulemoves+=f[0]
            assert x==expected and modulemoves<=ordinary[0]
            assert modulemoves<=before-mass(x,p)
            current.append(g);requests+=1
        after=mass(x,p)
        assert phasefees[0]<=initial-after
        # Exact universal image at this finite truncation; not merely held tests.
        actual=closure(current,n)
        full=closure(gens+[p],n)
        expected=[v and (i==0 or i>=h) for i,v in enumerate(full)]
        assert actual==expected
        assert all(held(x,g) for g in range(1,n) if actual[g])
        rows.append(dict(center=p,entry_mass=initial,exit_mass=after,
                         fees=phasefees,requests=requests,arithmetic_omissions=skipped,
                         center_not_certified=missing_center,double_center_not_certified=missing_double))
        total=[a+b for a,b in zip(total,phasefees)]
    p=h//(1<<levels);m=1<<levels
    y,cleanup=literal(x,p)
    assert cleanup[0]<=n*(m-1)
    z,tail=literal(y,1)
    assert z==list(range(n))
    assert total[0]<=sum(row['entry_mass']-row['exit_mass'] for row in rows)
    assert total[0]<=direct_moves
    # The tail and the original prerequisite prefix are recorded, not waived.
    full=[prefix[i]+total[i]+cleanup[i]+tail[i] for i in range(3)]
    return dict(n=n,h=h,levels=levels,gens=gens,paid_prefix=prefix,phases=rows,
                refinement_fees=total,optional_center_cleanup=list(cleanup),
                paid_final_one=list(tail),complete_word_fees=full,
                uncompacted_refinement_moves=direct_moves)


def main():
    rng=Random(271041);rows=[];stats=Counter()
    for h in (4,8,16,32):
        for levels in range(1,h.bit_length()):
            for extra in (1,3):
                gens=[h,h+extra]
                p=h//(1<<levels);n=5*h+7
                finalgens=gens+[g for _,ts in phases(gens,levels) for g in ts]
                S=closure(finalgens,8*n);T=closure(gens+[p],8*n)
                assert S==[v and (i==0 or i>=h) for i,v in enumerate(T)]
                stats['arithmetic_memberships']+=len(S)
                # Every deferred positive multiple below h still has a genuine
                # ordinary witness, even though high translated orders hold.
                for missing in range(p,h,p):
                    a=punctured_witness(n,missing,finalgens)
                    assert not held(a,missing)
                    stats['ordinary_missing_order_witnesses']+=1
                for _ in range(3):
                    a=list(range(n));rng.shuffle(a)
                    rows.append(execute(a,gens,levels))
    stats['complete_histories']=len(rows)
    stats['phase_transitions']=sum(len(r['phases']) for r in rows)
    stats['transitions_without_double_center']=sum(s['double_center_not_certified']
        for r in rows for s in r['phases'])
    stats['compiled_refinement_moves']=sum(r['refinement_fees'][0] for r in rows)
    stats['direct_refinement_moves']=sum(r['uncompacted_refinement_moves'] for r in rows)
    out=dict(scope='legal partial-closure refinement, same-checkpoint helpers, all fees retained; no optimal order',
             counts=dict(stats),histories=rows)
    with open('scratch-root-oct27-deferred-dyadic-refinement-audit.json','w',encoding='utf-8') as f:
        json.dump(out,f,indent=2)
    print(json.dumps(dict(stats)))


if __name__=='__main__':main()
