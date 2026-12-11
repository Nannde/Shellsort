# External monotone updates preserve local-cover budgets, but static block covers cost a log

2026-10-14. Root alone. All-size robust block theorem and an EXACT
static fractional-cover method ceiling. Not Lean-verified. This
retains external numeric feedback, rather than freezing the other gates.

## A block may exchange keys with the real surrounding process

Fix a properly colored fixed-role bipartite min/max graph, one input,
and a uniform permutation of all colors sampled before execution.
Choose any block of left slots U and right slots V. Assume every
INITIAL inverse pair with endpoints in U,V is an available edge in
the full graph. This is local inversion cover, with no requirement
that the block be an isolated component. All global gates execute
literally; external exchanges can bring different keys into the block.

Define Phi_(U,V) on its CURRENT actual left values sorted decreasing
and right values sorted increasing, with weights1/max(p,j), as395.
It remains valid when the set of block keys changes. Decreasing any
left slot or increasing any right slot does not increase this Phi:
each sorted left order statistic decreases or stays fixed, and each
sorted right statistic increases or stays fixed. Thus each fixed
rank-indexed inversion indicator can only decrease. This monotonicity
does not assume the numerical labels stay in the block.

For one actual color, its internal matching and all its external
edges have disjoint physical endpoints. Process internal edges first
analytically; then process all external edges. This commutes within
the real matching. Let B_d>=0 be397's internal matching rebate, and
let X_d>=0 be the further decrease of block Phi caused by external
monotone updates, AFTER that internal matching. Both are evaluated
on the SAME actual pre-pass state, with no artificial route changed.

Initially missing internal edges remain ordered; processed internal
edges also stay ordered. Every CURRENT internal inverse is therefore
available and unprocessed. Summing over the GLOBAL remaining colors,
395's complete-block Bellman gives zero expected difference between
the internal successful fee and individual internal Phi drops.
Consequently

    W_internal + Phi_current + sum_actual(B_d+X_d)

is a martingale at the exposed global color rounds. At completion
the block has no cross inversions, so Phi_terminal=0. EXACTLY

    E W_internal + E sum_actual(B_d+X_d)=Phi_initial,
    E W_internal <=Phi_initial<|U|+|V|.

No external gates are suppressed or frozen. The external exchanges'
own fees are not free: this certificate counts only successes with
BOTH endpoints in U,V. A separate charge is needed for external fees.
This theorem strengthens405's immutable-component case, in which
X_d=0 and the numerical key set stays fixed.

## Overlapping and fractional block covers are legitimate

Choose finitely many such blocks (U_b,V_b), and nonnegative fixed
weights alpha_b. These are chosen for the fixed initial input only
as an analysis certificate; they do not alter the algorithm or its
word distribution. Suppose each initially inverted available edge e
satisfies sum_(b:e in U_b×V_b) alpha_b>=1. No initially ordered
available edge can become inverted, so the same edgewise coverage
holds for every actual success. The SAME global color word is used
by all blocks, without any independence requirement. Therefore

    E W <=sum_b alpha_b Phi_b(initial).

One may leave edges uncovered and price that residual graph by194's
degree harmonic budget. External updates only remove its inverse
possibilities, so the conditional degree argument remains valid.
The covered blocks and residual fees must still account for every
actual successful edge. This is a robust general-purpose interface,
not an O(N) bound for arbitrary graph inputs by itself.

## Static cover optimum on the ordinary half rotation

Take the literal H-macro graph Li,Rj with i<=j and input

    y_H=(H,H+1,...,2H−1 |0,1,...,H−1).

EVERY cross pair is numerically inverted initially. Hence an admissible
locally covered block U,V must be a complete AVAILABLE rectangle:
max U<=min V. Its initial Phi is395's complete separated rectangular
cost. For an edge(i,j) in that rectangle, its local left decreasing
rank p is #{u in U:u>=i}, and local right increasing rank q is
#{v in V:v<=j}. The coordinate interval [i,j] contains at least
p+q−1 distinct integers, so

    j−i+1>=p+q−1>=max(p,q).

Assign every AVAILABLE edge a dual price w_(i,j)=1/(j−i+1). Then
each admissible block satisfies

    sum_(e in U×V) w_e <=Phi_(U,V)(initial).

For ANY static nonnegative fractional cover, summing these inequalities
and using coverage>=1 gives

    sum_b alpha_b Phi_b(initial)
      >=sum_(0<=i<=j<H)1/(j−i+1)
      =(H+1)h_H−H=Theta(HlogH).

This is not a supremum/input interchange: ALL edges, rectangles and
prices refer to ONE fixed ordinary numerical input. Overlap and
fractional weights do not escape the lower bound.

The bound is attained EXACTLY by the H left-star blocks
U_i={Li}, V_i={R_i,...,R_(H−1)}, each with weight1. Their Phi is
h_(H−i); they partition all edges, and sum_i h_(H−i)=(H+1)h_H−H.
Thus the exact best static local-cover-Phi certificate for this input,
even among all fractional covers, equals194's harmonic budget.

198 independently proves its true random-COLOR expectation
E_H=sum_(r=0)^(H−1)f_r<2H and E_H/H->2. Therefore the best STATIC
covered-block price loses a factor Theta(logH) on this very same
input. It cannot establish the desired general O(H) mean, regardless
of how cleverly blocks overlap or how weights are optimized.

This does not reject blocks whose partition/weights change through
time with a paid correction, a rank/position coupling outside local
complete-Phi prices, a different potential, or a deterministic order
certificate. It rejects the explicitly defined INITIAL fractional
cover route to a linear bound. Dynamic repricing is precisely the
remaining issue, and403/404/408 already limit simple stock corrections.

## Verification and full-objective boundary

The verifier retains literal external numerical swaps while checking
all small global color words. It separately tests block-Phi monotonicity
under external left decreases/right increases, exact local rebate and
external-drop identity, and terminal local order. Every admissible
small triangular rectangle is enumerated for the dual inequality;
exact star prices attain the bound, with large parameter sums checked
by rational arithmetic. All-size results follow from sorted-order
statistics, proper-color commutation and the dual price proof.

The robust block theorem supplies a useful legal charging interface
for407's full-band graphs with real feedback. The static ceiling says
where it cannot remove the logarithm. Full main matching bounds and
secondary uniform-INPUT expected TOTAL NlogN remain OPEN/ACTIVE;
random WORD successful-shift budgets do not pay dense scanning time.

Completed audit:5256 complete-graph input/block states over30672 global
color/block histories;91584 exposed global conditional martingale
checks and6376 positive external Phi decreases. Sparse macro graphs
give21960 initially covered blocks over131760 complete color/block
histories. The dual certificate checks1291 admissible rectangles,
5376 rectangle-edge inequalities and200 exact dual/star summations.
All final checks passed. The all-size fractional-cover optimum follows
from the dual inequality and the explicit attaining star cover.
