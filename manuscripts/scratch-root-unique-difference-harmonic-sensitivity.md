# Random-color single-rank sensitivity is unbounded; compatible traffic stays linear

2026-10-14. Root alone. Exact all-size construction, not Lean-verified.
This disproves the general constant marginal gate left OPEN in391/392.
It does not disprove a linear expected macroband bound for one input.

## A legitimate color law with independent active edge priorities

For m>=1 let H>=m²+1. In the macroband on2H ordinary array positions,
use left source coordinates A={0,...,m−1} and right sink coordinates
B={m,2m,...,m²}. These indices lie in0,...,H−1. All source-sink pairs
are legal chain edges i<=j. Their diagonal colors

    d=m(j+1)−i,  0<=i,j<m,

are pairwise distinct and exhaust1,...,m²: for fixed j their range is
mj+1,...,m(j+1). A uniform permutation of all H macro colors therefore
restricts to a uniform permutation of the m² active edges. This is a
proved premise-matching embedding of random EDGE order into random
COLOR order; no general equivalence between the laws is assumed.

Assign the m active left keys the ranks H,...,H+m−1, and the m active
right keys H−m,...,H−1, in any order inside each set. Fill all remaining
left positions with0,...,H−m−1 and all remaining right positions with
H+m,...,2H−1, each once. Every dummy left key is less than every active
key and every dummy right key greater than every active key. All gates
touching a dummy are numerically inert forever; active keys stay in
active slots. Thus the ENTIRE ordinary successful-shift cost is exactly
that of the active complete bipartite min/max process, not merely a
threshold lower bound. All macro gaps H+d have chain length at most2,
so complete standard insertion passes implement these gates literally.

The full word still pays every pass's comparisons; no total-time upper
is inferred from the sparse successful-shift cost.

## Directional sensitivity of complete bipartite random-edge matching

Use392's two adjacent binary thresholds with their SAME uniform active
edge order. Write A(p,q) for expected future alpha with p source slots
INCLUDING a left marker and q sinks. Write B(s,t) for expected future
alpha with s sources, t ordinary sinks PLUS one right marker. Alpha is
the actual larger-endpoint marker credit, not matching cardinality.
All common background matches remain present.

Whenever sources and sinks exist, the first active edge is uniform
over the current complete bipartite graph. Matching removes its two
vertices in the corresponding protocols. If it misses the marker it
is common to both; if it hits the marker it moves the discrepancy to
the other endpoint. The remaining active edge order is uniform after
restriction. Hence the exact recurrences are

    A(p,q) = [(p−1) A(p−1,q−1) + 1 + B(p−1,q−1)] / p,
    B(s,t) = [A(s,t) + t B(s−1,t−1)] / (t+1).

The first holds for p,q>=1, the second for s>=1,t>=0. Boundary values
A(p,0)=0, B(0,t)=0; in the t=0 formula A(s,0)=0 and the multiplied
undefined negative-index term is omitted. A(0,q) is never required
except as a zero-coefficient placeholder, set0 for convenience.
For positive q, A(1,q)=1. No independence of the two protocols is used.

Let h_k=sum_(r=1)^k 1/r, h_0=0. Simultaneous induction gives

    A(p,q)=1+(h_q−h_(q−p+1))/2,                  1<=p<=q,
    B(s,t)=[h_t−h_(t−s+1)+(s+1)/(t+1)]/2,       1<=s<=t.

For the A formula, substitute B(p−1,q−1); the p=1 case is a boundary.
For the B formula use h_t=h_(t−1)+1/t; the s=1 case uses B(0,t−1)=0.
These are algebraic identities for all valid indices, not extrapolated
DP values. In particular for a balanced initial left marker,

    A(m,m)=(1+h_m)/2.

There is also a convenient reflected identity. Reversing the two
vertex sides and complementing the ternary values exchanges alpha and
beta and preserves uniform complete-graph edge order. If p<=q, every
source in the p-by-q greedy matching is eventually matched (a final
unmatched source and sink would have matched at their edge), so a left
marker ends right with probability1. Thus alpha−beta=1 word by word,
and

    B(s,t)=A(t+1,s)−1=(h_s−h_(s−t))/2,          0<=t<s.

The s=t case is already given above and equals h_s/2.

## All-H failure of a constant single-rank budget

The marked lowest active high rank a=H in the embedded ordinary input
has p=q=m. Therefore its EXACT expected larger-endpoint credit is
(1+h_m)/2. For EVERY H>=2 choose m=floor(sqrt(H−1)); all unused slots
and colors are inert, as above. This gives

    sup_(ordinary rank-input states) E_WORD alpha >= (1+h_m)/2
      = (1/4) log H + O(1) = Omega(log H).

The logarithm is natural in the asymptotic identity. Thus no all-H
constant upper on each separate marked rank can prove the desired
linear macroband expectation. This is an actual random-COLOR chain-
graph counterexample, not a random-edge-law analogy or a deterministic
bad word with tiny probability. It establishes a lower on the marginal
envelope only; no matching general upper on that envelope is asserted.

The separate H10 three-halves boundary note supplies a smaller exact
counterexample to the specific3/2 bound. Here m=4,H=17 already gives
A(4,4)=37/24>3/2 and m grows arbitrarily. The structured391 reflection
bounds remain valid within their original sorted-half scope.

## The SAME input has only linear total expected successful shifts

The rank-H witness is not independently chosen for each rank. Keep
the full embedded numeric input and one common edge/color word law.
For high active rank a=H+m−p, p=1,...,m, its lower-threshold sources
are exactly those p high ranks; its m sinks are the active lows.
Its expected alpha is A(p,m). For low active rank a=H−m+t,
t=0,...,m−1, its expected alpha is B(m,t)=A(t+1,m)−1. Every dummy
rank has zero alpha because all its numeric gates are inert.
Thus actual alpha credits integrate along ONE rank-revelation path:

    E_WORD W = sum_(p=1)^m A(p,m) + sum_(t=0)^(m−1) B(m,t)
             = 2 sum_(p=1)^m A(p,m) − m
             = 2m − h_m.

The last identity uses sum_(r=1)^m h_r=(m+1)h_m−m. The central rank
has logarithmic expected credit while the average high-rank credit is
3/2−h_m/(2m), and the whole active input pays fewer than2m moves in
expectation. This is exact compatibility and amortization, not a sum
of independently attained marginal maxima. The result shows why
failure of a uniform single-rank bound does not settle the macroband
linear-mean question in either direction.

## Verification and research consequences

An independent ordinary insertion C++ replay enumerates every active
edge order for m1..3 (the sole inert color may be fixed first without
changing any route), records alpha for EVERY numeric rank and total
successful shifts, and compares them to the formulas. Exact current-
state392 DP is separately tested on larger sparse embeddings and on
rectangular source/sink cases. Rational recurrence checks cover many
indices; the all-size claims follow from the uniform restriction,
complete-graph deletion and symbolic induction just given.

Completed audit:6368 exact rational recurrence/closed-form checks;
362905 independent ordinary full active-word histories with34 full
numeric-rank credit comparisons;18 direct small rectangular cases over
83761 edge words;27 exact sparse-macro DP checks and240 distinct-color
geometry parameter checks. Larger central cases m4/5/6 at H17/26/37
give37/24,197/120,69/40 with175/756/3234 DP states. All completed exact;
the all-size formulas use the proofs above, not finite extrapolation.

The main next gate is an amortized bound over one numeric rank path,
or a different joint dynamic potential. General constant marginal
sensitivity is now FALSE.391 joint background balances and389 signed
input correction remain usable; background freezing is still invalid.
387's general band embedding and386's deterministic all-input
derandomization boundary remain separate obligations. Main worst-case
matching and secondary uniform-INPUT expected TOTAL NlogN remain OPEN.
