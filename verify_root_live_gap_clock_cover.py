from pathlib import Path
from itertools import permutations
from fractions import Fraction as F
from random import Random
import json
from scratch_root_live_gap_clock_cover import held_profiles,loads,defect_clocks,shared_history,uniform_defect_mean
from math import lcm
from scratch_root_rank_excess_hinge_ledger import harmonic_table,fee,chain_hinge
from scratch_root_ordinary_divisor_energy_bridge import pass_literal


def main():
    rng=Random(505);A={};strict=[];release=[];proper=[];entry=[];normal=[];credits=[];pending=0;terminal_refunds=0
    def add(key,n=1):A[key]=A.get(key,0)+n
    for n in range(3,10):
        source=list(permutations(range(n))) if n<=5 else [tuple(rng.sample(range(n),n)) for _ in range(70)]
        for x in source:
            words=[tuple(rng.randrange(1,n+2) for _ in range(6))+(1,),
                   tuple(range(n-1,0,-1))]
            for word in words:
                weights={d:F(rng.randrange(1,5),rng.randrange(1,4)) for d in set(word) if d<n}
                for phi in [(F(0),)+tuple(F(1) for _ in range(n-1)),harmonic_table(n)]:
                    result=shared_history(x,word,phi,weights)
                    assert result['output']==tuple(range(n))
                    assert result['paid']<=result['initial']+result['live_foreign']
                    assert result['live_foreign']<=result['envelope_upper']<=result['shared_cap']
                    assert result['live_foreign']<=result['entry_upper']<=result['entry_cap']<=result['shared_cap']
                    if result['live_foreign']<result['old_foreign']:
                        strict.append(dict(n=n,x=x,word=word,
                                           old=str(result['old_foreign']),live=str(result['live_foreign'])))
                    if result['released_stock']>0:release.append(result['released_stock'])
                    if result['pre_entry_credit']>0:entry.append(result['pre_entry_credit'])
                    add('same_input_live_foreign_shared_clock_histories')
                    add('actual_semigroup_held_complete_passes',len(word))
    # Proper full words, distinct legal gaps and a SINGLE final gap1. The
    # improvement must not depend on having sorted the input at the start.
    for n in range(4,16):
        for _ in range(30):
            x=tuple(rng.sample(range(n),n));prefix=rng.sample(range(2,n),rng.randrange(1,n-1))
            word=tuple(prefix)+(1,);phi=harmonic_table(n)
            result=shared_history(x,word,phi)
            assert result['output']==tuple(range(n))
            if result['live_foreign']<result['old_foreign']:
                proper.append(dict(n=n,x=x,word=word,old=str(result['old_foreign']),
                                   live=str(result['live_foreign']),entry_upper=str(result['entry_upper'])))
            if result['pre_entry_credit']>0:entry.append(result['pre_entry_credit'])
            if result['intersection_credit']>0:credits.append(result['intersection_credit'])
            if all(not result['timing']['profiles'][t][g] for t,g in enumerate(word)):
                add('universal_noop_free_legal_full_words')
                if result['live_foreign']<result['old_live_foreign'] or result['intersection_credit']>0:
                    normal.append(dict(n=n,x=x,word=word,old_live=str(result['old_live_foreign']),
                                       shared=str(result['live_foreign']),lcm_refund=str(result['intersection_credit'])))
            add('proper_distinct_legal_full_words_with_only_final_one')
            # Genuinely incomplete terminal states test the Stieltjes end
            # term and the purchase at first nonzero chronological load.
            cut=max(1,len(word)//2)
            truncated=shared_history(x,word[:cut],phi,{d:F(1) for d in word})
            assert truncated['paid']<=truncated['initial']-truncated['terminal']+truncated['live_foreign']
            if truncated['terminal']>0:pending+=1
            endclock=defect_clocks(truncated['output'],phi)
            if sum((a*b for a,b in zip(truncated['timing']['suffix_envelope'][-1],endclock)),F(0))>0:
                terminal_refunds+=1
            add('incomplete_prefix_terminal_stock_ledgers')
    # Independent actual lcm absorption and rank-span lower bound. This
    # validates the extra refund BEFORE applying any chronological masks.
    for n in range(3,7):
        phi=harmonic_table(n)
        for x in permutations(range(n)):
            before=defect_clocks(x,phi)
            for g in range(1,n):
                y=pass_literal(x,g)[0];after=defect_clocks(y,phi)
                for d in range(1,n):
                    m=lcm(d,g);k=m//d;z=pass_literal(x,m)[0]
                    assert pass_literal(z,g)[0]==y
                    assert chain_hinge(x,d,0)-chain_hinge(y,d,0)>=k*chain_hinge(x,m,0)
                    refund=(k-1)*chain_hinge(x,m,0)+fee(x,m,phi)
                    source=sum((before[ell]-after[ell] for ell in range(d,n,d) if ell%g),F(0))
                    assert fee(y,d,phi)-fee(x,d,phi)+refund<=source
                    add('exact_lcm_absorption_and_common_lag_refunds')
    # Independent unbounded-coin enumeration of retained semantic closure.
    for n in range(2,30):
        for _ in range(20):
            word=tuple(rng.randrange(1,n+3) for _ in range(8))
            profiles=held_profiles(n,word);support=[]
            for t,g in enumerate(word):
                support.append(g);reachable={0};front=[0]
                while front:
                    h=front.pop()
                    for q in support:
                        z=h+q
                        if z<n and z not in reachable:reachable.add(z);front.append(z)
                assert profiles[t+1]==tuple(h in reachable for h in range(n))
                add('independent_actual_retained_closure_profiles')
    # A fixed final gap1 has no live regeneration obligation at all.
    data=loads(20,(7,4,3,1),{7:1,4:1,3:1,1:1})
    assert all(a==0 for a in data['loads'][-1])
    explicit=shared_history(tuple(reversed(range(8))),(4,3,2,1),harmonic_table(8))
    assert all(not explicit['timing']['profiles'][t][g] for t,g in enumerate((4,3,2,1)))
    assert explicit['pre_entry_credit']>0
    add('noop_free_delayed_entry_positive_credit')
    explicit=shared_history((7,0,2,4,1,3,6,5),(3,2,1),harmonic_table(8))
    assert explicit['old_live_foreign']==explicit['live_foreign']==F(103,30)
    assert explicit['intersection_credit']==3
    assert explicit['live_foreign']-explicit['intersection_credit']==F(13,30)
    add('noop_free_exact_intersection_budget_improvement')
    for n in range(2,7):
        phi=harmonic_table(n);total=[F(0)]*n;count=0
        for x in permutations(range(n)):
            values=defect_clocks(x,phi);total=[a+b for a,b in zip(total,values)];count+=1
        for ell in range(1,n):
            assert total[ell]/count==uniform_defect_mean(n,ell,phi)
            add('all_original_INPUT_shared_defect_clock_means')
    assert strict and release and proper and entry and normal and credits and pending and terminal_refunds
    result=dict(status='passed',counts=A,strict_live_improvements=len(strict),
                strict_example=proper[0],proper_strict_live_improvements=len(proper),
                positive_releases=len(release),positive_pre_entry_credits=len(entry),lean_verified=False,
                noop_free_strict_clock_improvements=len(normal),noop_free_strict_example=normal[0],
                positive_lcm_credits=len(credits),
                positive_pending_terminal_potentials=pending,positive_terminal_clock_refunds=terminal_refunds,
                scope='chronological live semigroup obligations and exact shared-lag Stieltjes budget; no new asymptotic claim')
    Path('scratch-root-live-gap-clock-cover-audit.json').write_text(
        json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print(json.dumps(result,ensure_ascii=False))


if __name__=='__main__':main()
