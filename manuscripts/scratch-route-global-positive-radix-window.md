# Genuine growing-radix windows and the additive arity fee target

2026-10-18. A broader actual prefix family and a precise positive price
obligation. Neither the additive fee target nor a global order gain is
proved here. All ordinary pass work remains part of the same word.

Let radix B>=2 be a power of two, q=B^J, and R=q+1. At any local node
d=B e, first execute B times the already constructed child word on its
actual residue chains (the same original R survives). Then execute
every gap g in [R,R+d) whose residue modulo B is nonzero, in the
restriction of reflected binary residue Gray order. The complete
ordinary insertion pass is used; no matching parents are assumed.

The child output has conductor <=2R. Parent entry is exactly <B T,R>,
with its B rays kR+B T, k=0,...,B-1. Thus every integer >=(3B-1)R
is entry-held. Every chosen g>=R has at most 3B-2 earlier larger keys
along its insertion chain. The naive paid bound is consequently
O(BN) per pass; it is not the desired joint phase price.

After the phase, every nonzero-mod-B integer >=R is held, by the
representative window and the retained modulus d. Every zero-mod-B
integer >=2R is R plus a held nonzero-mod-B integer >=R. Hence the
whole true output conductor is <=2R, independently of B.

In fact its exact numerical semigroup is

    d N_0
      union {n>=R : n not congruent0 modB}
      union {n>=2R : n congruent0 modB}.

All generators lie in this set and it is closed under addition; the
phase acquires its listed tail. No numerical image class is replaced
by all inputs satisfying just this semigroup. The formal pass count
is q-1 over the whole hierarchy, including harmless inert gaps R.

The new pure builder is `scratch-route-global-positive-radix-window.py`:
`build(d,R,radix)` returns the actual fixed word and physical phases.
Its complete periodic g-pass implementation independently counts ALL
initial g-chain inversions, routes every actual key to its true sorted
chain rank, and cross-checks against literal matching wherever parents
really hold. This is complete insertion, including chains of arity B.

## Why additive, rather than multiplicative, arity matters

A potentially useful all-input phase theorem would be

    W_phase(x)<=C N [B+log(d+2)]                       (RW1)

on the actual parent entry, uniformly in B and R. This is not proved.
The naive bound, and a B times independent matching budget, do not
give RW1. An admissible computable subsequence is
q_j=2^(j floor(log_2(j+2))), with B_j=2^floor(log_2(j+2)). Then
q_j=B_j^j, B_j=Theta(log q_j/loglog q_j), and the ratios of consecutive
logarithms log(q_(j+1))/log(q_j) tend to1, including at the radix jumps.
There are log_B q=Theta(log q/loglog q) genuine physical levels.
Summing the still-conditional RW1 gives a paid prefix move price

    O(log^2 q/loglog q),

while preserving conductor O(q). The existing slowly varying moves
bootstrap would then give an actual all-N moves improvement. Formal
pass count is still Theta(q); comparisons and scans are not improved.

The arity term in RW1 may be weakened to B log(B+2) without losing
this consequence: on the displayed subsequence B=Theta(j) and
log q=Theta(j log j), so B log B=O(log q). More generally any fixed
power B(log B)^c can be accommodated by a computable radix choice
B=Theta(log q/(loglog q)^c), with the same order of hierarchy count.
The required distinction is additive arity/recording cost, rather
than a factor B multiplying log d. A genuine B log B merger bill
would still be productive progress toward the same full-N target.

There is a still wider sufficient target. For ANY fixed kappa>0,

    W_phase<=C N [B^kappa+log(d+2)]                    (RW1')

also gives the same loglog gain. To avoid an implicit divisibility
choice, put B_j=2^floor(log_2(j+2)) and q_j=B_j^ceil(j^kappa).
Then B_j^kappa=O(log q_j), while the hierarchy has
ceil(j^kappa)=Theta(log q_j/loglog q_j) levels. Consecutive target
logarithms have ratio tending to1, including at the radix jumps.
This is precisely an admissible sequence for the paid bootstrap.
Thus a quadratic or any fixed polynomial arity bill is sufficient
if it is added to one log d recording bill. The requirement is not
linear arity; it is avoiding a B-dependent coefficient on log d.

This route uses nonmatching long chains to reduce the number of
hierarchy levels. It needs a genuinely shared phase estimate that
adds B to the Gray recording bill instead of multiplying by B.

## A genuinely paid part of RW1

For an ordinary permutation let F=sum_i|x_i-i|. An actual inversion
exchange of ranks A>B at positions i<j has exact nonnegative drop

    Delta F=2 length([i,j] intersect [B,A]).

The parent's real cofinite barrier gives displacement and F capacity
O(BR) per key. Therefore all successful shifts whose physical/rank
interval overlap has length at least epsilon R have TOTAL count
O(NB/epsilon) over that one actual phase. Complete insertion is a
sequence of those same inversion exchanges, so no shift is omitted.

What remains is the small-overlap fee: keys can rearrange while both
lie on the same side of their numerical target positions. A general
word can have many such zero-footrule swaps. A proof must use the
specific Gray order and the retained child/ray constraints to give
their common O(Nlog d) recording bill. Independent B rank layers or
new worst inputs at each cut would lose the desired additive form.

## Calibration only

The whole real q-periodic source is kept throughout all child and
parent passes. Nine affine/sparse/fractal sources per parameter gave:

    q    B    affine whole fee/q     largest sampled fee/q
    64   2           1.25                  1.984375
    64   4           3.515625              3.515625
    64   8           4.578125              4.578125
    256  2           1.75                  3.45703125
    256  4           5.4921875             5.4921875
    256 16           9.90234375            9.90234375

The B16,q256 hardest sampled phase fees were3.875 and6.02734375
per key, including every long-chain shift. These are not an all-size
bound or a lower obstruction. The next positive work is the actual
small-overlap Gray recording estimate in RW1, with one common history.

## The actual Gray valuation stages become two-sorted mergers

Write B=2^b. The restricted reflected order first executes the gaps
of valuation b-1, then b-2, ...,0. Before a stage v<=b-2, all higher
valuation gaps from the R-window have already been genuinely executed.
They have established every nonzero-mod-B multiple of 2^(v+1) >=R.
They also establish every zero-mod-B integer >=2R: use the fixed
window member R+2^(v+1)-1 and a complementary nonzero-mod-B member.
The smallest multiple of B >=2R is 2R+B-2 because R=1 modB, so the
complement is indeed >=R. Thus

    every multiple of 2^(v+1) >=2R is held.            (RW2)

Every current g of valuation v consequently has its TRUE 2g order.
The original multiple 2^v R is also retained. For odd k>=2^v+3,
kg-2^v R is a multiple of 2^(v+1) and at least3R, so RW2 gives kg held.
Hence for v>=1 a g-chain's only possible initial inversion lags are

    1,3,...,2^v+1,

and each key has at most 2^(v-1)+1 earlier larger keys on that chain.
These are true complete two-sorted mergers with a bounded growing
height, not independently reset checkpoint inputs.

At v=0 the stronger threshold k=3 works: 3g-R is even and >=2R.
The entire last odd bank therefore really has 2g,3g parents, with all
pair sums even>=2R and triple sums odd>=3R held. It has fixed roles.
Only the initial top-valuation block needs the unrestricted O(B)
arity bound. This structure may help pay the common small-overlap
recording fee, but summing an independent log(d) budget for every
valuation stage would erase the desired growing-radix gain.

The new independent ordinary checker
`scratch-route-global-positive-radix-paid-check.py` used literal
g-adjacent inversion exchanges, including all long chains. Five exact
semigroups,15 whole ordinary histories,51 actual phases and657 passes
had310844 successful shifts. It checked every individual exact
footrule drop and each true phase displacement capacity. Of these
actual shifts162773 had overlap >=g/4 and31736 had zero footrule
drop. The rest had intermediate positive overlap. This is concrete
validation of the paid split, not a uniform fee estimate.
