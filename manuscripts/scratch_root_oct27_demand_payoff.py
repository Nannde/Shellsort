"""Score actual compiled demand+completion words, not requested targets alone.

The envelope is an all-input upper, NOT exact worst cost or pointwise gain.
"""
import json
from collections import Counter
from itertools import permutations
from random import Random
from scratch_root_oct27_demand_refinement import compiler,smooth_tail
from scratch_root_oct27_paid_defect_acquisition import literal,held
from scratch_root_oct27_shared_defect_reserve import closure


def match_bound(n,g):
    return g*(n//(2*g))+max(0,n%(2*g)-g)


def envelope(n,word):
    return (sum(match_bound(n,g) for g in word),
            sum(n-g+match_bound(n-g,g) for g in word),
            sum(n-g for g in word))


def plan(n,A,L,demands):
    w,S,_=compiler(n,A,L,demands)
    return [g for k,q,g in w]+smooth_tail(n,S)


def select(n,A,L):
    baseline=smooth_tail(n,A);base=envelope(n,baseline)
    best=(sum(base),None,baseline,base);cases=0;improvements=0
    for a in A:
        for j in range(1,1<<L):
            word=plan(n,A,L,{a:[j]});bound=envelope(n,word);cases+=1
            if all(y<=x for x,y in zip(base,bound)):
                improvements+=bound!=base
                if sum(bound)<best[0]:best=(sum(bound),{a:[j]},word,bound)
    return dict(n=n,A=A,levels=L,candidates=cases,pareto_improvements=improvements,
                demands=best[1],baseline=baseline,selected=best[2],
                base_bound=base,selected_bound=best[3])


def replay(a,A,word):
    prefix=[0,0,0];fees=[0,0,0]
    for g in A:
        a,f=literal(a,g);prefix=[x+y for x,y in zip(prefix,f)]
    entry=list(a)
    for g in word:
        assert held(a,2*g) and held(a,3*g)
        a,f=literal(a,g)
        assert f[0]<=match_bound(len(a),g)
        assert f[1]<=len(a)-g+match_bound(len(a)-g,g)
        fees=[x+y for x,y in zip(fees,f)]
    assert a==list(range(len(a)))
    assert all(x<=y for x,y in zip(fees,envelope(len(a),word)))
    return entry,prefix,fees


def main():
    stats=Counter();results=[];rng=Random(271045)
    for h in (4,8,16,32):
        for c in (1,3,5,7):
            for n in (4*h+1,8*h+1,16*h+1):
                row=select(n,[h,h+c],h.bit_length()-1);results.append(row)
                stats['fixed_search_instances']+=1
                stats['candidate_words']+=row['candidates']
                stats['instances_with_strict_gain']+=row['selected_bound']!=row['base_bound']
                for _ in range(3):
                    a=list(range(n));rng.shuffle(a)
                    e,p,old=replay(a,row['A'],row['baseline'])
                    ee,pp,new=replay(a,row['A'],row['selected'])
                    assert e==ee and p==pp
                    assert new[2]-old[2]==row['selected_bound'][2]-row['base_bound'][2]
                    stats['complete_comparisons']+=1
    # Finite conductor certificate gives all-N support differences for the
    # explicit 32/37 example, not an extrapolation from large-N samples.
    A=[32,37];c=31*36;lim=c+max(A)+1
    S=closure(A,lim)
    assert all(S[c:c+32])  # a full length32 window; +32 propagates forever
    n=c+1;old=smooth_tail(n,A);new=plan(n,A,5,{32:[4]})
    added={40,120};removed={72,162,216,243,324,486,972}
    assert set(new)-set(old)==added and set(old)-set(new)==removed
    assert len(new)==len(set(new))
    for n in range(1,2*c+2):
        # Construction and holes commute with truncation: gaps>=n are
        # vacuous and cannot occur in positive representations below n.
        old=smooth_tail(n,A);new=plan(n,A,5,{32:[4]})
        assert set(new)-set(old)=={g for g in added if g<n}
        assert set(old)-set(new)=={g for g in removed if g<n}
        x=envelope(n,old);y=envelope(n,new)
        assert y[2]-x[2]==sum(max(0,n-g) for g in added)-sum(max(0,n-g) for g in removed)
        if n>=973:
            assert y[2]-x[2]==-5*n+2315
            assert 2*(y[0]-x[0])<=-5*n+2475<0
            assert 2*(y[1]-x[1])<=-15*n+9420<0
        stats['truncated_support_checks']+=1
    for n in (973,1117,2048):
        for _ in range(3):
            a=list(range(n));rng.shuffle(a)
            old=smooth_tail(n,A);new=plan(n,A,5,{32:[4]})
            _,_,f=replay(a,A,old);_,_,ff=replay(a,A,new)
            assert ff[2]-f[2]==-5*n+2315
            stats['large_complete_comparisons']+=1
    scaled=[]
    for d in (2,3,5):
        n=973*d+d//2
        base=smooth_tail(1117,[32,37]);improved=plan(1117,[32,37],5,{32:[4]})
        for _ in range(2):
            x=list(range(n));rng.shuffle(x);pf=[0,0,0]
            for g in (32*d,37*d):
                x,f=literal(x,g);pf=[u+v for u,v in zip(pf,f)]
            outs=[];bills=[]
            for template in (base,improved):
                y=x[:];cost=[0,0,0]
                for g in template:
                    h=d*g
                    if h>=n:continue
                    assert held(y,2*h) and held(y,3*h)
                    y,f=literal(y,h);cost=[u+v for u,v in zip(cost,f)]
                assert held(y,d)
                outs.append(y);bills.append(cost)
            assert outs[0]==outs[1]
            assert bills[1][2]-bills[0][2]==-5*n+2315*d
            caps=[envelope(n,[d*g for g in word if d*g<n]) for word in (base,improved)]
            assert 2*(caps[1][0]-caps[0][0])<=-5*n+2475*d<0
            assert 2*(caps[1][1]-caps[0][1])<=-15*n+9420*d<0
            tailfees=[]
            for y in outs:
                tf=[0,0,0]
                for g in (2*d+1,d+1,1):
                    y,f=literal(y,g);tf=[u+v for u,v in zip(tf,f)]
                assert y==list(range(n));tailfees.append(tf)
            assert tailfees[0]==tailfees[1]
            scaled.append(dict(d=d,n=n,paid_prefix=pf,baseline=bills[0],improved=bills[1],
                               common_suffix=tailfees[0]))
            stats['scaled_unequal_chain_substitutions']+=1
    for n in (6,7,8):
        A0=[4,5];old=smooth_tail(n,A0);new=plan(n,A0,2,{4:[1,3],5:[1]})
        for a in permutations(range(n)):
            replay(a,A0,old);replay(a,A0,new)
            stats['exhaustive_paired_histories']+=1
    example=next(r for r in results if r['n']==513 and r['A']==[32,37])
    out=dict(scope='exact scans and matching-envelope improvement; no pointwise W/C dominance or new asymptotic order',
             counts=dict(stats),explicit_support=dict(added=sorted(added),removed=sorted(removed),conductor=c),
             example=example,search_results=results,scaled_histories=scaled)
    with open('scratch-root-oct27-demand-payoff-audit.json','w',encoding='utf-8') as f:
        json.dump(out,f,indent=2)
    print(json.dumps(dict(counts=dict(stats),example=example)))


if __name__=='__main__':main()
