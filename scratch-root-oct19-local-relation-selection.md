# Stronger local relation exclusion at no extra pass cost

2026-10-19 root constructive continuation. This improves a support-selection
parameter of the live DE construction, without adding passes. It is not a
new whole-word ordinary bound. The global DE8 guarantee is retained; the
stronger guarantee below has a LOCAL-stage scope.

## LR1. Count coefficient multisets, not ordered lists

Write u=1+log q and choose a fixed a=2^(-24). At dyadic q>=2^1024 put

    L_loc(q)=max(4,floor(a u)).

In addition to DE8's global exclusion, when selecting a mixer g in
(q,2q), forbid every nontrivial signed relation of total coefficient
length at most L_loc(q) involving g and using ONLY other mixers of this
same stage and arbitrary dyadic anchors. Identical opposite terms are
cancelled. A nonzero coefficient on the newest mixer is required.
Pure anchor relations remain allowed. Optional O(1) additional rough
anchors whose scale lies in this same window can be included in this
local list without changing the proof.

For any such relation, remove zero-sum anchor submultisets. DE8.1 shows
that all remaining anchors are at most 2^L L q, L=L_loc(q). There are at
most

    1+log_2 q+L+log_2 L <= 4u

such anchors, with harmless downward rounding in the count. The number
of earlier same-stage mixers is at most ceil(1024 log(8q))<=1028u.
Thus M<=2^12 u bounds all old entries involved in a local relation.

The number of signed coefficient vectors of length at most L on M
entries is at most

    binom(2M+L,L).

Indeed represent positive and negative multiplicities as 2M nonnegative
coordinates and add one slack coordinate to make their sum L. Allowing
both signs on one entry overcounts rather than undercounts. The new
coefficient has at most 2L nonzero choices. Each choice of old vector
and new coefficient determines at most ONE forbidden integer g. Hence

    F_loc <= 2L binom(2M+L,L)
           <= 2L [e(2M+L)/L]^L.                         (LR1)

No factor M^L for permutations of identical relation terms is needed.

## LR2. A uniform sublinear forbidden count

If a u<4 then L=4. Using M<=4096u gives

    log F_loc <= log8+4 log(e(8192u+4)/4) < u/8

at the initial u>=1+1024 log2. The difference is increasing throughout
this branch: its derivative is at least 1/8-4/u>0.

If a u>=4, then L<=a u and M<=4096u. The function
x log(e(2M+x)/x) is increasing in x>0, so

    log F_loc <= log(2a u)+a u log(e(8192+a)/a) < u/8.     (LR2)

For completeness a log(e(8192+a)/a)<2^(-18), while
log(2a u)/u<=a log8/4<2^(-24) throughout a u>=4 (the
function log(2a u)/u decreases there). This leaves ample room.
Thus F_loc<exp(u/8), in particular F_loc<q/64 at every active q.

DE8's original global forbidden set has size less than q^(1/4)<q/64
at this cutoff. Excluding BOTH sets therefore removes less than q/32
candidates. The same conditional-character mean and Azuma argument as
DE2 then selects d=ceil(1024 log(8q)) mixers with all nontrivial Fourier
biases below 1/2. Choose the lexicographically first certified tuple.

This is a computable new support choice with the original uniform
codegree, global growing-relation property, endpoint expansion, all
ordinary and binary cost lemmas, and DE10 priority tests unchanged.
It is not an assertion that the previously chosen lexicographic tuple
already had the additional property.

## LR3. Exact consequence and boundary

For this enhanced choice, EVERY signed relation involving at least one
mixer of a given stage q and ONLY mixers of that same stage plus dyadic
anchors has length greater than L_loc(q)=Theta(log q), for all sufficiently
large q. Take the latest selected mixer whose net coefficient is nonzero;
its local test would otherwise have forbidden that selection. Arbitrarily
large cancelling anchors do not defeat the finite test by DE8.1.

Consequently RC1 applies within ONE stage to physical pools of size

    K<=exp(L_loc(q)/128)=q^epsilon

for an absolute epsilon>0, once integer roundings are harmless. RC5's
complete bounded-rank-span history range likewise expands from
q^(c/loglog q) to a fixed small power of q, divided by its multiplicity
and logarithmic factors. These statements retain every actual outside
exchange when using RC's membership-edit accounting.

No relation across arbitrary distinct stages is excluded up to this
stronger length: there the original DE8 length remains the available
guarantee. In particular SCC's multi-stage group cannot simply replace
its ell_j by L_loc(q). The same distinction applies to odd-anchor helper
stages, whose additional support must be specified before invoking a
local relation property. This new selection enlarges an actual structural
range, but large-component mixed traffic and final moves/comparisons
still need a common payment. The research continues.

## LR4. A global weighted relation length of order log q

There is a further optional support test, distinct from LR1's local
unweighted statement. Let q=2^J and keep u=1+log q. At the selection
of a mixer of scale q, give every mixer of scale s=2^j<=q the cost

    omega_q(s)=1+J-j.

Give every dyadic anchor cost one. Define the weighted relation length
as the sum of absolute coefficients times these costs. Prohibit
nontrivial relations involving the new mixer with weighted length at
most

    T(q)=max(4,floor(2^(-32) u)).

The new coefficient has cost one. All entries in a weighted relation
also have unweighted length at most T. Removing zero-sum anchor
submultisets, all remaining anchors are <=2^T Tq as before, and their
number is at most4u. At any earlier stage s, the number of mixers is
at most1028u. These loose bounds are uniform in J.

Set z=2^(-24). The generating function for signed coefficient vectors
on OLD entries, allowing both signs to overcount, is

    Z(z)= product_oldentries (1-z^omega)^(-2).

The anchor contribution has logarithm at most8u z/(1-z). Mixer scales
have weights1,2,...,J+1, each with at most1028u entries. Therefore

    log Z(z) <=8u z/(1-z)+2056u sum_(w>=1) z^w/(1-z^w)
              <=2064u z/(1-z)^2 <u/4096.                (LR4)

The number of coefficient vectors with weighted length at most T is
at most z^(-T)Z(z). Multiplying by the at most2T choices of the new
nonzero coefficient gives

    F_weighted <=2T z^(-T) Z(z),
    log F_weighted <=log(2T)+T log(1/z)+u/4096 <u/8.     (LR5)

For T=4 the last inequality holds already at u>=1+1024log2 and its
right-minus-left derivative is positive. For T>4, insert T<=2^-32u;
both T log(1/z)/u and log(2T)/u are less than2^-24, leaving ample room
below1/8. Thus this optional test removes less than q/64 candidates.

The original global DE8, LR1 local test, and this weighted test together
remove less than3q/64 at every active scale. Their conditional mean
distortion is less than1/19, so DE2's same threshold1/2 and Azuma
exponent1/128 still apply: 1/(2sqrt2)-1/19>1/4. The lexicographically
first tuple satisfying ALL tests and the Fourier condition is therefore
computable, with the original d=ceil(1024log(8q)) pass count. No new
sorting request or input-dependent choice is introduced.

For the enhanced support, every nontrivial relation containing a mixer
of largest scale q has weighted length greater than T(q)=Theta(logq).
Choose its last selected largest-scale mixer with nonzero coefficient;
the remaining entries were all available in its test. Anchor-only
identities and balanced commutators with all mixer coefficients zero
are still allowed. The weighted length is NOT a graph girth.

This is a stronger cross-scale selection interface, but not an
unweighted Theta(logq) relation theorem. A step using scale q/2^r pays
weight1+r. To use it for actual repeat-pair traffic requires counting
these temporal weights in the same history. The root CP and joint DT
relation derivations supply candidate motion lists; simply replacing
their old unweighted threshold L by T would be false. No new final
ordinary bound is asserted from the weighted selection alone.

## LR6. The single-stage physical graph has a global logarithmic edge cap

There is a useful extension of LR3's apparent small-pool range. Let G_q
be the physical graph using ONLY the ACTUAL gaps requested by one
original DE stage: q and q+B_q. Its maximum degree is at most
2(1+d_q)<=C log q. It does not include anchors from other stages.

There is an absolute C_* such that EVERY finite site set A, of ANY size
m, satisfies

    e_(G_q)(A) <= C_* m log(2m).                       (LR6)

For all sufficiently large q, LR1 gives L_loc(q)>=a logq/2. Fix a small
absolute epsilon, for example a/1024. If m<=q^epsilon, then
64log(2m)<=L_loc(q), after increasing an absolute initial cutoff, and
RC1 proves LR6. If m>q^epsilon, use instead the degree bound:

    e_(G_q)(A)<=C m logq<=(C/epsilon)m logm.

Both constants are absolute. The finitely many remaining q also obey
LR6 by their bounded degree, with an enlarged absolute constant. Thus
the two ranges join without leaving a growing-q gap.

Consequently the physical-pool arguments RC2 and RC8 for ONE original
stage no longer need a K<=q^epsilon restriction: their required induced
edge cap is available globally. The constants are large but independent
of N,q,K and the input. In particular a complete actual stage whose
rank spans are all at most D has the RC5 absorption bound with arbitrary
D, provided its event-multiplicity or actual insertion-tail price is
included. For D comparable to q this is still the old logarithmic
stage order; LR6 does not improve the unrestricted asymptotic by itself.

This does NOT give a global logarithmic edge cap for the UNION of all
stages, whose degree is O(log^2N). Nor does it apply to the parent
compiler by pretending its whole support has O(logq) gaps. The precise
single-stage scope is essential when invoking the joined bound.

## LR7. Recent windows admit a stronger cross-stage relation length

This is a further finite support-selection test. It is not a property
of an old tuple unless the live construction explicitly adopts it.
Its purpose is to match the finite actual-history window in RC13,
rather than treat the entire previous support as equally relevant.

At a new mixer of stage q put

    u=1+log q,  b=1+log log(e u),  a=2^(-32),
    L_win(q)=max(4,floor(a u/b)).

Forbid nontrivial signed relations involving this newest mixer with
nonzero coefficient, total coefficient length at most L_win(q),
other mixers ONLY at stages s in [q/u^64,q], and arbitrary dyadic
anchors. Pure anchor relations and identically cancelled terms remain
allowed. As before, the old DE8, local, and weighted tests are retained.

There are at most 2+64log(u)/log2 <=100log(eu) such dyadic stages.
Each has at most1028u mixer entries. After removing zero-sum anchor
submultisets, the remaining anchors are <=2^L Lq and number at most4u.
Thus the entire list of old entries has size

    M <=2^18 u log(eu).

Exactly the signed coefficient-multiset argument of LR1 now gives

    F_win <=2L binom(2M+L,L)
          <=2L [e(2M+L)/L]^L <exp(u/8).                (LR7)

Here is a uniform quantitative check of the strict last inequality.
If a u/b<4, use L=4. At the initial u>=1+1024log2>710, bound its
left logarithm using u=712 in the increasing numerator and 710/8
on the right: the resulting logarithmic upper is <88 while 710/8
is88.75. The right-minus-left derivative for all u>=710 is at least
1/8-8/u>0. This covers the entire constant-L branch.
If a u/b>=4, monotonicity in L gives the upper with L=a u/b.
Since b>=1, log b<=b, and log log(eu)=b-1,

    log(e(2M+L)/L) <=37+log b+log log(eu) <=39b.

Also log(2a u/b)/u<=a: writing x=a u/b>=4, use
log(2x)/x<=log8/4<1 and b>=1. Hence log F_win<=40a u<u/8.
The rounding where L remains4 belongs to one of these two bounds.
For every active q, exp(u/8)<q/64.

With this additional test, the previous three relation exclusions plus
this one and current spacing cost fewer than

    (4/64+2^(-18))q <q/15

candidate integers at each sequential draw. The conditional Fourier
mean distortion is therefore <1/14, and

    1/(2sqrt2)-1/14 >1/4.

The SAME d(q), Fourier threshold, and Azuma exponent used by DE2 still
apply. No actual pass or scan is added. The lexfirst tuple must be
defined with this added test; old lexfirst tuples are not relabeled.

## LR8. Exact scope of the recent-window gain

Every relation whose largest mixer scale is Q, whose other mixer scales
are at least Q/(1+log Q)^64, and whose length is <=L_win(Q), is excluded.
Take the last selected mixer of largest nonzero scale in that relation;
its LR7 test would have forbidden the selection. All anchors are included
in the test by the same finite cancellation reduction as LR1.

In particular fix a top stage q and an ACTUAL recent-scale window
[s,q] with s>=q/(1+log q)^64. The function Q/(1+log Q)^64 is increasing
at the active cutoff, so every relation within this window falls within
its own largest-scale test. The union of all these stages, with dyadic
anchors, therefore has common relation length at least L_win(s).
If s=q/polylog(q) with a fixed power, this length is

    Theta(log q/logloglog q),

once q is large enough. RC1 then controls pools up to
exp(c logq/logloglogq) in this ONE window. RC13's actual stage-to-future
window q down to about q/log^2q lies inside this range after enlarging
the fixed initial cutoff; finite exceptions cost absolute constants.
The statement is about the real union of nearby support stages, not
an independent image or a freely reset entry.

Across arbitrary old stages the original DE8 length is still the
unweighted guarantee. Neither SCC's much wider scale groups nor a
parent compiler may silently substitute L_win. This improves the
structural range available for a bounded-time shared-hook argument;
it does not pay the large cyclic interaction core, ordinary log-span
bill, comparisons, or final matching asymptotic order. Continue the
constructive research beyond this support enhancement.
