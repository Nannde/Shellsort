# First-violation union is exactly Green on canonical birth inputs

2026-10-10. Independent research note; the main manuscript is unchanged.
This closes the proposed numerical-cut extension of shared Green packing
for its canonical input. It does not rule out other inputs, more general
protected laminar channels, or a justified temporal rebirth mechanism.

## Statement and notation

Fix a block length B>=1 and any finite word of positive integer gaps
q_1,...,q_k. Repetition, non-descending order, and gaps >=B are allowed.
Set S_0={0}, S_j=<q_1,...,q_j>, and let

    beta(u)=min{j:u in S_j},  0<=u<B,

with beta(u)=infinity for endpoints never born. At physical position i,
its reflected endpoint is u=B-1-i. Assign the distinct ranks 0,...,B-1
by sorting positions on (beta(B-1-i),i). Write x_i for this initial rank.
This is the canonical birth input used by shared Green packing.

For each numerical rank cut 1<=t<B, let A_t be its reflected initial low
set:

    A_t={B-1-i:x_i<t}.

Let theta(t) be the first stage j at which its **initial** binary mask is
not q_j-sorted, with infinity if no such stage exists. The first-violation
multi-cut union score is

\[
C_j=\#\{i<l:q_j\mid(l-i),\ x_i>x_l,
       \exists t\in(x_l,x_i]\text{ with }\theta(t)=j\}.
\tag{F1}
\]

Use all numerical cuts, so this includes all global numerical-cut
refinements of the birth bands. The Green score is

\[
\Gamma_j=\#\{(u,v):0\le v<u<B,\ v\in S_{j-1},\ u\notin S_{j-1},
                                      \ q_j\mid(u-v)\}.
\tag{F2}
\]

**Theorem.** For this one canonical input and every stage,

\[
\boxed{C_j=\Gamma_j.}
\tag{F3}
\]

Thus activating every global numerical cut at its first initial violation
does not strengthen the original one-birth-cut-per-stage Green score.
The theorem holds for arbitrary positive gap words, not just the measured
families.

## Cut-time lemma

Write n_T=|S_T intersect [0,B)|. For any 1<=t<n_T,

\[
\theta(t)\le T.
\tag{F4}
\]

Indeed A_t is a proper subset of S_T intersect [0,B). It contains 0:
S_0={0}, so the unique rank zero sits at endpoint zero. If its initial
mask were sorted for every q_s with s<=T, then A_t would be upward closed
under each such generator inside the cutoff: v in A_t and v+q_s<B imply
v+q_s in A_t. Starting at zero and successively adding the generators in
a representation of any u in S_T below B would force u into A_t.
All intermediate sums stay below B because the generators are positive.
This contradicts A_t being a proper subset. This proves (F4).

If stage T has a nonempty new band below B, the old-band boundary obeys

\[
\theta(n_{T-1})=T.
\tag{F5}
\]

Its reflected low set is exactly S_{T-1} intersect [0,B), which is closed
under all earlier generators, so theta>=T. A newly born u has a
representation u=v+a q_T, where v is old and a>=1. The reflected binary
word therefore contains a q_T-chain inversion. Equivalently, along that
chain an adjacent old-to-new endpoint transition must occur. Thus the
initial mask violates q_T-sortedness and theta=T. The old boundary is a
legal numerical cut because 1<=n_{T-1}<n_T<=B.

## Pair-time identity and proof of the theorem

Take an initially inverted physical pair i<l. Put u=B-1-i and v=B-1-l,
so u>v. Equal-birth ranks increase with physical index, and hence cannot
give an initial inversion. Consequently beta(u)>beta(v).

First suppose beta(u)=T<infinity. Put a=x_i and b=x_l. Since v is old
and u belongs to the new birth band,

    b<n_{T-1}<=a<n_T.

Thus the numerical cuts b<t<=a include the old-band boundary n_{T-1}.
Every one of these cuts has theta(t)<=T by (F4), and the old boundary
has theta=T by (F5). Therefore

\[
\boxed{\max_{b<t\le a}\theta(t)=T=\beta(u).}
\tag{F6}
\]

Now suppose beta(u)=infinity. Its lower-rank counterpart v must be born:
two never-born endpoints have increasing physical tie order. The cut
n_k lies between their ranks, and its low set is reflected S_k. This
mask is sorted for every gap in the whole word, so theta(n_k)=infinity.
The range maximum in (F6) is therefore infinity in this case as well.

For a target-chain initial inversion at stage j, every numerical cut
between its ranks has theta<=j: this pair itself witnesses an initial
binary inversion at stage j. Hence such a pair is counted by (F1) exactly
when the maximum cut time between its ranks is j. By (F6), this means
beta(u)=j, beta(v)<j, and u-v is a positive multiple of q_j.
These are exactly the Green pairs (F2): if v is old and u-v=a q_j, then
u belongs to S_j, and u not old means it is born at j. Reflection is a
bijection, giving (F3).

The empty word has no charges. A repeated or no-op stage has no new
endpoints and both scores are zero. No monotone-gap assumption was used.
The explicit S_0={0} hypothesis is used to put endpoint zero into every
nonempty numerical low set; this note does not claim the theorem for an
arbitrary nontrivial initial semigroup.

## Implication for the old-queue gap

For the canonical birth orbit, the actual complete insertion cost has
the decomposition from §139,

    kappa_j=Gamma_j+L_j,

where L_j counts the old-queue inversions left outside the Green binary
cut. The first-violation union score pays exactly Gamma_j and none of
the additional L_j. In particular, adding all within-birth-band numerical
cuts cannot bridge that missing term on this input. Any subset of those
cuts has a union score at most C_j=Gamma_j stagewise.

This is a limitation of this specific fixed-input, global numerical-cut,
first-violation certificate. It is not an upper bound on actual birth-orbit
cost, and it does not rule out a different rank arrangement, restricted
subband cuts protected by a different argument, or temporal rebirth.

For full descending Pratt gaps, the established Green identity gives

\[
\sum_j C_j=\sum_j\Gamma_j=B-1 \qquad(B\le D).
\tag{F7}
\]

The actual Pratt birth orbit can be much more expensive. Therefore this
multi-cut specialization cannot produce a larger Pratt lower from that
same canonical input; it leaves the old-queue research gate intact.

## Exact diagnostics and reproducibility

The diagnostic script is `diagnose_agent_firstviolation_birth_61.py`,
and its saved data is
`scratch-agent-firstviolation-birth-diagnostics-61.json`. All 30 cases
at D=2^k, k=2,...,11, were checked, across full descending Pratt,
pure descending Hibbard, and the descending deduplicated four-family
union (2^j-1,3*2^j-1,2^j+1,2^j). All 478 stages satisfy (F3).

| D | family | sum Green | sum union | actual birth moves | sum old queue |
|---:|---|---:|---:|---:|---:|
| 1,024 | Pratt | 1,023 | 1,023 | 5,141 | 4,118 |
| 1,024 | Hibbard | 4,827 | 4,827 | 8,999 | 4,172 |
| 1,024 | four-family union | 2,617 | 2,617 | 8,245 | 5,628 |
| 2,048 | Pratt | 2,047 | 2,047 | 12,123 | 10,076 |
| 2,048 | Hibbard | 11,412 | 11,412 | 22,491 | 11,079 |
| 2,048 | four-family union | 6,928 | 6,928 | 23,885 | 16,957 |

`verify_agent_firstviolation_birth_identity_61.py` additionally enumerates
every word of length 0,...,4 on gaps {1,...,B+1}, for B=1,...,8. All
17,692 words and 68,012 stages satisfy the stagewise identity, including
repetitions, non-descending orders, gaps >=B, and never-born endpoints.
Its imported routine also verifies actual insertion moves >= both scores
at every stage. These checks use exact integer combinatorics and actual
insertion, without an optimizer or floating point.

The family data are finite diagnostics; no asymptotic birth-orbit rate
is inferred from the displayed numbers. Equations (F3) and (F7) are
analytic identities. No optimal asymptotic Shellsort conclusion follows.
