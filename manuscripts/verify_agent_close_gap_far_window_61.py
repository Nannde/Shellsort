"""Actual paid old Q pass, first (Q-1) far swap, and descendant birth window."""
from fractions import Fraction
import json
from pathlib import Path

from verify_agent_budget_guarded_extraction_61 import sortpass
from verify_agent_actual_birth_traffic_ledger_61 import positions
from verify_agent_far_clipped_radius_ledger_61 import variations


def packet_inversions(x,lo,mid,hi):
    upper = total = 0
    for a in x:
        if mid<=a<hi:
            upper += 1
        elif lo<=a<mid:
            total += upper
    return total


def source(Q,chain_length):
    assert Q>=8 and Q&(Q-1)==0
    n = Q*chain_length
    p = [None]*Q
    p[0] = 3*Q//4
    p[Q-1] = 5*Q//8
    for r in range(Q//4,3*Q//8):
        p[r] = Q//2+r-Q//4
    unused_r = [r for r in range(Q) if p[r] is None]
    unused_p = [v for v in range(Q) if v not in p]
    for r,v in zip(unused_r,unused_p):
        p[r] = v
    assert sorted(p)==list(range(Q))
    y = [p[r]*chain_length+k for k in range(chain_length) for r in range(Q)]
    z = list(y)
    z[0],z[Q] = z[Q],z[0]
    return y,z,p


def main():
    rows = []
    for Q in [8,16,32,64,128]:
      for chain_length in sorted({8,Q}):
        n,q = Q*chain_length,Q-1
        y,z,p = source(Q,chain_length)
        assert sorted(y)==list(range(n)) and sorted(z)==list(range(n))
        old_gaps = []
        g = 2*Q
        while g<n:
            assert all(z[i]<z[i+g] for i in range(n-g))
            actual,_,w,_ = sortpass(z,g)
            assert actual==z and w==0
            old_gaps.append(g)
            g *= 2
        restored,_,paid_old,_ = sortpass(z,Q)
        assert restored==y and paid_old==1
        Fentry = sum(abs(i-a) for i,a in enumerate(y))
        if chain_length==8:
            assert Fentry<=4*n*Q
        old_far,_ = variations(positions(z),positions(y),Q)
        assert old_far==Q
        assert sum(abs(i-a) for i,a in enumerate(z))==sum(abs(i-a) for i,a in enumerate(y))
        A,B = y[0],y[q]
        assert A==3*n//4 and B==5*n//8
        first = list(y)
        first[0],first[q] = first[q],first[0]
        far,_ = variations(positions(y),positions(first),q)
        assert far==q
        assert sum(abs(i-a) for i,a in enumerate(y))==sum(abs(i-a) for i,a in enumerate(first))
        lo,mid,hi = n//2,5*n//8,3*n//4
        assert packet_inversions(z,lo,mid,hi)==packet_inversions(y,lo,mid,hi)
        birth = packet_inversions(first,lo,mid,hi)-packet_inversions(y,lo,mid,hi)
        assert birth==Q//8
        crossed = [r for r in range(1,q) if lo<=y[r]<mid]
        assert crossed==list(range(Q//4,3*Q//8))
        assert all(first[0]>first[r] and Q//4<=r<3*Q//8 for r in crossed)
        after,_,whole_moves,_ = sortpass(y,q)
        assert all(after[i]<after[i+Q] for i in range(n-Q))
        whole_far,_ = variations(positions(y),positions(after),q)
        rows.append(dict(Q=Q,N=n,old_chain_length=chain_length,
                         current_q=q,gap_decrement=1,
                         entry_footrule=Fentry,
                         entry_mean_factor=str(Fraction(Fentry,n*Q)),
                         coset_permutation=p,earlier_inert_binary_gaps=old_gaps,
                         previous_complete_pass_moves=paid_old,
                         previous_normalized_far_birth=1,
                         first_current_swap_ranks=[A,B],
                         first_current_swap_Fdrop=0,
                         first_current_normalized_far_birth=1,
                         child_packet=[lo,mid,hi],
                         first_swap_net_packet_births=birth,
                         first_swap_new_spans=crossed,
                         whole_current_moves=whole_moves,
                         whole_current_normalized_far_birth=str(Fraction(whole_far,q)),
                         child_stock_before=packet_inversions(y,lo,mid,hi),
                         child_stock_after_complete=packet_inversions(after,lo,mid,hi)))
    result = dict(all_checks_passed=True,exact_two_paid_cases=len(rows),rows=rows,
                  scope='local producer window counterexample; no whole-pass birth lower')
    Path('scratch-agent-close-gap-far-window-audit-61.json').write_text(
        json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result))


if __name__=='__main__':
    main()
