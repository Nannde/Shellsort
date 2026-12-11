# Genuine checkpoints do not imply a genuine common-input history

2026-10-14. This note supplies two independent temporal compatibility
counterexamples and the exact complete-allocation closure condition. It reuses
the complete-pass chain uniqueness of §335 and the common-input weighted
pushforward of §270. The probability and parity arguments are classical;
no priority claim is made. None of this proves a new asymptotic Shellsort
bound, and these results have not been checked in Lean.

## An exact cost gap with genuine checkpoint laws

Let N=6 and take the fixed complete gap word (5,3,2,1). The accompanying
`scratch-root-coherent-checkpoint-temporal-witness.json` specifies five laws
on actual permutations. Their support sizes are 14,8,5,5,1. Each law is
supported on states sorted at **every earlier gap in this word**; all static
permutation, position, matching, and odd-set inequalities consequently hold
in expectation. At every transition q they also satisfy:

1. For each original rank a, the distribution of p_a modulo q is unchanged.
2. Every fixed-lag ordered two-threshold tail
   T_L(u,v)=sum_i 1{x_i>=v,x_(i+L)<u}, u<=v, is nonincreasing in expectation.
3. Stage fees are genuine insertion-pass moves on the supported pre-states.

Nevertheless the expected stage move fees are

    1, 23/11, 36/11, 21/11,

whose sum is 91/11, whereas enumeration of **all 720 original inputs** gives
true worst whole-word moves 8. The cost histogram is

| Moves | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| Original inputs | 1 | 13 | 60 | 144 | 201 | 171 | 92 | 32 | 6 |

This is an exact rational feasible relaxation witness, independent of the
floating solver used to discover it. It is not a feasible actual history.
Running the **same initial mixture** honestly through the word costs only
62/11 expected moves. Thus later laws are redistributing mass between
unrelated original histories rather than following that initial mixture.

The first rank-pair failure occurs already at q=5 for ranks (0,1):

| Residues (p_0 mod5,p_1 mod5) | Before | Proposed after |
|---|---|---|
| (2,0) | 1/22 | 0 |
| (2,4) | 7/22 | 4/11 |
| (3,0) | 1/22 | 1/11 |
| (3,4) | 1/22 | 0 |

All individual residue marginals still agree. The joint chain membership
does not. The standalone verifier checks full actual pushforwards as well
as 24 unary conservations, 300 ordered tail inequalities, 2912 independent
literal/inversion/record cost checks, and 5040 allocation-uniqueness checks.

An independently checked sparse integer dual now proves that adding
order-two residue laws gives upper bound8 in this particular six-key
relaxation. A genuine trajectory attaining8 supplies the matching primal.
The explicit potential below explains this finite certificate. Separate
searches for N=7 returned10 and12 for words (6,4,3,2,1) and (5,3,2,1);
those floating search outputs still lack independent exact upper
certificates and imply no general closure.

## No fixed labeled-rank marginal order closes every transition

For any fixed k>=1, put t=max(k+1,3), N=2t. For a bit word b in {0,1}^t,
let x(b) concatenate adjacent increasing-rank pairs, swapping pair i iff
b_i=1:

    (0,1) or (1,0), (2,3) or (3,2), ..., (2t-2,2t-1) or reversed.

Let mu_even and mu_odd be uniform laws on respectively even and odd bit
parity. The supports are disjoint. Each law has 2^(t-1) equally weighted
genuine permutations. Every x(b) is sorted at every gap q>=2: comparisons
between different pairs always increase, and positions within the same
pair are distance1. Therefore every complete q>=2 pass is the identity on
each support state.

The position of rank a=2i+epsilon is exactly

    p_a = 2i + (epsilon xor b_i).

Any set of at most k labeled positions depends on fewer than t bits.
Both parity laws induce the same uniform law on every such set of bits,
so **all joint physical-position laws on <=k ranks agree**, a stronger
statement than agreement of chain-residue laws at any chosen gap.

They also have identical full two-rank position laws, even when k=1,
because t>=3. Each fixed-lag pair/threshold observable is a sum of functions
of at most two ranks. Consequently every expected e/f pair-lag variable,
every ordered two-threshold tail, and every pair-additive observable agrees.
In particular all §334 tail inequalities hold with equality for the fake
transition mu_even -> mu_odd at q=2.

But Q_2 is the identity on these states, so its actual pushforward is
mu_even, not mu_odd. Their total variation distance is 1. The full residue
assignment records the bit parity and rejects the transition. This proves
insufficiency of every **fixed** rank-marginal order, even with genuine
checkpoints and all expected pair-lag tails.

This family does **not** exhibit a cost gap at every order: both laws have
the same expected final gap1 moves t/2, and all gaps>=2 cost zero. It does
not show that a bounded-order observable cannot yield a useful valid upper
bound, that every polynomial relaxation fails, or that an efficient
compressed potential is impossible. It only refutes exact temporal-law
closure by this fixed-order family of conservation constraints. In
particular this is a distributional ambiguity result, not a pair of
deterministic arrays with identical complete pair-position tables.

## The exact closure condition and its price

For a genuine permutation x define the full labeled chain allocation

    A_q(x) = (p_0(x) mod q, ..., p_(N-1)(x) mod q).

On q-sorted permutations A_q is injective: the assigned ranks in each
residue chain must occupy that chain's slots in increasing order. For
arbitrary probability laws mu,nu on genuine states, with nu supported on
q-sorted states,

    nu = (Q_q)_*mu  iff  (A_q)_*nu = (A_q)_*mu.

Necessity is rankwise chain preservation. For sufficiency, each allocation
has exactly one sorted representative, so equality of allocation-law mass
forces precisely the actual pushforward mass on that representative.
This holds also for q>=N, when complete sorting is the identity. Applying
the condition at each fixed-word transition recovers one common initial
law and its entire actual deterministic orbit, never fresh checkpoint laws.

For nonnegative unnormalized measures the same pushforward argument holds.
The cumulative-cost risk measure must first be tilted at the pre-state:

    rho_next = (Q_q)_*(exp(theta*c_q) rho_pre).

Equivalently compare the next allocation law with the allocation law of
the **tilted** incoming measure. Untilted marginal conservation does not
encode cumulative-cost risk; this reuses §270 rather than replacing it.

The full allocation law has many patterns. This equivalence gives an exact
reference model, not a small efficient potential. The research obligation
remains to bound a common-input history without paying to enumerate that
law, and to prove an all-input budget for the burst candidate or a matching
lower bound over all fixed words. Fixed-order ambiguity does not settle
either obligation.

## A positive finite potential using only four chain indicators

The exact six-key dual simplifies to eight nonzero integer terms: four
normalization budgets (1,3,2,2), and four residue-indicator prices -1.
It uses no tail-contraction prices. On a genuine permutation define

    A_3(x) = 1{p_5 mod3=0}
             + 1{(p_0 mod3,p_1 mod3)=(2,0)}
             + 1{(p_2 mod3,p_3 mod3)=(2,0)},
    B_2(x) = 1{p_0 mod2=p_2 mod2=1}.

A_3 is invariant under a complete gap3 pass; B_2 is invariant under a
complete gap2 pass. The stage state domains are all genuine permutations
sorted at every earlier gap, with sizes 720,360,75,13,1. On these domains
the following four pointwise inequalities hold respectively:

    W_5(x) <= 1,
    W_3(x) <= 3-A_3(x),
    W_2(x) <= 2+A_3(x)-B_2(x),
    W_1(x) <= 2+B_2(x).

The first is immediate from the sole gap5 comparison. The remaining finite
inequalities are verified on **all** 360,75,13 possible stage states,
independently of any search solver. This exhaustive integer verification
is a complete finite proof, not an extrapolation to larger N.

For the actual word x_(t+1)=Q_(q_t)x_t, invariance telescopes the fees to8.
Equivalently an explicit remaining-cost supersolution is

    Phi_0=8, Phi_1=7, Phi_2(x)=4+A_3(x),
    Phi_3(x)=2+B_2(x), Phi_4=0.

Every actual edge satisfies W_(q_t)(x)+Phi_(t+1)(Q_(q_t)x)<=Phi_t(x).
No term is defined as an unknown future optimum. The same summed dual
inequality applies to the order-two coherent-checkpoint law relaxation:
the listed residue indicators are conserved in expectation, so its cost
is <=8 despite the absence of full temporal-law closure. A genuine
trajectory attains8, hence this particular relaxation's optimum is exactly8.

This positive certificate and the parity counterexample coexist. An
observable family can prove a sharp cost upper bound while failing to
reconstruct the entire law. It motivates looking for selected conserved
chain indicators with an analytic multiscale budget; it does not yet
supply that budget for growing N, and does not settle the burst candidate.

The parity family has an analytic proof for every k. The standalone exact
audit additionally checks k=1,...,6, 8564 joint position marginals, 2660
ordered tails, and 260 full pair-position marginals. The six-key cost gap
and whole-input maximum are separately checked without SciPy or floats.
The sparse dual is checked on all1169 stage-state columns, and the readable
potential on all1168 possible actual nonterminal edges. The saved exact
certificate is `scratch-root-coherent-checkpoint-pair-dual-certificate.json`;
its discovery script remains an unregistered mutable experiment.
