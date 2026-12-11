# An exact ordinary affine bank at one DE stage

2026-10-19 joint-history continuation. This is an all-size calibration
of the actual complete-pass schedule, not a new worst-case order for
the complete sorter. In particular a top-stage cost N log N is fully
compatible with the desired whole-word bound. The useful conclusion
is that a uniform O(N) fee for each ascending DE stage cannot follow
from the DE support and entry conditions alone.

## AS1. A genuine ordinary input and complete phases

Let N=2q, q dyadic. At physical positions i and q+i put

    L_i=2(q-1-i),       R_i=L_i+1,      0<=i<q.

These are precisely the distinct ranks 0,...,2q-1. The complete
q-pass is inert. All larger dyadic stages are vacuous, so this is
a valid top-stage entry of the actual DE word, without acquiring
an auxiliary order on a different input.

For 0<a<q, a complete (q+a)-pass is exactly the matching

    (L_i,R_(i+a)),       0<=i<q-a.

There are no hidden insertion iterations: N<2(q+a). Process any
strictly increasing offsets a_1<...<a_D. Fix A<q/3, and consider
only the prefix with a_j<=A. Every source index

    A<=i<q-2A

has its comparison and all its backward dependencies away from
the finite ends of the two rows. Indeed a dependency crossing a
processed matching changes the column by plus or minus a_j and
changes row. Along a backward path the offsets decrease and the
signs alternate, so the cumulative column change has magnitude
at most A. This is an actual finite-array statement, not a periodic
or infinite input substituted for a finite one.

## AS2. The exact threshold reflection

On that common interior the two value profiles after any prefix
have the form

    L_i=2(q-1)-2i+s,
    R_i=2(q-1)-2i+1-s.

Initially s=0. At offset a the signed difference at every interior
gate is

    delta=2a+2s-1=2(a-t),       t=1/2-s.

Consequently either the entire common interior of this phase is
inert, or every one of its q-3A comparisons succeeds. In the latter
case

    s <- 1-s-2a,        t <- 2a-t.                 (AS2)

In the former case t stays fixed. Put a_0=0, t_0=1/2 and
Z_j=t_j-a_j. Then Z_j>=0 and exactly

    Z_j=|Z_(j-1)-(a_j-a_(j-1))|.                  (AS3)

The actual success condition is a_j-a_(j-1)>Z_(j-1).
All Z_j are half integers, so an equality never needs a tie rule.
An active prefix phase therefore costs at least q-3A actual
ordinary successful exchanges.

## AS3. Integer geometric spacings: many active phases

Here no rounding of a real random model is needed. Let successive
integer spacings D_j=a_j-a_(j-1) be independent positive geometric
variables with parameter p. The first phase is active and
Z_1=D_1-1/2. Suppose Z=K+1/2, where K has the geometric-on-zero
law P(K=k)=p(1-p)^k, and let D=M+1 with M an independent copy.
Writing v=1-p gives, for r>=0,

    P(M>=K, M-K=r)=p v^r/(2-p),
    P(M<K, K-M-1=r)=v p v^r/(2-p).

In both cases the new residual Z'=|Z-D| is again a geometric-on-zero
variable plus 1/2, independent of the active/inactive indicator.
The active indicators after the first are therefore independent
Bernoulli variables with probability 1/(2-p)>=1/2. This is an exact
integer identity for the ordinary rank input AS1.

For example choose p=512 ln(q)/q. The offsets are the success sites
of an independent Bernoulli process on {1,...,q-1}. With probability
1-exp(-c ln q), there are Theta(ln q) active offsets before A=floor(q/8):
take a fixed c_0 ln q of the first spacings, use the usual geometric
sum bound to put all of them below A, and use the independent
Bernoulli bound for their active indicators. These two high-probability
events need not be independent; their union bound suffices. AS2 then
gives an actual top-stage fee

    W_stage >= c_1 q ln q = Omega(N log N).         (AS4)

The total number of selected offsets is at most 1024 ln(q) with
probability 1-q^(-c_2), after harmless adjustment of the fixed
constants. Their character bias is below 1/2 with probability
1-q^(-c_3), by the same Bernoulli Fourier concentration used for
the DE construction. The constants can be enlarged together if
required; the conclusion uses O(log q), not a sharp coefficient.

At sufficiently large q this event can also coexist with the
growing short-relation exclusions. For a previously fixed valid
support, DE8 excludes a vanishing fraction q^(-3/4) of each candidate
offset. Coupling the Bernoulli selection to independent candidates
loses at most polylog(q) q^(-3/4) probability. Thus there exist
ascending O(log q)-mixer stages satisfying the small-bias and growing
relation requirements while still having AS4. One may include this
additional finite, input-independent condition in an offline choice
of the infinite family. This does not assert that an already chosen
lexicographically first DE family has AS4 at every scale.

## What AS4 does and does not rule out

The source is one ordinary input throughout all actual complete
passes in this stage. It is q-held, larger-stage entry conditions
are vacuous, and the finite endpoints were explicitly retained.
The obstruction is not an arbitrary edge-bank replacement.

It only rules out a general O(N) ascending-stage estimate from these
premises. It does not supply Omega(N log^2 N) for the whole word:
the later stages act on the actual output of this expensive stage,
and that output cannot be replaced by a fresh affine source. A
successful ordinary proof should charge this stage to information
or disorder that the subsequent dyadic stages cannot reacquire for
free. The existing DT tiny-span absorption and RT late-rank-tree
payment remain valid; AS4 lies naturally in their mesoscopic,
premature complement.

Fresh finite check: `scratch_joint_history_oct19_ascending_affine_stage.py`
executes ordinary complete insertion passes literally. Exhaustive
small prefixes and independent larger samples gave 876 histories,
31,548 complete phases, and 31,358,797 actual successes. The ordinary
rank source, common finite interior, exact reflection, gate activity,
and per-active-phase lower count all passed. This check supports the
local exact model, not the missing cross-stage ordinary upper bound.

## AS5. The complete finite source has a genuine one-child recursion

The preceding ASC obstruction is not the live DE10 order. The finite
boundary can in fact be analyzed exactly, giving a positive price for
this entire source under DE10. This argument does not discard the
boundary gates or merely certify an infinite bulk.

Maintain an actual active subbank with equally long source and sink
windows of length m. In LOCAL column coordinates its values are

    L_i=C-2i,       R_j=C-2j+d,       d in {-1,+1}.

Its global source and sink window origins may differ. Their difference
is just a translation of the original offset coordinate. Every
remaining inverted edge is inside these two windows, has local offset
b with 0<=b<m, and has difference 2b-d. Offset0 is inactive when d=+1.
This invariant holds initially with m=q, d=+1 and equal window origins.

Let a be the next SUCCESSFUL local pivot. Its entire matching
(L_i,R_(i+a)), 0<=i<m-a, succeeds. Classify a later edge at offset b
according to whether its source and sink were touched by this pivot.
The four exact differences are

    both touched:       2b-4a+d;
    source only:        2(b-a);
    sink only:          2(b-a);
    neither touched:    2b-d.                         (AS5)

For a mixed class, the endpoint index conditions force b<a, so it
cannot be inverted. If 2a<m, the neither-touched class cannot occur
at all: it would require a source index >=m-a and a sink index<a.
All remaining inversions therefore lie in the BOTH-TOUCHED windows

    source [0,m-2a),       sink [2a,m).

Translate the sink origin by2a and replace

    m <- m-2a,    C <- C-2a+d,    d <- -d.             (AS6)

The local offset becomes b'=b-2a. Negative b' cannot be inverted.
Thus only the open RIGHT side of the successful original color
survives. The endpoint b'=0 is active precisely when the new d=-1.

If 2a>m, the both-touched class is never inverted, since b<m<2a
and d<=1. The only surviving bank is the NEITHER-TOUCHED window

    source and sink [m-a,a).

Translate both origins by m-a and replace

    m <- 2a-m,    C <- C-2(m_old-a),    d unchanged.    (AS7)

Here the local offset is unchanged, and all remaining colors satisfy
b<m_new<a: only the open LEFT side survives. If 2a=m neither class
can remain inverted and the bank is finished. A successful a=0 is
possible only for d=-1; it swaps all m unit pairs, changes d to+1,
and removes that color. Its surviving positive colors are again on
the strict right side.

All excluded source-sink pairs are numerically ordered immediately
after this pivot. Sources only decrease and sinks only increase in
every subsequent one-way matching. Such excluded edges can never
become inverted later. This proves the finite-window invariant by
induction, including EVERY boundary and every originally selected
offset, not just the next phase being checked.

## AS6. Actual fee under the live DE10 order

The surviving global offsets always form an interval in the original
ASC order, possibly with the inactive lower endpoint removed. Its
next successful pivot is the earliest executed selected color still
inside that interval. AS6--AS7 retain only one strict child interval.
Consequently the successful pivots follow one branch of the Cartesian
tree of the ORIGINAL selected offsets with their execution priorities.
Restricting the initial interval only contracts or deletes ancestors.

If that tree has height H, the ENTIRE actual finite stage satisfies

    number of successful phases <=H,
    W_stage <=q H.                                    (AS8)

The uncharged q-pass is an actual zero-move identity on AS1. The DE10
deterministic order simultaneously gives H=O(log q/loglog q) in ASC
coordinates. Therefore the full ordinary AS1 family, including its
finite ends, has the true positive price

    W_stage,DE10=O(N log q/loglog q).                  (AS9)

For the same source the old ASC choice admitted AS4's
Omega(N log q). Thus this is an actual order improvement on a complete
ordinary input family. No assertion is made that an arbitrary ordinary
DE entry has AS5's single active affine subbank. The output of this
stage also has not been reset or silently identified with a fresh
AS1 source at the next dyadic stage. Those general and whole-word
obligations remain open.

Fresh independent `scratch_joint_history_oct19_affine_one_child.py`
enumerates every priority permutation through q=8 and samples arbitrary
selected subsets/priorities through q=512. It literally executes every
complete insertion pass on all 2q ordinary sites, checks its ENTIRE
success set against the active windows, checks both affine profiles,
and in the small cases checks all potential future physical edges
after every phase. It also computes the original Cartesian height
independently. Results: 6,633 histories, 100,677 complete passes,
156,880 actual successes, and 18,175 successful pivots. Both left
children (5,381), right children (7,257), and successful zero-offset
subpivots (1,852) occurred; all checks and AS8 passed.
