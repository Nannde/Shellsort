# Closed atom fragmentation under arbitrary complete gap words

2026-10-11. Independent note; registered files and shared manuscript
unchanged. All costs are actual successful insertion exchanges. This
proves an exact arbitrary-word orbit for one source family, a bounded
record-decrease lower, and a uniform N-log-N lower on that source.
A matching source-specific upper explains its limit; no universal
super-N-log-N assertion is made.

## 1. Two atoms and the exact one-pass fragmentation

Let

    A_h=(1,3,...,2h-1,0,2,...,2h-2), h>=1;
    A_0=empty;
    B_s=(0,2,...,2s-2,1,3,...,2s-1), s>=1.

Use direct sum: consecutive physical blocks receive consecutive rank
intervals in increasing order, with each atom's ranks translated into
its own interval. A singleton is identity. Observe

    B_s=singleton directsum (A_(s-1)+1) directsum singleton.

Consequently B_s also consists of one A-atom and two identity positions.

**Fragmentation lemma.** Execute one actual complete gap-q pass on A_h.
If q>h, it is inert. If 1<=q<=h, write h=a*q+eta, 0<=eta<q. Its exact
output, in increasing rank intervals, is

    [A_eta directsum B_(q-eta)] repeated a times,
      followed by A_eta.                         (AT1)

Its actual cost and maximum input inverted rank-pair span are

    W_q(A_h)=q*a*(a+1)/2,
    rho_q(A_h)=2*(h-q)+1.                        (AT2)

Thus all nonempty descendant A-atoms have half-size at most q-1.

Proof of the output. Initially odd rank 2s+1 is at position s, and
even rank 2s is at position h+s, 0<=s<h. Write s=k*q+r, 0<=r<q.
A completed q-sort places each token at its residue-chain start plus
q times the count of smaller input tokens in that chain. For odd rank,
there are k smaller odd tokens and k+1_(r>=eta) smaller even tokens.
For even rank there are k smaller even tokens; the smaller odd count
is k+1_((r+eta)>=q), which cancels the residue wrap. Hence

    p_out(2s+1)=2kq+r+q*1_(r>=eta),
    p_out(2s)  =2kq+r+eta.                       (AT3)

For each full group k=0,...,a-1, reading positions 2kq,...,2(k+1)q-1
from these formulas gives A_eta followed by B_(q-eta). The final 2eta
positions give A_eta. Every group's ranks are exactly its corresponding
consecutive physical interval, proving the direct-sum claim.

Proof of the actual cost and cap. An input inversion must have left
odd rank 2u+1, right even rank 2v, with u>=v. Their physical separation
is h+v-u. If they occupy one q-chain, h+v-u=kq for some k=1,...,a.
Then u-v=h-kq, giving exactly kq such input pairs and rank span
2(h-kq)+1. Complete insertion exchanges each input chain inverted pair
once and no other rank pair. Summation proves AT2. The largest span
is attained at k=1. This is an entry-inversion argument and makes no
claim that the two color streams remain sorted after each individual
swap; only the completed output AT3 has that property.

## 2. Autonomy of all atoms in the same actual input

Start with A_H on the first 2H positions and identity padding, 2H<=N.
More generally allow any direct sum of A-atoms and singletons.
Every inverted pair belongs to one atom: the rank intervals of different
blocks have the same increasing order as their physical intervals.
Complete chain insertion therefore never exchanges tokens across block
boundaries. Sorting a global q-chain just sorts its within-atom
subsequences; all intervening/cross-block tokens are already ordered.
Applying AT1 independently to each ACTUAL atom gives the global output.
This is not a choice of separate maximizing inputs: one fixed rank
assignment and one actual global execution produce the descendants.

Every A_h has maximum ordinary inversion span exactly h. After any
complete gap-q pass all remaining atoms have half-size<q (unchanged
inactive atoms also satisfy h<q). The global maximum inversion span
is therefore<q. It follows that EVERY later gap g>=q is inert, until
a smaller gap occurs. Induction proves:

    On this source, arbitrary gap words reduce exactly to their strict
    running-minimum records below initial barrier H+1.              (AT4)

All earlier gaps>H, and all nonrecord gaps, are actual no-ops. Missing,
repeated, and reordered gaps are handled by the same closed atom
execution. If the word contains gap 1, AT1 at q=1 leaves only singletons,
so the final state is identity.

For exact cost calculation, maintain the multiset of actual atom
half-sizes. At record q, replace each active h>=q, h=a*q+eta, by
(a+1) copies of eta and a copies of q-eta-1, dropping zero sizes;
leave inactive h<q unchanged. Add q*a*(a+1)/2 for each active atom.
Block offsets and singleton positions determine the full permutation,
while this multiset suffices for its exact successful-move cost.

## 3. Bounded record decreases force a quantitative lower

Let q_0=H+1, and let q_1>...>q_R=1 be the strict records of Q below
H+1. Define

    b=max_(1<=j<=R)(q_(j-1)-q_j).                (AT5)

The record list may include inert decreases. Before record q_j every
atom has h<=q_(j-1)-1, so every active atom has

    rho_q=2(h-q_j)+1<=2b-1.

This cap controls actual individual exchanges. A sharper average
inversion payment follows from the exact fragmentation, rather than
using the generic per-swap 2*rho-1 ceiling.

For one active atom write h=a*q+eta. Since Inv(A_h)=h(h+1)/2 and
Inv(B_s)=(s-1)s/2, AT1 gives

    Inv_out=(a+1)*eta*(eta+1)/2
             +a*(q-eta-1)*(q-eta)/2.

Let Delta=Inv(A_h)-Inv_out and W=q*a*(a+1)/2. Direct subtraction yields

    Delta/W=[(a-1)q^2+4q*eta+2q-2eta(eta+1)]/[(a+1)q]
             <=2(h-q)+1.                       (AT6)

After clearing denominators, the difference between the right numerator
and the left numerator is exactly

    (a-1)[(2a+1)q^2+2q*eta+q]+2eta(eta+1)>=0.

Apply this to every actual component of each pass. Ordinary inversions
have no cross-component contribution, so the whole pass drop is at
most (2b-1) times its actual successful moves. Telescoping from A_H to
identity proves

    W_Q(A_H)>=H(H+1)/[2(2b-1)].                 (AT7)

For H=floor(N/2), b=o(N/log N) implies omega(N log N) worst successful
moves for that ordering family; bounded b gives Omega(N^2). Gaps above
H may form any dense/reordered prefix and every nonrecord may occur
anywhere without changing this trajectory. Words with a large record
decrease are not covered by this super-N-log-N conclusion.

The b=1 case agrees with the consecutive-record router: W=H(H+1)/2.
A drop can quickly fragment a large atom, so it cannot be treated as
an inert missing unit step. AT1 quantifies the resulting compression.

## 4. A uniform N-log-N source lower by entropy

Give an A_h atom of physical size m=2h potential m*ln(m), and a
singleton potential zero; add potentials over the ACTUAL direct sum.
An active q-pass replaces one atom by at most 4a+1 nonempty pieces:
(a+1) A_eta pieces, a A_(q-eta-1) pieces, and 2a singletons. Their
physical sizes sum exactly 2h. If their normalized sizes are p_i,

    DeltaPhi=2h*(-sum_i p_i ln p_i)
             <=2h ln(4a+1)
             <=2(a+1)q ln(4a+1).

The same actual pass costs W=q*a*(a+1)/2, hence

    DeltaPhi/W<=4 ln(4a+1)/a<=4 ln 5.            (AT8)

For a>=1 the function ln(4a+1)/a is decreasing: its derivative has
numerator 4a/(4a+1)-ln(4a+1)<0. Inactive pieces contribute zero drop.
The padded initial potential is 2H ln(2H); after gap 1 it is zero.
Therefore EVERY complete gap word containing 1 satisfies on this SAME
source

    W_Q(A_H)>=H ln(2H)/(2 ln 5).                (AT9)

Taking H=floor(N/2) gives an independent actual-move Omega(N log N)
lower, without failed comparisons, random input distributions, or
separately optimized per-stage witnesses.

## 5. The fixed source has a matching order of growth

The atom source does not itself force a universal super-N-log-N bound.
At every round let M be the largest current atom half-size and choose
q=ceil(M/2). For each active atom q<=h<=M<=2q, its cost is at most
1.5h (a=1 costs q<=h; a=2 only occurs at h=2q and costs 3q=1.5h).
The total atom half-mass never exceeds the initial H. Thus each round
costs at most 1.5H, while the new maximum is at most q-1 and its
successor M_new+1 is at most (M+1)/2. At most ceil(log_2(H+1)) rounds
leave only singletons, giving

    W<=1.5H*ceil(log_2(H+1)).                   (AT10)

For H=2^k-1 the exact dyadic word q=2^(k-1),...,2,1 splits each
A_(2^r-1) into two A_(2^(r-1)-1) atoms and two singletons. Every level
costs 2^(k-1), so its exact total is k*2^(k-1).

The upper applies only to this fixed source. It does not upper-bound
the schedule's worst input or disprove a larger universal worst-case
lower obtained from other source families. It does show AT9's source
scope is Theta(H log H), while AT7 detects costly ordering families.

## 6. Audit

Run python verify_agent_atom_record_fragmentation_61.py. It checks
AT1/AT3 with actual complete insertion, costs and caps, the exact
pass-average inversion inequality, actual global direct-sum autonomy,
record/nonrecord behavior, bounded-step lower, entropy payment, and
the dyadic/general halving upper. Finite checks support the formulas;
all asymptotic claims follow from the displayed proofs.
