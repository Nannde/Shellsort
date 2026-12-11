# FULL actual band graphs have a fixed nested-neighborhood elimination order

2026-10-15. Root alone. A structural restriction for the main actual
band/Green/Carleson problem, not a solved cost estimate. Reuses387's
paid long-span barrier and fixed roles. Chordal bipartite/weakly
simplicial graph theory is classical, not claimed new. The relevant
standard characterization appears as Theorem8 of Bruhn, Charbit,
Schaudt and Telle, *The graph formulation of the union-closed sets
conjecture*:
https://www.uni-ulm.de/fileadmin/website_uni_ulm/mawi.inst.081/Henning/unionclosedsets.pdf
The actual-band statement below has a direct elementary proof and
does not depend on that characterization. Not Lean-verified.

## Actual entire history, including long physical chains

Fix m>=1 and an ordinary input at a genuine checkpoint holding ALL
gaps>=2m. This can be supplied by the already executed larger bands;
its cost is not omitted. Execute any word using gaps in the band
[m,min(2m-1,N-1)], with arbitrary support/order/repeats. Define the
initial roles from ALL band inversions, including colors the word
may omit. The387 argument applies to each such actual prefix (one
may append omitted colors after it), and proves:

- No inversion has physical span>=2m, also at each insertion microstate.
- The band has disjoint FIXED source and sink position sets L,R.
  Every successful swap goes from an initial L position to an initial
  R position. Left values decrease, right values increase; an initially
  ordered band edge never becomes inverse.
- Each complete band pass is precisely its entry inverted matching,
  even when its global insertion chains have more than two positions.

The graph studied here is ALWAYS the current inverse graph of ALL
band colors, not a selected sparse subword graph. At the current x,

    (p,q) in E_x iff p in L,q in R,q-p>=m,x_p>x_q.       (1)

There is no need for q-p<2m in this formula: if it failed, the current
span barrier would forbid x_p>x_q. This removal of the upper gate is
essential; without that barrier the conclusion is not asserted.
Processed colors have no current inverse; currently inactive edges
remain inert. For a FULL-support word, all active colors are genuine
remaining candidates. For a selected-support word, (1) is an analytical
completion and its omitted colors are NOT declared actually executed
or free. The explicit omitted-chord obligation below keeps this cost.

## Fixed physical elimination order, changing actual numeric thresholds

Take ANY induced subgraph on L' subsetL,R' subsetR. If L' nonempty,
let p*=maxL' in PHYSICAL position. For every current neighbor q of p*,
q>=p*+m. Hence ALL p in L' satisfy q-p>=m, and(1) simplifies to

    N_(L')(q)={p in L':x_p>x_q}, q in N(p*).            (2)

These neighborhoods are nested by the actual right keys x_q. Thus
p* is weakly simplicial: its neighbors' neighborhoods form a chain.
Delete left vertices in decreasing physical position. The SAME
elimination order works for every induced graph and EVERY reachable
actual state. No input-dependent reordering of the gap word occurs;
this is analytical vertex elimination, not extra Shellsort operations.

Symmetrically the leftmost physical right vertex is weakly simplicial
in every induced subgraph: all its left neighbors lie before every
remaining right vertex by at least m, so their right neighborhoods
are nested by the actual left keys.

In particular E_x has no induced cycle of length>=6. In any proposed
such cycle, its rightmost left vertex has two neighboring right
vertices. Each has exactly two left neighbors in the induced cycle,
and(2) says those two sets are nested, so equal. That already closes
a4-cycle, contradicting an induced cycle of length>=6. This is a
direct proof of chordal bipartiteness, not a random sample inference.
It holds in every fixed original connected component and in every
rank-restricted vertex subset as well; arbitrary edge deletions are
not authorized by this hereditary VERTEX statement.

## A genuine locally covered biclique at every elimination pivot

If p* has a neighbor, choose q* in N(p*) with LARGEST current right
key. Let A=N(q*) subsetL', B=N(p*) subsetR'. Then

    A x B subset E_x.                                   (3)

For p in A,q in B, x_p>x_(q*)>=x_q and q>=p*+m>=p+m;
(1) gives the edge. The edge p*q* is bisimplicial. Every pair in this
biclique is a REAL available inversion at this SAME state. This is
a legitimate covered-block input to409's external-monotone-update
lemma, when fixed once at an exposed stopping checkpoint.

This does not permit repeatedly charging the same vertices after
every analytic deletion or actual split. The pivots' bicliques can
overlap heavily.409's halfrotation cover obstruction and410's actual
dissipation obligation remain relevant. A new occupation/transport
proof must pay that overlap/regeneration on the common history.

## Sparse support has an explicit omitted-chord obligation

The complete current graph remains available as an analytical
completion even when an actual candidate only selects SOME band
colors. A selected active graph can have an induced C_(2k),k>=3,
but every such cycle forces a REAL available inverse chord of an
omitted color. There is a constructive certificate: at the rightmost
cycle left vertex p*, let its two right neighbors be q_low,q_high,
ordered by numeric keys x_(q_low)<x_(q_high). Let p be the OTHER
cycle left neighbor of q_high. Then

    q_low-p>=m, x_p>x_(q_high)>x_(q_low),
    (p,q_low) is a full-band inverse chord.               (3a)

The upper span gate follows from the actual barrier. It is not a
cycle edge because the cycle is simple and length>=6. If its color
were selected, the cycle would not be induced in that selected graph.
If its color were already completed earlier in this SAME band, it
could not be currently inverse. This identifies a genuine missing
or as-yet-unexecuted pass, not a free virtual repair. Different cycles
can force the SAME chord, so summing one fee per cycle would still
overcount; the rank/residue transport congestion remains to be paid.
This obligation applies to arbitrary selected band supports with the
stated actual entry barrier, not just to uniform full-band words.

The barrier cannot be replaced by just disjoint endpoint roles or a
short physical chain condition. At N7,m3, take the ordinary input
x=(4,2,5,6,0,3,1). The FULL band[3,6) inverse graph induced on left
sites0,1,2 and right sites4,5,6 has exactly

    (0,4),(0,5),(1,4),(1,6),(2,5),(2,6),                 (3b)

an induced C6. The forced threshold pair is(0,6), a true inversion
of span2m, excluded by the upper band gate. This source violates
the ACTUAL long-span barrier, so neither(1)'s simplification nor
the conclusion is applicable. It is an explicit hypothesis check,
not an arbitrary-support counterexample to the proved statement.

## Why412's generic sparse graph obstruction does not fill this model

For the actual412 source

    E_n=(2n-2,2n-4,...,0 | 2n-1,2n-3,...,1),

take p>=3,n>=2*4^(p-1), selected offsets1,4,16,...,4^(p-1).
Within this ordinary fixed input select left positions0,3,15 and
right positions n+4,n+16,n+19. The selected-support inverse graph
on those six vertices has exactly the edges

    (0,n+4),(0,n+16),
    (3,n+4),(3,n+19),
    (15,n+16),(15,n+19).                                (4)

Each vertex has degree2; it is one induced C6. The three remaining
pairs have offsets19,13,-11, none in the selected support. There are
no extra edges from the later powers4^j on these vertices. ALLSIZE
this violates(2); it is not a possible FULL-band inverse graph under
the span barrier, even though the ordinary input itself is legal.

In the FULL macroband, the pairs(0,n+19) and(3,n+16) are both REAL
initial inversions, with colors n+19 and n+13. They are not inert
padding or virtual constraints, and they chord the cycle. The third
pair has a gap below n and is unavailable. Omitting the two active
chord colors is exactly where the sparse model escapes the FULL
geometry. This explains a structural separation; it does not by
itself quantify how much their later real passes reduce moves.

412 remains a correct sparse selected-support counterexample and
413's full-support source mean n-1 remains correct. No frozen theorem
is withdrawn. The extra invariant narrows which abstract circulation
counterexamples can be lifted to the FULL-band main direction.

## What remains unproved

No linear expected move budget follows just from the word 'chordal'.
408's local fixed-Phi/forest drift obstruction and440's connected
imbalanced-pool rank obstruction still involve legal full geometry;
this note does not restore either false candidate. One must retain
the diagonal COLOR law, current keys, batch rebates, fixed initial
components and actual terminal reserve397, not merely recognize a
graph class. Proper recoloring can change the numerical mean; the
unregistered444 EDGE-versus-diagonal diagnostic is not a proof of
any asymptotic claim or a cost certificate for this note.

For exact finite calibration on halfrotation H2, uniform independent
EDGE order gives7/3 moves, while actual uniform diagonal COLOR gives
5/2. At H3 the means are23/6 and4. Both use the same full triangular
graph and the same fixed ordinary input; the exact checks enumerate
all corresponding words. This only separates the laws, without a
claim that either asymptotic mean is superlinear.

The fixed elimination order and its genuine covered bicliques give
a concrete joint-geometry route for future Green/occupation payment.
The general fullmacro WORD linear bound, deterministic ALL-input
word selection, cross-band compatibility, scans and optimal original
worst-case bounds remain OPEN. Secondary uniform original INPUT
expected TOTAL NlogN is distinct. All higher-band acquisition is
still charged by the original full word; no fresh image-law reset.

Independent new verification checks237847 complete small barrier
states,297243 current geometry certificates,323058 both-side induced
neighborhood tests,182258 actual covered bicliques,11063 same-input
band histories/32269 complete insertion passes/16064 successful
microstates,70070 direct balanced-subset cycle scans.126 larger real
entries come from2466 actually executed older passes, costing3461
moves and42302 comparisons. A separate supplemental driver scans
1160416 selected-support balanced induced subsets and checks2393
forced C6 chords,63 C8 chords,18 growing412 sources, the explicit
failure without the barrier, invalid inputs and734 exact recoloring
words. All final runs passed. An initial unregistered base run was
terminated after diagnosis of an accidental exponential subset scan
on large diagnostics; the scope was fixed and the final complete
small audit plus larger direct invariant checks rerun successfully.
No failed/terminated run is counted as a passed result, no frozen old
driver/file was run or modified, and no tests substitute for the
all-size positional/key-threshold proofs above.
