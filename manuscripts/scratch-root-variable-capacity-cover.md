# Variable-capacity whole-word certificates and their exact cover formulation

This extends the OLD fixed-K support/cut equivalence (BK1) to a paid,
gap-dependent capacity chosen by the optimizer. It is a certificate model
for standard complete insertion, not equality with true worst-input cost.
The underlying held-order, capacity and half-hole lemmas are reused.
No improvement of the unrestricted Shellsort asymptotic bounds is asserted.

## VC1. Every fixed word has a capacity certificate

Let S be the positive additive closure of already executed gaps, together
with0 and all distances>=N. Define

    kappa_S(g)=#{j>=1: jg<N and jg not in S}.

The OLD HC theorem identifies this with the maximum number of shifts in
one insertion episode over all arrays in the actual prefix image Fix(S).
If g is held, the entire pass is inert. All later repetitions of an
executed g are therefore inert too. Remove these inert passes; their
removal preserves all subsequent states and saves comparisons/scans.
Trim after the first gap1, which every universal sorting word must contain.
Thus every fixed word has a reduced distinct-gap word covered below.

The following prices are nondecreasing in an integer capacity k>=1:

    p_N(g,k)=(k+1)(N-g).                              (VC1)

For a sharper alternative write N=qg+r,0<=r<g, and define

    v_k(l)=min(binomial(l,2),floor(lk/2)),
    p'_N(g,k)=N-g+r v_k(q+1)+(g-r)v_k(q).             (VC2)

Only levels1<=k<=floor((N-1)/g) are needed. The old half-hole degree
lemma gives the bound v_k(l): all missing runner lags are among at most k
global missing multiples. An inverted center's left/right partner lags
A,B satisfy A,B,A+B in the hole set. If A is nonempty, A and max(A)+B
are disjoint subsets of that set, so degree<=k; the empty case is immediate.
Summing degrees counts every inversion twice. Pair count gives the other
bound in v_k. This proof uses the actual retained orders, not independent
attainment of center capacities.

For a reduced word w=(g_j), let S_j be the true preceding closure and set

    J(w)=sum_j p_N(g_j,kappa_(S_j)(g_j)),
    J'(w)=sum_j p'_N(g_j,kappa_(S_j)(g_j)).

Both are valid complete-history comparison upper certificates. For EVERY
original input x, with B=sum_j(N-g_j), the sharper one gives

    W(w,x)<=J'(w)-B,   C(w,x)<=J'(w),
    TOTAL(w,x)<=2J'(w).                              (VC3)

The unprimed statement is identical with J in place of J'. All scans and
acquisition passes are included. No step of this argument selects an input
after inspecting the history or assumes simultaneous worst-state attainment.

## VC2. An integer cover exactly optimizes either certificate

Introduce one selectable item(g,k) for each legal gap and level. For every
proper numerical semigroup T containing the vacuous tail[N,infinity),
require

    sum_(g not in T, k>=kappa_T(g)) z_(g,k) >=1,      (VC4)
    z_(g,k) in{0,1}.

Use price p or p' in the objective. No at-most-one-level constraint is
needed: if two levels for the same gap are selected, the larger alone
covers every cut covered by either, and costs no more than their sum.
Thus an optimal integer cover selects at most one capacity for each gap.

Necessity: take any reduced sorting word. Against any T, consider its
first request g outside T. The previous actual closure S is contained in
T, so kappa_T(g)<=kappa_S(g). The word's item(g,kappa_S(g)) hits this cut,
and the cover price equals its certificate J or J'.

Sufficiency and explicit compilation: start at S={0} union[N,infinity).
Among selected items, choose the smallest g not in S with kappa_S(g)<=k;
execute its actual complete insertion pass and update to the FULL additive
closure S+<g>. Continue until1 is held. An executed gap is never needed
again; all choices depend only on the selected items and N.

This process cannot get stuck at a proper S, since the constraint for that
very S supplies an eligible selected item. Each step strictly enlarges S,
so there are at most N-1 steps. Capacity and both prices only decrease as
S enlarges. The compiled word's actual certificate is therefore no larger
than the selected cover's price. It genuinely sorts all inputs, and all
its costs are paid by VC3. Combining both directions gives

    min_w J(w)  = min_integer_cover sum p_N(g,k) z_(g,k),
    min_w J'(w) = min_integer_cover sum p'_N(g,k) z_(g,k). (VC5)

Here w ranges over all reduced fixed sorting words, with arbitrary order.
Unlike fixed-K BK1, there is no uniform bounded-capacity restriction.
This is exact only for the stated certificates, not for max_x C(w,x).

## VC3. Even all capacity levels leave the LP at order N log N

Relax z to nonnegative reals (upper bounds1 may be imposed). OLD AB1/2's
harmonic vector supported only at level1,

    z_(g,1)=min(1,24/g),   z_(g,k)=0 for k>1,

hits every cut: the level1 entries are precisely the fundamental gaps.
Its unprimed price is at most48N H_(N-1); the primed price is smaller.
This is a fractional cover, not a distribution on valid sorting words.

For a lower, use all conductor cuts T_t={0} union[t,infinity),2<=t<=N,
with dual weight

    y_t=2(N-t+1)/t.

An item(g,k) occurs in exactly the cuts g<t<=min(N,(k+1)g), because
kappa_(T_t)(g)=floor((t-1)/g). Its dual load is at most

    2(N-g) sum_(t=g+1)^((k+1)g) 1/t
      <=2(N-g) H_k <=(k+1)(N-g)=p_N(g,k).          (VC6)

For the middle bound partition into k blocks jg<t<=(j+1)g; block j
has harmonic mass<=1/j. The final inequality2H_k<=k+1 follows by
induction from k1, since2/(k+1)<=1. Truncation at N only reduces load.
Thus these are valid dual weights simultaneously for ALL gaps and levels.
Their exact objective is

    sum_t y_t=2[(N+1)H_N-2N]=Theta(NlogN).           (VC7)

The sharper price also has a uniform lower comparison. Every nonempty
runner has length l>=k: the maximum allowed k is q or q-1. If l=k,
v_k(l)=k(l-1)/2; if l>=k+1, both the pair cap and floor(lk/2) are at
least k(l-1)/2. Summing runner lengths minus1 gives N-g, hence

    (k+2)(N-g)/2 <=p'_N(g,k)<=p_N(g,k).             (VC8)

In particular p' >=p/2. The same dual divided by2 is feasible for p'.
Both full LP relaxations therefore have Theta(NlogN) order, with absolute
constants, even when the optimizer may choose capacities growing with N.
This is stronger in scope than saying it separately for each fixed K.

## VC4. The missing ingredient is integral or actual-history structure

The classical Poonen comparison theorem applies to every word compiled
in VC2, regardless of order or pass count. Since C<=J'<=J pointwise,

    min_w J'(w), min_w J(w)
      >=Omega(N(logN/loglogN)^2).                   (VC9)

Pratt supplies O(Nlog²N) for both certificates. Thus their full-capacity
integer/LP gaps are at least Omega(logN/(loglogN)^2). This deduction reuses
the classical lower; it is not a new unrestricted lower bound.

Allowing arbitrarily large chosen insertion capacities, or replacing the
per-episode price by this half-hole price, does not remove the linear
relaxation gap. A cheap INTEGER cover would be a real explicit construction
via VC2; a cheap fractional cover does not give one. Conversely an improved
actual-input bound may go beyond either certificate, by controlling joint
occupation of expensive states instead of summing universal per-pass caps.
Even the OLD3/4 cubic price can be sharper than VC2; no claim is made that
VC2 incorporates every retained-order potential or every available upper.
Neither possibility is settled here. All divisor/rank interactions still
have to be paid in any claimed final asymptotic solution.

## VC5. Independent finite audit

`verify_root_variable_capacity_cover.py` enumerates all8916 cap assignments
at N2..9 and all109 finite semigroups at those sizes. It independently
checks cut coverage against deterministic saturation, verifies the actual
failed terminal cut, and compares the minimum cover price against an
independent closure-state shortest-path recurrence for BOTH prices.
It evaluates exact path optima further through N18. These are certificate
optima only. For example at N18 the unprimed optimum is190 and the primed
one136; neither number is claimed to be the true minimax comparison cost.

The audit executes92464 whole original histories (all permutations through
N8 for both selected words), checking per-insertion capacities, final
sorting, exact C=B+W-R and both whole-cost bills. It also verifies9758 exact
rational dual item inequalities and VC8 at sizes through1024. All PASS.
The finite tests calibrate the implementation; VC1--9 supply the all-N
proofs. No solver result or finite growth fit is used as an asymptotic claim.

Dependencies reused: scratch-root-oct28-bounded-capacity-cut-boundary.md;
scratch-root-oct28-cut-lp-asymptotic-boundary.md; OLD half-hole degree lemma;
scratch-agent-poonen-universal-lower-audit-61.md. Main goal remains ACTIVE.
