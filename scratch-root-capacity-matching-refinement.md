# Capacity certificates reduce to paid universally matching words

This is a consequence of the OLD retained-conductor Pratt completion
(section432), OLD same-endpoint multiple-gap refinement (MR/SM), and the
capacity certificate VC. It is not a new optimal Shellsort complexity
theorem. Its purpose is to locate the actual power of the new variable-
capacity integer model: at the level of asymptotic order, its two stated
objectives are equivalent to the minimum scans in the matching class.

## CR1. Explicit refinement at an actual checkpoint

At a real fixed-word prefix let S be its held-distance semigroup, with
all distances>=N included. Suppose the next requested gap g is not held.
Let

    H={k>=1:kg<N and kg notin S}, K=|H|, c=1+max H.

The quotient M={k:kg in S} is a numerical semigroup of genus K, so
c<=2K. Indeed, if F=c-1 is a hole, every pair{i,F-i} contains a hole;
including{0,F} and a possible midpoint gives K>=ceil((F+1)/2).
Every quotient distance>=c is therefore genuinely held at this entry.

Execute all smooth multipliers k=2^a3^b<c in decreasing order, using
the physical gap kg, skipping gaps already held. This is a fixed macro:
S and all skips depend only on earlier requests, never on the input.

Before any executed kg, its2kg and3kg orders are held. If the multiplier
is>=c it was held at entry; otherwise it is smooth and occurred earlier,
or was skipped because already held. Preservation retains all of these
orders. Thus EVERY actual helper pass is universally matching. All helpers
are multiples of g, and the last required multiplier is1. They sort each
original g-runner's unchanged key multiset, giving EXACTLY the direct
g-pass endpoint, for distinct keys or binary inputs.

Each successful helper swap lowers the inversion count within that original
g-runner by at least one. Therefore on the same actual entry x,

    W_macro(x)<=W_g(x).                              (CR1)

After the macro, the held closure is also exactly the original closure
S+<g>: all helpers are multiples of g and g itself has been executed.
Replacing all requests inductively therefore preserves arrays and closures
at EVERY original pass boundary, even for nonmonotone/repeated words.
Held requests may be removed; they have no moves but their original scans
are not silently attributed to the refined word.

## CR2. The extra scans have an explicit price

Every executed multiplier is a DISTINCT member of the initial hole set H.
Consequently its true scan cost b obeys

    b<=E_S(g):=sum_(k in H)(N-kg),
    b<=K(N-g),
    b<=P(2K)(N-g),                                  (CR2)

where P(t)=#{2^a3^b<t}=O(log²(t+1)). The last inequality uses c<=2K.
These bounds include unequal runners and every helper's acquisition cost.
The retained-conductor completion itself is old; CR2 explicitly charges
its scans to the incoming request's capacity/hole certificate.

Let U_S(g) be VC2's half-hole upper, namely sum over original g-runners
of v_K(l)=min(binomial(l,2),floor(lK/2)). Then

    E_S(g)<=2 U_S(g).                               (CR3)

To prove this, partition physical hole-distance pairs among the g-runners.
For a runner of length l their number e is at most binomial(l,2). If
K>=l-1, v_K(l)=binomial(l,2), so e<=v_K(l). Otherwise the largest possible
sum over at most K missing lags occurs at lags1,...,K and is
lK-K(K+1)/2<=lK-1<=2floor(lK/2)=2v_K(l). The l1 case is zero. Summing
proves CR3; it does not assume those potential inversion pairs coexist
in any actual input.

For a reduced whole word w, with J,J',B as in VC, the compiled matching
word R(w) consequently satisfies

    B(R(w)) <= J(w)-B(w),
    B(R(w)) <= 2[J'(w)-B(w)],
    W(R(w),x)<=W(w,x) for EVERY original x.          (CR4)

The standard matching bounds independently pay its comparisons/TOTAL:

    C(R(w),x)<=3B(R(w))/2,
    TOTAL(R(w),x)<=3B(R(w)).                        (CR5)

Thus the new scans are explicitly paid. CR4 is not an assertion that
comparisons or TOTAL decrease relative to their actual original values.

## CR3. Exact scope of the optimization equivalence

Let F_N be the minimum scan bill over ALL universally matching sorting
words, the OLD SM/FC optimum. Let A_N=min_w J(w), A'_N=min_w J'(w), with
w ranging over ALL reduced fixed sorting words. Both certificate minima
exist: only distinct nonheld gaps need remain, so there are finitely many
such words. CR4 gives

    F_N<=A_N,       F_N<=2A'_N.                     (CR6)

Conversely a scan-optimal matching word has capacity1 at every noninert
pass. Its J equals2F_N. For J', each runner's floor(l/2)<=l-1, so its
J' is at most2F_N as well. Therefore

    F_N <= A_N <=2F_N,
    F_N/2 <= A'_N <=2F_N.                           (CR7)

This proves asymptotic equivalence between the variable-capacity integer
cover objectives of VC5 and the matching scan problem, with absolute
constants and without imposing any fixed bound on chosen capacities.
It does NOT identify unrestricted actual comparison minimax with F_N.
The certificate can greatly overestimate actual costs, and the proof
does not bound that overestimate by a constant. It also does not settle
the growth of F_N itself between the known classical bounds.

There is a usable construction consequence: if a proposed ALL-N family
achieves a comparison certificate J or J' of order f(N), CR1 gives an
explicit universally matching all-N family with scans, comparisons and
TOTAL O(f(N)), and pointwise no larger moves. Conversely a matching
construction of that scan order already supplies such a certificate.
Thus merely exploiting high chosen capacities within these two prices
cannot achieve an asymptotic order unavailable to matching constructions.
A true advantage of nonmatching words must use sharper structure beyond
these prices, for example an actual joint occupation bound. OLD cubic
retained-order potentials are not asserted to be covered by this equivalence.

## CR4. Independent actual-history audit

`verify_root_capacity_matching_refinement.py` constructs the smooth macros
from full held sets and executes both original and refined insertion
histories. It checks binary as well as distinct-key inputs, nonmonotone
and repeated words, actual2h/3h premises, identical complete arrays and
closures at every original boundary, all scan inequalities, pointwise
move nonincrease, and literal C=B+W-R. No old compiler is imported.

The saved JSON reports PASS for18136 complete histories,60304 noninert
macro requests,97482 executed helpers, and544242 compiled scans. It includes
all permutations through N7 for three word families and varied distinct/
binary words at larger sizes through128. The all-N result follows from
CR1--7; these runs check implementation and boundary accounting only.

Sources reused: section432 in scratch-chebyshev-prime-weighted-critical-refresh.md;
scratch-root-oct28-semantic-matching-macro-optimum.md (SM1--5);
scratch-root-variable-capacity-cover.md. Main goal remains ACTIVE/OPEN.

## CR5. Fixed rough cores force a certificate lower, not an actual-cost lower

The first-exit service theorem RB15 in
`scratch-agent-constructive-single-rough-bridge.md` applies to EVERY
universally matching word with gap cores in a fixed finite set C containing1.
Write core(g)=g/(2^v2(g)3^v3(g)), and define

    E(q)={2^a3^b : q missing but2q,3q held in <2^(a+1),3^(b+1)>},
    K_C=max_(q in C)|E(q)|,
    L_C(N)=(2N/3) ceil(P(N/18)/K_C),
    P(X)=#{2^a3^b<X}.

It proves B(v)>=L_C(N) for matching v over this alphabet. Now let w be
ANY reduced fixed sorting word over the same alphabet, possibly nonmatching
and with insertion capacities that grow with N. CR1's replacement of g
uses only gaps g*2^a3^b, so every helper has EXACTLY the same rough core as g.
The actual endpoint-preserving matching compilation R(w) remains in C.
Combining RB15 with the already proved inequalities CR4 gives

    J(w)-B(w) >= B(R(w)) >= L_C(N),
    J'(w)-B(w) >= B(R(w))/2 >= L_C(N)/2.             (CR8)

Here J=sum_g (kappa_g+1)(N-g), and J'=B+sum_g U_g are precisely VC's
full capacity and half-hole certificates. Every prefix, macro scan and
original gap is included; no independently acquired entry is assumed.
Pratt belongs to the same alphabet and has both certificates O(Nlog^2N).
Thus the minima of THESE TWO CERTIFICATES over arbitrary nonmatching words
with fixed finite core alphabet both have order Theta(Nlog^2N).

One can also combine RB15 with the conductor helper-count bound CR2:

    sum_(active original g) (N-g) P(2 kappa_g) >= L_C(N). (CR9)

These are obstructions to improving the VC certificate on this alphabet.
They are NOT lower bounds for the original word's actual moves, comparisons,
or TOTAL: an upper certificate can overestimate the actual worst input.
In particular W(R(w),x)<=W(w,x) does not permit replacing W(R(w),x) by
B(R(w)). No actual original-cost inequality is inferred in that direction.

The existing refinement verifier now additionally checks mixed rough-core
nonmatching words and literal original/refined histories, verifies every
helper preserves its original core, and checks the first-exit service
assignments on the compiled word against CR8--9. It reuses the actual
compiler audit rather than rerunning an unrelated finite optimization.
