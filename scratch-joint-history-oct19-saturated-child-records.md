# A saturated real child needs its own matching credit

2026-10-19, unregistered live continuation. This gives an exact all-size
boundary for a proposed GLOBAL-unmatched-leaf access bound. It does not
give a Shellsort lower bound or finish the positive joint-fee research.
The useful direction remains inherited child matching credit, rather
than replacing it by the nearest global unmatched source.

## Actual fixed numeric input and its two real children

Use the complete ordinary Gray K_(m,m) compiled as cyclic perfect
matching rounds. With source and sink coordinates0,...,m-1 its actual
shift order is

    c = (1 + reflected(m)) mod m.

Let h=2^a, a>=3, q=h^2, and m=2q. Put one of the established all-unit
sparse SG inputs b of size2q on the first completed child

    parent L_(2i) = b_i,
    parent R_(2(j-1 mod q)+1) = b_(q+j).

The offset of the sink embedding is retained. In unshifted local sink
coordinates (parent R_(2j+1)), the induced child shifts are reflected(q),
whereas the standard SG shifts are 1+reflected(q). The displayed j -> j-1
embedding gives the exact literal equivalence.

Put the other child's keys higher and already ordered:

    parent L_(2i+1) = 2q+i,
    parent R_(2i)   = 3q+i.                              (SR1)

Both earlier child populations are fixed by this ONE original input.
The low child's actual Gray fee is K^2, all unit, where

    K=h/2 - 1_(a even).

The high child has zero fee. At their actual completion checkpoint every
low-child source is below every low-child sink, and ALL of those2q keys
are below every high-child key. The only remaining cross orientation is
therefore high-child sources against low-child sinks. Its FIRST late
perfect matching exchanges all q pairs and ends the complete process.
Thus this is a real whole parent history, not a fresh late input.

## One adjacent rank update has a long path and one unit of global credit

Consider adjacent thresholds k=q+1 and k+1=q+2, still below the PARENT
median m=2q. In SG's K-by-K unit stream the numerical pair

    (q+1,q) occurs K-1 times,
    (q+2,q+1) occurs K-2 times.

No other early gate changes in this adjacent-threshold update: a unit
swap of numerical ranks A,A-1 contributes only at threshold A. Hence
the low-child matchings differ in2K-3 edges. The parent's one late round
adds exactly one changing edge, the edge carrying low-child sink key
q+1. The whole true alternating path therefore has

    |M_(q+1) symmetric-difference M_(q+2)| = 2K-2.        (SR2)

The fixed high sources receive the low-child output sink keys q,...,2q-1.
The parent's unmatched-source set U_k consists entirely of odd physical
source sites. Just before this update it is the full odd coset minus the
site receiving q; just after it also excludes the site receiving q+1.

For a fixed source leaf v define the global low-bit nearest-U height

    ell_v(U)=min{t: (v mod (m/2^t)) occurs in U},
    Phi(U)=sum_v ell_v(U),

with ell_v(empty)=log_2(m)+1. This is the full leaf-cluster capacity,
not the weaker sum log|U intersect node|. Its total available increase
is O(m logm), and a last-unmatched-leaf deletion can increase it by
Theta(m).

In (SR1), however, this particular update has EXACTLY

    Phi(U_(q+2)) - Phi(U_(q+1)) = 1.                   (SR3)

Indeed all even leaves remain separated from U until the root. All odd
leaves except the two missing ones are still unmatched. The two missing
sites differ, in their local q coordinates, by a nonzero multiple of h
of magnitude less than q/2: they inherit distinct SG sink columns from
{jh+h-1:0<=j<K}. The local translation j->j-1 and the one late matching
preserve this difference. Thus they are not the two siblings separated
by m/2 in physical parent coordinates. The newly removed leaf has its
sibling still in U, as does the previously missing leaf. Only the new
leaf's height changes, from0 to1.

Combining SR2--3 gives a genuine all-size family with path length
Theta(h)=Theta(sqrt(m)) and global cluster gain1. Consequently no fixed
constants C,D can prove

    pathcost <= C log(m) + D Delta Phi(U)

on all real Gray rank updates. This is precisely the saturated-child
debt: the global unmatched leaves lie outside the low child's completed
component, while that child has a real long internal alternating path.
Its inherited matching credit must remain visible in a positive bound.

## Numerical check of the signed slack proposal

The pure driver scratch-joint-history-oct19-saturated-sg.py executes the
two actual binary thresholds using the complete parent's real Gray
rounds. It computes their literal matching symmetric difference and
their real unmatched leaves, without invoking an old verifier.

For h=8,16,32,64 it found respectively

    parent m      128, 512, 2048, 8192
    K               4,   7,   16,   31
    pathcost        6,  12,   30,   60
    Delta Phi       1,   1,    1,    1.

It also evaluated the *unproved* slack candidate

    Q_j=1+earliest-round-index from an unmatched source to sink j,
    H=sum_(matched j) log(Q_j-P_j), A=sum_(all j) log Q_j,

where P_j is the matched round's one-based index. The exact nearest
increase on this family is log2+log((q+2)/(q+1)). The observed residuals
pathcost+Delta H-4 Delta A were -.526,4.047,20.468,49.010.

There is also an exact all-size bound rejecting this SINGLE global
slack potential. Write P_(t,s) for the one-based true early round of
selected SG row t and column s. The common row-block / column order
implies P_(t+1,s)>P_(t,s) and P_(t,s+1)>P_(t,s). Just before the update,
column s=0,...,K-2 is matched to row s+1; just after, column s=0,...,K-3
is matched to row s+2. Column K-2 becomes the newly late-matched sink.
All these sinks initially have Q=q+1; the new late sink then has Q=q+2
and P=q+1, giving slack1. Other matched slack terms stay unchanged.
Consequently

    exp(Delta H)
      = product_(s=0)^(K-3)
          (q+1-P_(s+2,s))/(q+1-P_(s+1,s))
          / (q+1-P_(K-1,K-2)).

Put D_s=q+1-P_(s+1,s). Since P_(s+2,s)<=P_(s+2,s+1), each numerator
is at least D_(s+1). The product therefore telescopes from below:

    exp(Delta H) >= 1/D_0 >= 1/q,
    Delta H >= -log(q).                                (SR4)

Deleting the outside unmatched leaf affects exactly two nearest-probe
basins: one even sink's Q changes1->2 and one odd sink's Q changes
q+1->q+2. The old and new missing leaves are not dyadic siblings, so
neither is the other's second probe. Thus the displayed exact formula
for Delta A follows. In particular, for ANY fixed C,D,

    pathcost + Delta H - C Delta A
      >= 2K-2-log(q)-C[log2+log((q+2)/(q+1))]
      > D log(m)

eventually. The candidate inequality with one global Q-slack and one
global nearest-probe bank is therefore false as well. Its missing
structure is the saturated child's internal boundary ports. A viable
actual access potential must represent that inherited child matching
structure, even when every global unmatched source lies elsewhere.

Research continues on the inherited matching/cluster account. Neither
this boundary nor the earlier protected Ferrers lemma closes the
global positive complexity target.
