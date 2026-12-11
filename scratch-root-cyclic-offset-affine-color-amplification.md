# A cyclic-offset bulk orbit forces a color/complete-graph comparison factor

2026-10-14. Root alone. Actual ordinary macroband input, all-size
boundary estimate and sharp subclass asymptotic. Not Lean-verified.
This supplies a necessary constant for395's weaker initial-Phi route,
not a general colored-chain upper or the final Shellsort bound.

## Literal ordinary input with only k+1 active colors

For H>=1 and0<=k<H let

    x_(H,k)=(1,3,...,2H−1 |
             2(H−k),2(H−k+1),...,2(H−1),0,2,...,2(H−k−1)).

At k=0 the right side is simply0,2,...,2H−2. Execute the complete
standard insertion passes H+d, d=0,...,H−1, in a uniformly random
permutation. These are literal two-element-chain passes. At a legal
gate i<=j with d=j−i, if j<k the right key2(H−k+j) exceeds2i+1.
If j>=k, the right key is2(j−k) and the gate is inverted iff d<=k.
Thus every color d>k is initially inert and remains inert forever,
because left values only decrease and right values only increase.
The relative order of colors0,...,k is uniform; no input or state is
reset between these passes.

## Infinite affine interior and a decreasing height

As an analytical reference only, extend the local values to integer
coordinates by L_i=2i+1 and R_j=2j−2k. At any reference prefix they
have the form L_i=2i+ell and R_j=2j+r, with odd ell−r=2s+1.
A full diagonal d swaps every pair iff d<=s. On a swap it sends

    (ell,r) -> (r+2d,ell−2d),    s -> 2d−s−1.

Start s=k. Each effective diagonal strictly reduces s, and once s<0
every diagonal is inert. All previously processed colors exceed the
current s, so the first future effective color is conditionally
uniform over0,...,s. The infinite reference is not used as a legal
algorithm: it encodes the interior of the actual finite history.

Let F_k(pi) be the number of effective reference diagonals under one
word pi restricted to0,...,k. Its expectation f_k obeys

    f_k=1+(1/(k+1)) sum_(d:2d−k−1>=0) f_(2d−k−1),
    f_s=0 for s<0, f_0=1.

This is the same scalar recurrence already proved within198's
different sorted-half reflection model. Here it is derived from the
actual affine interior. Reusing its rational closed form,

    f_(2r−1)=f_(2r)=2−binom(2r,r)/4^r,  r>=1,

gives f_k<2 and f_k ->2. The reference need not have independent
events or independent ranks; one shared color word drives it.

## Uniform finite-history boundary bound

Initially the finite array agrees with the affine reference at every
left coordinate and every right coordinate j>=k. After t of the
colors0,...,k have been processed, both sides agree at every slot

    k(t+1)<=i<H−k(t+1).

Induct on t. Each gate moves at most k in these local coordinates;
any slot at distance k farther from the boundary and its partner were
both in the previous agreement interval. There the finite comparator
and the affine comparator receive exactly the same numerical values.
Colors outside0,...,k are inert in both models and can be discarded
from this induction. Empty intervals make a vacuous, valid assertion.

Take B=k(k+2), covering all t<=k+1. At a processed color d<=k,
every gate with i in[B,H−B−k) lies completely in the agreement core.
If the reference swaps, those gates all swap in the finite array;
if the reference does not swap, none does. At most2B+k left positions
lie outside this guaranteed core, including the missing top partners.
Thus, WORD BY WORD, including all real finite background exchanges,

    |W_(H,k)(pi)−H F_k(pi)| <= E_k,
    E_k=k(k+1)(2k+5).

For k=0 equality is literal. If H<2B+k, the per-color bound follows
from0<=actual fee<=H, so the estimate also holds at small H. Averaging
the same histories gives |E_WORD W_(H,k)−H f_k|<=E_k. This is a
boundary estimate for one explicit input family, not a general upper.

## Complete-graph Phi is independent of the physical offset

Every input x_(H,k) has identical left and right rank sets.395's
complete-graph joint potential therefore has the same initial value
for EVERY k. With left odd keys sorted decreasing and right even
keys increasing, L_p>R_j iff p+j<=H+1. Put n=floor((H+1)/2). Then

    Phi_H=sum_(p+j<=H+1)1/max(p,j)
         =4n−2H−h_n+2(H+1)(h_H−h_n),
    Phi_H/H -> 2 log2.

At max(p,j)=r<=n, there are2r−1 terms; at r>n there are2(H+1−r),
which proves the closed form. Harmonic differences give the limit.

Choose k(H)=floor(H^(1/4)) for H>=16. Then k ->infinity and E_k=o(H),
so the actual same-input COLOR process has

    E_WORD W_(H,k(H))=(2−o(1))H,
    E_WORD W_(H,k(H))/Phi_H ->1/log2.

Hence if a universal constant C satisfies
E_COLOR W(x)<=C Phi(initial x) for every ordinary macroband input,
it MUST satisfy C>=1/log2≈1.442695. This establishes no matching upper
and does not disprove finite C. It also shows that a factor2H linear
macroband upper, if proved generally, has the correct leading constant
already within this explicit family (198 had another such subclass).

At k=0 the COLOR cost is exactly H while the complete-graph expected
cost remains Phi_H. Thus physically reordering the SAME side rank
sets can change the actual COLOR expectation from H to(2−o(1))H,
with zero change in the initial complete-graph potential. A future
joint upper must accommodate that positional dependence. This is not
the earlier fallacy of replacing all inputs by internally sorted halves.

## Independent verification and boundary

The verifier directly executes complete standard insertion passes on
distinct numeric keys and separately updates the two affine offsets.
It checks agreement cores at every prefix, paid moves and the uniform
wordwise boundary estimate; small complete color laws are enumerated.
Exact Fraction recurrence and closed form are checked separately, as
is395's direct Phi sum versus the shell-count formula. Larger examples
remain bounded checks, not the proof of the asymptotic statements.

Completed audit:257 exact recurrence/closed-form values;40319 complete
full-color words and459 complete restricted active words;200 larger
sampled histories;297 initial-Phi identities;529606 exact agreement-core
slot checks,347204 ordinary prefix checks and40978 wordwise boundary
checks. Eight integer scaling cases check the fourth-root constructor.
All final checks passed. Sampled histories are explicitly not all-size
evidence; the induction and uniform restriction prove the asymptotics.

The general linear macroband expectation remains OPEN. Neither the
deterministic all-input word choice nor cross-band compatibility follows.
The secondary uniform-INPUT average TOTAL NlogN question remains OPEN;
these full macroband words still make H(H+1)/2 key comparisons, whatever
k is and whatever their successful-shift expectation is.
