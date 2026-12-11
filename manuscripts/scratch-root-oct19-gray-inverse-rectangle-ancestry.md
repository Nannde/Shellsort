# Bounded inward regeneration of inverse rectangles in one Gray valuation block

2026-10-19. Live root/joint/transport derivation toward the actual TG
thin fee. This is a precise positive history restriction, not a bound
on how many real successes share an ancestor. It does NOT yet prove
the local service LP4 or an improved whole-word Shellsort order.

Use one compiled TG band [H,C), C=BH, all parameters powers of two.
Fix a 2-adic valuation a. Before its block all band gaps of higher
valuation have actually completed, and the old tail >=C is retained.
Any two candidate distances h,g in the block have v2(h)=v2(g)=a,
so their sum is either a previously completed higher-valuation band
gap or belongs to the old tail. In either case h+g is genuinely held.
The actual passes in this block, including compiled odd multiples,
are matching passes. No historical fixed source/sink roles are assumed.

## RA1. Exact output inverse-edge dichotomy

Let one real g-pass take x to y, and take an output inverse edge
i<j, j-i=h in [H,C) with v2(h)=a. Then y_i>y_j.

Call an update at i anti if y_i>x_i, and at j anti if y_j<x_j.
If neither is anti, then

    x_i >=y_i >y_j >=x_j.                            RA1a

Thus the SAME physical inverse edge existed on entry and its old
numeric interval contains the output interval.

If i is anti, the matching property says y_i=x_(i-g), from a genuine
successful comparison (i-g,i). If j were not anti, y_j>=x_j would
imply x_(i-g)>x_j, violating the old held h+g order. Therefore j must
also be anti. The symmetric reasoning shows that one anti update
always forces the other. In the double-anti case

    y_i=x_(i-g),  y_j=x_(j+g),
    x_(i-g)>x_(j+g).                                 RA1b

The old OUTER inverse edge has physical span h+2g and precisely the
same two numeric endpoints as the output edge. Both outer positions
exist because they are actual successful gate partners. Since the
old tail C is held at this complete checkpoint, necessarily h+2g<C.

This rules out claiming that pair-sum-held alone supplies historical
fixed roles: two anti updates can regenerate an inner candidate edge
from a true outer inversion whose THREE-term span h+g+g is not held.

## RA2. A genuinely iterable backward inventory witness

Start with any current inverse candidate edge in this valuation block.
Trace backwards through the actual completed passes. Apply RA1a by
keeping the physical endpoints and enlarging the numeric interval;
apply RA1b by moving both endpoints outward by g and keeping the
numeric interval exactly. Every new physical distance remains

    h' in [H,C), v2(h')=a,

because adding 2g preserves valuation a and the old inverse edge
cannot have span >=C. Thus the same pair-sum premise applies at each
earlier step. This is not an induction on the locations of one fixed
numeric pair: RA1a permits the numeric endpoints to change outward.

Along this ONE backward witness:

* its physical midpoint i+j is EXACTLY conserved;
* physical span never decreases;
* the enclosing numeric interval never shrinks;
* every double-anti step increases physical span by at least 2H.

Consequently there are fewer than B/2 genuine outward expansion
steps. Arbitrarily many favourable inherited steps are allowed, but
they do not change the physical endpoints. The finite bound depends
on B, not on the ambient magnitude H or on the number of passes.

## RA3. Distinguish inventories, key trajectories, and service

It is FALSE to infer this depth bound simply by following the same
two numeric keys through their locations: between two fixed-edge
births those keys can move, including excursions to physical distances
below H. RA2 avoids that gap by tracing the physical-edge INVENTORY
and allowing a containing numeric interval, rather than requiring a
fixed numeric pair at favourable steps. Every application of RA1 is
at a complete matching-pass checkpoint with genuine h+g order.

RA4 below strengthens the one-step map to an INJECTION, removing
copying within one valuation block. A backward interval can still
enlarge an initially thin interval into a thick one. Bounded depth
and a conserved midpoint by themselves do not pay the large initial
inventory. In particular arbitrary monotone fixed-role dense
orders can have large cost even with zero regeneration. To obtain
the desired TG thin bound, one must combine RA2 with actual Gray
priority, inherited numeric populations, ambient rectangle capacity,
or another shared stock; merely multiplying a static bound by an
uncontrolled function of B need not produce a global gain.

A successful target remains

    U_H<=A N log(2H)+N F(B),

with absolute A and a finite computable F, as in LP6. The coefficient
of log H must not silently grow so fast with B that it cancels the
growing compression ratio. This note records the new exact genealogy
on which that still-open combinatorial service argument may operate.

## RA4. Stronger: actual inverse-edge inventories never copy tokens

Transport found the following missing injectivity, independently
checked by joint and root. In a fixed real g-pass, map each output
inverse candidate edge by RA1a to itself or by RA1b to its outer edge.
Two inherited images are different. Two outer images are different,
because their endpoints are the input endpoints translated by the
same offsets (-g,+g). A collision could only have one inherited and
one outer image.

Suppose the inner output edge (i,j) has values A>B, inherited from
old outer positions p=i-g and q=j+g. Their actual output values are
D=x_i and E=x_j, since both successful gate pairs exchange. The
genuinely held distance h+g gives

    D=x_i <=x_q=B<A=x_p<=x_j=E.

Thus output positions (p,q) are ORDERED, so that outer edge is not
also an inherited output inverse edge. There is no collision.

Every output candidate inverse edge therefore has a DISTINCT old
candidate ancestor, preserving its midpoint and enclosing its
numeric interval. Compose these injections through the actual block:
each old token has at most one surviving descendant. It can move
inward by 2g or remain in place, its numeric interval can shrink,
and it may disappear. No tokens are born or copied within the block.

Moreover each successful current g-edge on entry consumes a token
which has NO output descendant. Its own output is ordered. For it
to be the outer image of another output candidate would require
that candidate's positive distance be g-2g=-g, impossible. Thus
each actual success permanently consumes a distinct token of this
block's entry inverse inventory.

This does not complete the desired bound: that inventory can have
Theta(NBH) tokens, and a thin output may have a thick ancestor.
Nor may the block-entry bank be reset free at the next valuation.
The gain is exact nonduplicating ancestry with a real consumed-token
interpretation. A new quantitative estimate must use Gray timing,
numeric interval shrinkage, or cross-block acquisition to reduce
the initial and incoming token price to the target in RA3.

Fresh literal compiled TG replay checked 1,065 genuine matching
passes, 6,342 output inverse-edge injection images, and 3,495 actual
successes whose consumed old tokens were absent from the output
image. This run checked real retained-parent histories rather than
free matching inputs. It does not establish a smaller initial bank.
