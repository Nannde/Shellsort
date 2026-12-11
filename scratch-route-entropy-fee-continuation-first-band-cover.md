# Exact first-band numeric cover and the cross-segment debt in later bands

2026-10-17. Unregistered positive geometric result. This is not a wholeword
fee theorem or an asymptotic Shellsort improvement. No frozen file is changed.

Consider ONE actual entry permutation and a gap interval I=[A,B], with
A>0 and 2A>B. Assume the current held semigroup contains every integer in

    [2A-B,A) union (B,2B-A].                            (FC1)

Assume also the real long-gap orders that make the band a fixed-role
min/max process. Let E consist of its initially inverted pairs whose
physical gaps are in I. Source and sink roles are the genuine physical
roles; all numeric comparisons below refer to the same actual entry.

THEOREM. In every connected nontrivial component of E, EVERY source/sink
pair whose source key is larger than its sink key is already an edge of E.
Thus every component meets the exact numeric-cover premise of the existing
local-cover budget, with no independently maximized component input.

THREE-EDGE CLOSURE. For a path s0--t0--s1--t1, where s are sources and t
are sinks, write a=t0-s0,b=t0-s1,c=t1-s1. All three are in [A,B]. Its end
cross pair has physical distance d=t1-s0=a-b+c, so

    0<2A-B <= d <=2B-A.

If x[s0]>x[t1] and d lies outside [A,B], (FC1) says their pair is already
ordered at entry, a contradiction. If d lies inside, it is an inverted
band edge by definition. This proves the required three-edge closure.

FROM THREE EDGES TO A WHOLE COMPONENT. Suppose a missing inverse cross
pair (s0,t_last) has a shortest alternating path in E of length 2k+1.
The length-three case has just been excluded. For k>=2, let the first
four vertices be s0,t0,s1,t1. If x[s0]>x[t1], three-edge closure supplies
the chord (s0,t1), contradicting shortestness. Otherwise

    x[s1]>x[t1]>=x[s0]>x[t_last].

The shorter subpath from s1 to t_last cannot be a missing inverse cross
pair, by minimality. Hence (s1,t_last) is an edge. Apply three-edge closure
to s0,t0,s1,t_last to obtain the supposedly missing edge (s0,t_last).
This proves full numeric cover. No bound on component physical diameter
is needed; components may extend through many alternating edges.

APPLICATION TO THE GENUINE FIRST HALF-CONDUCTOR BAND. Let q=2w and start
from the actually held q,q+1 class. Its conductor is q(q-1), so set

    H=q(q-1)/2=(w-1)q+w.

The ORIGINAL semigroup holes in [H,H+q) are exactly the consecutive
interval I=[H,H+w-1]. Its lower outside triple-combination strip is

    [(w-1)q+1, H),

whose residues 1,...,w-1 lie in row w-1 and hence are held. Its upper
strip is

    [wq, wq+w-2],

also held. Thus (FC1) is exact, and all initial first-band components
have numeric cover. Real 2g,3g parents are held because 2g>=q(q-1).
This establishes a true first-band geometric simplification for every
ordinary length, not just a periodic source or small finite enumeration.

The established numeric-cover theorem consequently gives a linear
expected first-band move bound under a uniform RANDOM WORD order on this
one gap set. It does not by itself select one fixed word good for all
inputs, and it does not prove the deterministic Gray price. Indeed a
numeric ascending order can have a much larger actual fee even on this
same covered class. The useful forward obligation is to control Gray
record/refund behavior INSIDE this covered component structure.

WHY THE PROPERTY CANNOT BE RESTARTED FOR FREE. At q=16, after the first
band the actual next conductor is 112 and the next H is 56. The original
holes in [56,72) are [56,63] union [68,71]. Take source positions 0,15
and sink positions 71,86. The three path gaps are 71,56,71, while their
missing end cross gap 86 is another original <16,17> hole. A topological
sort of the genuine 16,17 positional orders plus both sinks below both
sources gives an ordinary N=87 permutation with source values 61,62 and
sink values 52,60. Its complete first band (gaps>=120) is genuinely vacuous,
so the bad second-band component is actually reachable. It has no free
entrance assumption. The new cover script's --second-band mode constructs
and verifies this finite ordinary witness directly.

The remaining positive research therefore concerns the signed debt of
cross-segment alternating paths. Individual components and bands cannot
simply be declared covered after each conductor reduction. For Gray's
two-segment basis, the omitted cross edge is a concrete actual positional
and rank interval, which can be retained in the common wholeword account.
