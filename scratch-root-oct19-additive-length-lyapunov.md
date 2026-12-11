# An actual whole-word Lyapunov price for all bounded numeric rank spans

2026-10-19, root continuation of the sparse-support budget. This is a new
all-size common-history inequality, not a final Shellsort asymptotic
improvement. In particular its large-span tail is still unpaid. It is not
Lean-verified or externally reviewed. No frozen registration is modified.

## The gap support enters through its additive word length

Let a legal fixed sorting word have support S, including 1. Repetitions,
arbitrary ordering and arbitrary pass counts are permitted. For h>=1 put

    l(h)=min{number of summands from S whose sum is h},  l(0)=0.

All h<N have finite length. Define beta=1-epsilon, with 0<epsilon<1,
and choose 0<eta<beta. The signed physical-distance kernel and potential
on ONE ordinary rank permutation x are

    w(h)=beta**l(h)-eta,
    V(x)=sum_{i<j, x_i>x_j} w(j-i).                       (AL1)

This is neither the global quadratic displacement nor a sum of independently
maximized rank envelopes. Its main structural inequality is

    l(t+g)<=l(t)+1  for EVERY actually used gap g in S,
    w(t+g)-w(t)>=-epsilon,   w(h)>=-eta,
    w(g)=beta-eta.                                        (AL2)

The potential can be negative. We use a uniform UPPER bound on its initial
value and its exact zero at the sorted final array. No lower bound, fresh
initialization, or checkpoint reset is assumed.

## Exact local physical/numeric accounting

Consider one literal inverted insertion exchange at physical i<j, gap
g=j-i in S, with values a>b. Values here are distinct ORIGINAL GLOBAL
NUMERIC RANKS. Write delta=a-b, k=# {i<z<j: b<x_z<a}, and
o=delta-1-k. Thus o counts the other intervening numeric ranks, physically
outside the exchanged interval.

The exchanged pair itself drops V by beta-eta. Each of the k internal
numeric ranks deletes two inversions, of lags u,g-u, whose total weight
is at least -2eta. Each of the o external numeric ranks transfers one
inversion from lag t+g to lag t, whose drop is at least -epsilon by AL2.
Ranks outside [b,a] change no inversion orientation at all. Therefore

    V(before)-V(after)
       >= beta-eta-epsilon*o-2eta*k.                     (AL3)

This statement holds for each actual microexchange, without requiring
earlier held orders to survive at intermediate microstates. Summing the
same V along a complete sorting history gives

    (beta-eta) W <= V(entry)+epsilon*O+2eta*K_inside,
    O=sum_actual o,    K_inside=sum_actual k.             (AL4)

The ordinary inversion identity is Inv(entry)=W+2K_inside. If eta is
very small, AL4 retains a small coefficient on this inside-rank bill;
it is not legitimate to discard V(entry) or replace O by an unproved
linear occupation bound.

## Uniform linear initial capacity for polylogarithmic support growth

Assume the word family has a UNIFORM counting bound

    #(S intersect[1,t]) <= C (1+log(t+1))**d,              (AL5)

with constants C,d independent of N and the chosen word. All subsets of
the 2,3-smooth support satisfy this with fixed constants. The following
argument also applies to other supports whose fixed finite sumsets are
uniformly zero-density. It does not apply freely to a dense full band.

Choose a finite integer L with beta**(L+1)<=eta/2. Let F be the set of
positive integers of additive length at most L, and put r=ceil(2/eta).
All positive-weight lags belong to F, and outside F the weight is at
most -eta/2. The counting bound gives

    #(F intersect[1,t]) <= [1+#(S intersect[1,t])]**L.

Consequently there is a constant M=M(C,d,epsilon,eta)>=16 such that,
for every t>=M, this count is at most t/(8r+8).

Process the positive-weight lags h>=M in increasing order. Give each h
r pairs of globally fresh summands u,v with u+v=h and u,v outside F.
If s=#(F intersect[1,h]), the forbidden set of F and earlier summands has
size at most (2r+1)s. At most (4r+2)s+1 choices of u fail because u or
h-u is forbidden or u=h-u. This is smaller than h-1, so the greedy
selection succeeds. No negative lag is used in two different pairs.

Ordinary transitivity along i,i+u,i+h gives D_h<=D_u+D_v. Summing ALL
r pairs for ALL positive h>=M gives

    sum_large_positive D_h <= (1/r) sum_selected_negative D_h.

Since positive weights are at most 1, negative selected weights are at
most -eta/2, and 1/r<=eta/2, these terms cancel in V. Small positive
lags contribute at most (M-1)N. Hence, for EVERY input, not just those
realizable by a favorable history,

    V(x) <= (M-1)N.                                     (AL6)

This is a signed-inversion bound. It is not an assertion that ordinary
Inv(x) or the number of missing-gap violations is linear.

## A whole-word bounded-span theorem and quantitative actual tail

Fix an integer q>=1 and take epsilon=eta=1/(4q). AL3 implies

    V(before)-V(after) >= 1-delta/(2q).

For delta<=q this is at least 1/2. More generally it is at least
1/2-(delta-q)_+/(2q). Thus every actual full sorting word satisfying
AL5 has the SAME-HISTORY estimate

    W <= 2(M_q-1)N + (1/q) sum_actual (delta-q)_+.        (AL7)

In particular, if every actual exchange has delta<=q, then

    W <= 2(M_q-1)N = O_q(N).                             (AL8)

This includes all arbitrary gap orders and repetitions on the support.
It is a global theorem, not a bound on a projected selected subcomponent.
It also requires the word's sorted endpoint. A prefix must retain the
signed -V(exit) in AL4; restarting AL8 separately at every node is false.
All deltas are full-input numeric rank spans. Local-chain ranks are not
silently substituted.

For Pratt support one can choose M_q=exp(O(q log^2(q+1))). An exact
conservative computable choice is implemented in the companion module:
take L as above, r=ceil(2/eta), and an integer B>=4L+4 such that

    (8r+8) [ (B+1)^2+1 ]^L <= 2^B;  set M_q=2^B.

For t in [2^b,2^(b+1)), smooth-support count is <=(b+1)^2. For b>=B,
2^b/[(b+1)^2+1]^L is increasing: its logarithmic derivative is at least
log 2-2L/(b+1)>0. This verifies the density condition for EVERY t>=M,
not merely at the tested endpoint. Taking B by successive doubling is
finite and has B=O(q log^2(q+1)).

One may therefore select a slowly growing q(N) with M_q(N)<=log(N+2),
obtaining a uniform O(N log N) initial term in AL7 and a tail coefficient
1/q(N) tending to zero. This is NOT an o(N log^2 N) move upper: no bound
on the actual unweighted sum of large GLOBAL numeric rank spans has
been established, and that sum can already be quadratic in elementary
large-gap passes. A useful continuation must handle that tail with real
local frames, inside refunds, acquisition or another proved mechanism.
It cannot treat the tail as O(N log^2 N) by analogy with moves.

## The future-support kernel can change for free in the proved direction

There is one exact dynamic refinement useful for continuing the unpaid
occupation problem. At each checkpoint let S_t be the support of the
remaining suffix, including its final gap1. Use the same epsilon,eta
and the additive length of S_t. After executing a gap, delete it from
S_t only if no later copy occurs. The length of every lag can only
increase, and its weight can only decrease. Since each D_h>=0,

    V_(new support)(x_after)<=V_(old support)(x_after).

Thus all these exact post-pass changes are nonpositive and can be
retained as extra refunds in the SAME whole-word AL4/AL7 inequality.
The uniform initial capacity still follows from the original support.
One must not assume that a newly DECREASED weight stays positive or
that the refund equals the current pass fee. A real external intermediate
rank can contribute to the outside loss only at a physical lag whose
inversion is not excluded by already retained orders; these true old
holes and the remaining additive representations are two simultaneous
constraints, not separately optimized masks. No bound on their accumulated
occupation is proved here. This observation licenses a dynamic coefficient
choice; it does not remove the large-span tail in AL7.

## Fresh calibration and current boundary

The pure companion scratch_root_oct19_additive_length_potential.py uses
exact Fraction arithmetic and independently recomputes the whole signed
inversion potential before and after every actual insertion exchange.
Fresh terminal exit0: 640 full ordinary histories, N=2,...,17, arbitrary
shuffled Pratt-subset words with repeats and terminal1; 10,007 actual
exchanges; both eta=epsilon and eta=epsilon^2. All local lower bounds,
whole telescoping identities and signed whole-history inequalities pass.
The cap exponent is computed symbolically from the integer bound, not by
enumerating to its enormous M. No old verifier or registered audit ran.

AL3 and the fresh-summand argument are the all-size proof. The current
new positive result pays every bounded-span whole history from one
linear initial bank; it does not settle mixed all-span traffic, generic
band cost, comparisons/scans, or the original matching objective. Research
continues and the long-term goal remains ACTIVE.
