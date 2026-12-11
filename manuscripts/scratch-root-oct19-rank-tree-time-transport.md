# The actual late part of rank-tree traffic is already O(N log N)

2026-10-19 root continuing the ordinary thin problem. This is a
same-input, whole-word payment for an explicitly defined subset of
the actual moves. It does not pay its premature complement or improve
the ordinary worst-case order by itself. No frozen registration or
Lean verification is claimed.

Use either the original expander word DE1 or the matching compilation
MC4. Let q denote a pass's actual requesting dyadic stage; parents
retain this requesting stage rather than being relabeled by their
own larger gap. Every success in that stage has physical gap g>=q.
On its ONE ordinary input, every original rank threshold tau has
binary inversion area

    M_tau=sum_(rank k<tau) position(k)-tau(tau-1)/2 >=0.

At the entry of each active stage q, DE3/MC5 give simultaneously

    M_tau<=128q^2 for ALL tau=1,...,N-1.                (RT1)

The first stage instead has M_tau<=N^2/4<=q^2, so obeys RT1 too.
No independently attained maxima or independent inputs are added.

Take dyadic integer K>=1. Let T_K be the actual internal midpoints
of the aligned dyadic rank intervals of width2K:

    T_K={ (2j+1)K : j>=0, (2j+1)K<N }.

The last rank interval may be truncated. No physical array padding,
imaginary ranks, or sorting of a padded instance is performed. If
T_K is nonempty then K<N and |T_K|<=N/K. Define

    E_K=sum_(tau in T_K) M_tau.                         (RT2)

For one ACTUAL success a>b at physical gap g, threshold coarea
gives the exact nonnegative drop

    E_K(before)-E_K(after)
      =g # {tau in T_K: b<tau<=a}.                     (RT3)

Equivalently, put c_K(k)=#{tau in T_K:tau<=k}; E_K is the
rearrangement deficit of sum position(k)c_K(k). This version removes
the sorted-state baseline in a coarse squared-displacement potential.
In particular, every success crossing at least one T_K midpoint
costs at least q units of the SAME E_K within stage q. RT1 implies

    W_stage_q(crossing T_K)<=128N q/K.                  (RT4)

This bounds ALL crossing successes, not only those whose numeric
span is comparable to q. For example a success of numeric span1
across a large rank-tree midpoint is included. Every event affecting
the state, including uncounted events and parent calls, stays in the
telescoping E_K history.

For every successful pair of distinct original numeric ranks a,b,
let2K be the width of their smallest common aligned dyadic rank
interval. Equivalently, K is the highest set bit of a XOR b.
Their event crosses that node's midpoint in T_K. Call this event
LATE when its actual requesting scale q<=K, and PREMATURE when q>K.
For a FIXED K, sum RT4 over all active dyadic q<=K. The geometric
sum is at most2K, so the entire late bill assigned to that rank
level is at most256N. There are at most ceil(log_2 N) levels:

    W_late,active <=256N ceil(log_2 N).                 (RT5)

The original DE's inactive tail has O(N) ordinary fee with an
absolute fixed constant. MC's complete finishing tail has
O(N(1+loglog N)^2)=O(N log(2N)) ordinary fee, already paid separately.
Thus both complete words satisfy W_late=O(Nlog(2N)), including
their tail by charging its ENTIRE cost. If there is no active stage,
the corresponding finite-small-N case is paid as in DE/MC.

RT5 is an actual temporal rank-tree transport bound. It sharpens
the description of the unpaid region: every remaining active event
has both original ranks inside a rank node of width2K<2q, and
occurs before the word reaches that node's scale. It cannot be
silently reassigned to a future pass; the same pair need not
successfully exchange again when its rank split becomes coarse.
Any injection from premature traffic into later splitting work
still needs a real original-token ancestry argument.

For several shifted rank trees one may choose one and apply RT5,
but must not buy a fresh NlogN bank for each tree and then claim
all events are covered cheaply. Averaging shifts essentially
recovers a numeric-span over physical-scale price. The fixed-tree
description is useful because the complement lies in explicitly
nested rank intervals, and can be joined to the once-color
repeat-pair and moving-rankblock constraints without throwing
away actual cross-scale compatibility.
