# Two-state contraction and monotone true frontier values

2026-10-17. Unregistered positive theorem, with actual-permutation checks.
It is a whole-trajectory structural result, not yet a paid-prefix bound.

Fix modulus q and gap g=tq+s. Work in one fixed physical count gauge.
Let K be the convex real polytope defined by the retained q,2g,3g
inequalities. The binary matching count map on integer points is

 F_g(a)_r=a_r-u_r+u_(r+s),
 e_r=a_r-a_(r-s)-t-1_(r<s),     u_r=max(0,e_r).

Use this same continuous piecewise-affine formula throughout K. The2g
inequalities give e_r+e_(r+s)<=0. Therefore positive-e edges r<->r-s
are disjoint. On each open sign region, F_g swaps each active pair of
coordinates with fixed affine offsets, and leaves the others alone.
Its linear part is consequently a permutation matrix. This remains
valid for s=0 (the map is identity) and for two-cycles (at most one of
the two orientations is active).

TWO-STATE THEOREM. For any a,b in K there exists a nonnegative doubly
stochastic matrix D such that

 F_g(b)-F_g(a)=D(b-a).

Proof. The segment a+v(b-a),0<=v<=1, stays in K. Split it at the finitely
many zeros of its nonconstant affine underloads. On each remaining open
segment the derivative along the segment is P(b-a) for a permutation P.
An identically zero underload contributes zero derivative, so choosing
either compatible branch does not affect this directional formula.
Sum the segment lengths times P. They form a convex combination of
permutation matrices and integrate the endpoint difference exactly. QED.

Thus b-a majorizes F_g(b)-F_g(a), for every pair, not only a spatial
translate of one state. A common normalization cannot be chosen separately
for the two states: actual threshold counts are kept in the same gauge.
The result is invariant under adding the SAME constant to both vectors.

ACTUAL RANK INTERVAL. Let X be one actual q,2g,3g-sorted ordinary input,
and let a(v) be its lower-rank counts at integer threshold v. For u<v,

 d=a(v)-a(u)

is the nonnegative runner occupancy vector of keys in [u,v). Thresholding
commutes with the same actual complete g-pass. The theorem therefore says
that every actual rank interval becomes majorized on the runner set.
In particular the number of occupied runners cannot decrease: the convex
function max(1-x,0) counts empty runners on nonnegative integer vectors.
This is a simultaneous statement for all intervals of the same input;
no independent threshold maximum is taken.

TRUE FRONTIER VALUES. Use the genuine rank-separated periodic extension,
X(i+n)=X(i)+n. For a fixed integer rank u, each q-runner has one first
site whose actual key value is at least u. Let their actual values in
increasing order be V_1<=...<=V_q. The smallest is the genuine rank-u key,
so V_1=u. For every integer v>u,

 # {j: V_j<v}=number of q-runners occupied by rank interval [u,v).

Consequently, after every actual matching pass,

 V'_j<=V_j for every j.

This concerns actual key values, including their periodic lifts; it is
not a residue-only surrogate. It holds along the entire same fixed word
whenever each pass has the genuine retained matching parents.

COHERENT VALUE-QUANTILE LAW. At each fixed rank u, match the j-th frontier
by actual value to the j-th output frontier by actual value. This gives
an endpoint-preserving bijection (j=1 is always the genuine key u).
Composing it keeps u and j fixed throughout the whole word. Thus it is
a valid coherent frontier coupling for CF1/CF2: uniform j has one shared
selector cost log q, and the endpoint action is the true ordinary action.
The ghost frontier's actual key value is nonincreasing along this law.

The value-quantile bijection need not preserve g-chains. Accordingly a
positive ghost action may not map to its genuine left destination. If
a quantile's actual value is unchanged during a pass, it is the same
unique actual key, and a positive action then DOES give a literal left
g-jump. Strict value drops require a separate budget; no low moment or
ordinary-fee bound has yet been inferred. Keeping these two cases apart
is essential before using geometry to bound the common whole-word action.

VERIFICATION. The new companion script constructed1500 exact rational
convex combinations of coordinate permutations for q2..16, including
noncomparable pairs. It then used literal finite insertion on all tested
ordinary permutations through n7, checking1180625 true rank intervals
and299688 true frontier value-quantile pairs. All checks passed. The
script writes only its new route-prefixed audit.
