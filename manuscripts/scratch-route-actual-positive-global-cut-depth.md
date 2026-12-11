# Fixed-cut rank-depth clocks persist through the entire ordinary history

2026-10-18. All-size positive ledger. It promotes the numeric-depth
observation of constructive's fixed-role window to EVERY actual ordinary
inversion-exchange history. It does not yet pay the unweighted fee.

Let x be a permutation of ranks 0,...,n-1. Fix one physical prefix cut
p, 0<=p<n-1, and one fixed numeric key A. Throughout the ENTIRE actual
history, including different gaps and nodes, define

    h_A(p;x)=#{i<=p : x_i>A}.

Every ordinary insertion shift exchanges A>B at sites i<j. If the gate
crosses p, it replaces a larger prefix key by a smaller one; otherwise
the prefix multiset does not change. Consequently

    h_C(p;after)<=h_C(p;before) for EVERY rank C,       (GD1)

and a crossing gate A>B decrements h_C by exactly one for B<=C<A.
This is one real prefix-rank matrix, without a fresh phase source or
fixed-role hypothesis.

A departure is a success whose larger key A moves from i<=p to j>p.
Record its actual depth d=h_A(p) immediately before it. Two departures
of the SAME numeric A cannot have the same depth. Between them A must
return from the suffix to the prefix, hence must be the smaller key of
a crossing success D>A. That event lowers h_A(p) by one, while GD1
prevents any increase before the next departure. Therefore

    departure depths of each fixed A strictly decrease. (GD2)

This is true across the entire fixed word. Reinitializing the depth at
each phase would erase genuine shared information.

## An exact potential-drop payment with its terminal reserve

Write H_t=sum_(r=1)^t 1/r and H_0=0. Set

    Phi_p(x)=sum_(A=0)^(n-1) H_(h_A(p;x)+1).

It is nonincreasing by GD1. Pair each departure of A, except possibly
the last one, with the next return of the SAME A. Its depth d costs
1/(d+1). At that return the old h is <=d and decreases by one, so the
actual drop of A's term H_(h+1) is >=1/(d+1). These matched return
intervals are distinct for each fixed A; other keys have separate
potential summands. Any last departure with no later return leaves A
in the final suffix, and h_final<=d. Thus for the actual whole history

    sum_(departures e across p) 1/(d_e+1)
       <= Phi_p(x_initial)-Phi_p(x_final)
          + sum_(A in final suffix) 1/(h_A(p;x_final)+1). (GD3)

Every quantity on the right belongs to this SAME execution. In
particular the reserve cannot be discarded if the final checkpoint is
not the fully sorted permutation. The always-valid cruder bound is

    sum_departures 1/(d_e+1) <= n H_(p+2).          (GD4)

Indeed each A visits a subset of depths0,...,p+1 at most once. A sharper
version uses min(p+1,n-A-1) for each A's maximum depth.

The symmetric suffix clock

    c_B(p;x)=#{i>p : x_i<B}

is also nonincreasing. Smaller-key leftward crossings have strictly
decreasing c-depth for each fixed B, and satisfy the mirrored GD3.
Hence across one fixed physical cut, the TOTAL number of actual
crossings with min(d_e,c_e)<k is at most 2 n k for integer k>=1. This
counts only genuine exchanges, and lasts through every node and gap.

## What is not paid

GD3 charges a deep exchange only by a small harmonic fraction. Summing
it independently over all physical cuts or discarding the depth factor
does not bound W by n log^2 n. A successful shift at distance g crosses
g cuts, and the same exchange must not be counted as g different costs.
The remaining job is to select or average cuts coherently with the
actual Gray gaps, or transfer high-depth cheap events to actual future
deaths of their larger inverted core. The global nonincrease GD1 makes
such a shared ledger possible but does not perform that transfer.

Fresh literal check `scratch-route-actual-positive-global-cut-depth-check.py`
completed2,160 ordinary histories with arbitrary (sometimes unfinished)
gap words,21,840 physical cuts and35,738 successful exchanges. It
checked strict same-key departure depths and the exact GD3 potential
plus terminal reserve using rational arithmetic, as well as the shallow
count. All passed. The finite check validates bookkeeping; GD1--GD3's
return pairing is the all-size proof.
