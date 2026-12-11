# Real numeric-key depth accounts in a fixed-role cross history

2026-10-18. Exact positive shared-history accounts. These are weighted
and shallow-depth bounds, not a bound on the full mixed Gray fee.

Consider any finite bipartite compare-exchange history, with m source
sites and m sink sites. Every comparator puts the smaller key on the
source side and larger key on the sink side. Keys are distinct ordinary
numeric ranks. No hypothesis on comparator order is used here.

For a fixed numeric key A define h_A(t) as the number of keys currently
on the source side and larger than A. This is nonincreasing: replacing
a source key X by a smaller sink key Y never increases that count.
If A returns from sink to source, it exchanges with a source key D>A.
That event lowers h_A by one. Consequently, if A leaves source as the
larger key at two different events, its h_A value at the second exit
is strictly smaller than at the first.

For each actual success A=L_i>B=R_j write

    d=#{source keys > A},      c=#{sink keys < B}.

Thus each ordered pair (numeric A, integer depth d) is used by at most
one larger-key exit in the ENTIRE actual history. Symmetrically, each
pair (numeric B, integer depth c) is used by at most one smaller-key
entry. These statements concern keys, and allow repeated use of a
physical source or sink slot with changing values.

They imply, with H_m the harmonic number,

    sum_successes 1/(d+1) <= 2m H_m,
    sum_successes 1/(c+1) <= 2m H_m,                       (NK1)

and, for every integer k>=1,

    #{successes:min(c,d)<k} <= 4m k.                      (NK2)

The extreme c=0 or d=0 case has the sharper count 2m: when A is the
largest source key, moving it to a sink is permanent because all future
source values are no larger; at most m such permanently assigned sink
keys exist. The minimum-sink case is symmetric.

In the mixed Ferrers-hook representation, c and d are exactly the
remaining degrees of the selected source and sink after its actual
exchange. Thus NK2 separates the shallow residual-degree successes
from a core with two large retained neighborhoods. Every D>A and C<B
in that core gives an actually inverted enclosing rectangle D>A>B>C
at that time. Gray equal-valuation geometry then schedules its opposite
corner before the two side corners. That is a concrete possible place
to charge the unresolved harmonic-weight regeneration, while preserving
the real future outside hooks and their congestion.

NK1--2 alone do not give O(m log m) unweighted successes. A general
row-major cross schedule can repeatedly use large depths. No bounded
slot-use conclusion, independent rank reset, or free enclosing-corner
success is inferred here.

For a fixed numeric block I in the interval-process approach, the
restricted h_A counting only keys in I cannot increase at an internal
success. An increase requires an actual boundary event that inserts a
larger I-key onto the source side. Hence the same depth account can be
restarted with a charge to actual boundary insertions. Any coefficient
depending on the finite block size must still be recorded, and shared
interval absorption is required before it becomes a wholephase fee.
