"""Exact rank credit via two binary greedy matchings, retaining background.

Only globally inert colors are omitted; no marker-only freezing. Exact
Fraction DP remains exponential. Limits report UNKNOWN, never a proof.
"""
from fractions import Fraction
from functools import lru_cache
from time import monotonic


class SearchLimit(Exception):pass


def expected_rank_credit(H,low_mask,marker,max_states=200000,timeout_seconds=12):
    N=2*H;assert H>=1 and 0<=marker<N and 0<=low_mask<1<<N
    assert not (low_mask>>marker&1)
    start=monotonic();states=0;transitions=0
    gates=[[(i,H+i+d) for i in range(H-d)] for d in range(H)]
    def eligible_colors(low,upper):
        active=0
        for d in range(H):
            for i,j in gates[d]:
                if ((low>>j&1) and not(low>>i&1)) or ((upper>>j&1) and not(upper>>i&1)):
                    active|=1<<d;break
        return active
    @lru_cache(None)
    def recur(low,pos):
        nonlocal states,transitions
        states+=1
        if states>max_states or monotonic()-start>timeout_seconds:raise SearchLimit()
        upper=low|1<<pos
        active=eligible_colors(low,upper)
        if not active:return Fraction(0)
        # Inactive colors have no edge between currently unmatched vertices
        # in EITHER greedy matching; vertex sets only shrink. They are
        # permanently inert and can be restricted out of the uniform law.
        # An already processed color cannot contain a currently eligible
        # edge: its endpoints have never matched, so it would have matched
        # when that color was processed. No past-color subset is needed.
        total=Fraction(0)
        leftmask=(1<<H)-1
        before=2*H-(low&leftmask).bit_count()-(upper&leftmask).bit_count()+\
               (low>>H).bit_count()+(upper>>H).bit_count()
        for d in range(H):
            if not(active>>d&1):continue
            lower_new=low;upper_new=upper;credit=0
            for i,j in gates[d]:
                swap_low=(lower_new>>j&1) and not(lower_new>>i&1)
                swap_upper=(upper_new>>j&1) and not(upper_new>>i&1)
                credit+=int(swap_low and not swap_upper)
                if swap_low:lower_new^=(1<<i)|(1<<j)
                if swap_upper:upper_new^=(1<<i)|(1<<j)
                assert lower_new&~upper_new==0 and (upper_new^lower_new).bit_count()==1
            newpos=(upper_new^lower_new).bit_length()-1
            after=2*H-(lower_new&leftmask).bit_count()-(upper_new&leftmask).bit_count()+\
                  (lower_new>>H).bit_count()+(upper_new>>H).bit_count()
            assert after<before
            total+=credit+recur(lower_new,newpos);transitions+=1
        return total/active.bit_count()
    try:
        value=recur(low_mask,marker)
        return dict(status='exact',H=H,lowMask=low_mask,markedInitialPosition=marker,
                    expectedLargerRankCredit=str(value),memoStates=states,
                    activeColorTransitions=transitions,
                    scope='ONE fixed rank-input state; not a maximum over inputs or all-H upper')
    except SearchLimit:
        return dict(status='unknown',H=H,lowMask=low_mask,markedInitialPosition=marker,
                    memoStates=states,activeColorTransitions=transitions,
                    reason='explicit state/time bound reached; no exact value claimed')


def ternary_input(code):
    marker=code.index(1)
    assert code.count(1)==1 and len(code)%2==0
    low=sum(1<<r for r,c in enumerate(code) if c==0)
    return len(code)//2,low,marker


if __name__=='__main__':
    from pathlib import Path
    import json
    data=json.loads(Path('scratch-root-macro-rank-credit-envelope-lab.json').read_text())['rows']
    rows=[]
    for report in data:
        entry=max(report['rows'],key=lambda r:r['maxCreditSum'])
        result=expected_rank_credit(report['H'],entry['lowMask'],entry['markedInitialPosition'])
        if result['status']=='exact':
            assert Fraction(result['expectedLargerRankCredit'])==Fraction(entry['maxExpectedCredit'])
        rows.append(result)
        Path('scratch-root-coupled-greedy-matching-rank-credit-lab.json').write_text(json.dumps(
            dict(scope='Bounded exact feedback-preserving rank-credit DP. UNKNOWN rows '
                       'excluded, no all-H marginal maximum theorem.',rows=rows),indent=2),encoding='utf-8')
        print(json.dumps(result),flush=True)
    for H in [8,10,12,14]:
        split=(H+1)//2;pos=H//3
        left=[2 if i<split else 0 for i in range(H)];left[pos]=1
        right=[2 if i<H//3 or i==H-2 else 0 for i in range(H)]
        h,low,u=ternary_input(left+right)
        result=expected_rank_credit(h,low,u)
        rows.append(result)
        Path('scratch-root-coupled-greedy-matching-rank-credit-lab.json').write_text(json.dumps(
            dict(scope='Bounded exact feedback-preserving rank-credit DP. UNKNOWN rows '
                       'excluded, no all-H marginal maximum theorem.',rows=rows),indent=2),encoding='utf-8')
        print(json.dumps(result),flush=True)
