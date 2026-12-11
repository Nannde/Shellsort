# Shared binary ancestry spends new, disjoint actual triple tokens

2026-10-27. Positive all-size same-history theorem. Unregistered, not Lean
verified. Complements JG1--4 and BT1--3. Deep balanced shared ancestry has
an exponential weighted tail; unbalanced ancestry is reduced to actual
nonshared events. The remaining fresh-event stock is not asserted small.

## SA1. Three real consecutive records

Take three consecutive actual matching records in one nonzero even-
popcount residue block,

    g0=4mH+r, g1=2mH+r, g2=mH+r,  m>=1.

Retain the genuine H-sorted input and actual chronological microevents.
Call an event shared when it is the common productive successor of two
previous-record source events with disjoint numeric intervals (OP/BS I).
Let e at source i in the g2-pass be shared, and suppose BOTH its g1
parents are shared. Then its four g0 ancestors have source sites

    i-3mH, i-2mH, i-mH, i,

and intervals [B_j,A_j], j=0,1,2,3, in increasing site order. Their low
endpoints and high endpoints separately strictly increase by H-order.
The two g1 parent intervals are

    [A0,B2], [A1,B3].

Their being disjoint in the required order is EXACTLY B2<A1. Hence the
middle two g0 intervals overlap:

    B1 < B2 < A1 < A2.                                SA1

The root e exchanges precisely the old numerical pair A1>B2. This is
actual two-stage transport, with all four ancestral source events kept.

## SA2. Independent token payment, disjoint even from BT

Apply BT1's H-chain proof to these middle two g0-successes, whose start
difference is mH<g0. The BT1 geometric/import argument does not require
this difference to equal g0 minus the next actual request. All m+1
intermediate H-spaced g0 edges must be real successes. At the actual
RIGHT middle source event (start i-mH), the m earlier high keys occupy
its interior physical/numeric rectangle. Assign these m ACTUAL triple
tokens (right-middle event id, earlier high-key label) to e.

The assignment is globally injective. A right-middle event pass has
quotient 4m, so its candidate root pass two records later has quotient
m uniquely. Within those passes its root source is i=(right-middle
source)+mH, uniquely. Different residues/bands/pass identities cannot
collide. Thus no token is reused by a different depth-two root.

Moreover these recipient source events are NEVER BT's original blocked-
lower-port recipients for the g0->g1 transition. Such a blocker would
come from i-3mH with high A0>B2; the shared left parent gives A0<B2.
Consequently the two token pools are disjoint, even on one source pass.
Writing Z2 for all these depth-two roots over the ONE full history,

    D := sum_(e in Z2) q_e = #new assigned tokens,
    D + sum_(BT transitions t) m_t b_t <= T_actual.     SA2

Here q_e=m is the root's quotient, and T_actual is the sum of actual
microevent rectangle occupancies over the COMPLETE original compiled
history. No input or stock is reset. T_actual may still be quadratic.

## SA3. Complete shared depth and physical uniqueness

Assign every nonshared event depth d=0. Assign a shared event e the depth

    d(e)=1+min(d(left parent),d(right parent)).

For a fixed k>=2, an event of depth>=k has a complete binary reverse
ancestry for k levels. Reverse branches subtract distinct dyadic source
shifts. At every fixed ancestral level, their starts are distinct subset
sums of those dyadic shifts; therefore all 2^j ancestors at distance j
are distinct actual events. There is no merging inside one reverse tree.

In particular at distance k-2 there are exactly 2^(k-2) ancestors z of
depth>=2. Each has quotient q_z=2^(k-2)q_e and its own SA2 token set of
that size. Conversely any such z can be ancestor of at most 2^(k-2)
roots at distance k-2: each event has at most two productive successor
ports. Fractionally assign 1/2^(k-2) of each z's assigned tokens to each
root using z as an ancestor. Every token's total load is <=1. Each root
receives token mass 2^(k-2)q_e. Thus on the SAME global token bank D,

    2^(k-2) sum_(actual e:d(e)>=k) q_e <= D, k>=2.    SA3

The right side is the SINGLE original SA2 bank. It is not a new copy of
T_actual for every depth. Ancestral passes identify original event ids,
so the inequality already includes different record blocks and bands.

## SA4. One exponential-depth moment, with no stock resampling

For any fixed 1<lambda<2, layer-cake summation of SA3 gives

    sum_(e:d(e)>=2) q_e lambda^(d(e)-2)
      = D +(lambda-1) sum_(k>=3) lambda^(k-3)
                            sum_(e:d(e)>=k)q_e
      <= D [1+(lambda-1)/(2-lambda)]
      = D/(2-lambda).                                SA4

For example lambda=3/2 gives a bound of 2D. This controls genuinely deep
balanced shared production using one common actual cancellation bank.
It does NOT bound arbitrary ancestor height: a long comb can have depth
one because every shared event has one nonshared parent.

## SA5. A constant-factor charge for ALL unbalanced shared events

This last issue has a direct population interface. In one real record
block let I_j be shared events at record j inherited from record j-1,
and let N_j be ALL remaining events at record j. Thus

    N0=W0, N_j=2rho_(j-1)+F_(j-1) for j>=1.

A shared event not in Z2 has at least one nonshared parent in N_(j-1).
Choose one such parent. A parent has only two ports and therefore
receives at most two such charges. Hence, with no tree balance premise,

    |I_j\Z2| <=2N_(j-1),
    sum_j W_j <=3 sum_j N_j + |Z2|.                   SA5a

More locally, events in Z2 with quotient>=K cost at most D/K; applying
SA5 only to those shared roots and retaining their actual earlier
nonshared parents yields

    #{shared roots with q>=K} <=2 sum_j N_j + D/K.    SA5b

The parent events and N_j are real events of the same input, including
fresh F events. Across the cross-residue JG valuation bank, all these
fresh events draw from ONE immutable entry inverse-edge pool, and each
source/sink rank-cut strand can be consumed at most once. Their total
unweighted population has NOT yet been bounded by O(N log H).

Thus SA5 pays skew/comb reuse by actual nonshared leaves with load two,
while SA2--4 pay the remaining balanced production by distinct triples.
It removes a per-record-logarithm multiplication of the nonshared fee
in this reduction. It does not remove that fee or replace it by an
independently maximized stock. Paying the common fresh-entry population
and original scans remains necessary for the final complexity goal.

## Fresh independent replay, including deep ordinary witnesses

scratch-agent-oct27-joint-geometry-shared-ancestry.py uses pure request
construction and the fresh literal occupancy runner. It checks each
shared parent/root identity, SA1 inequalities, every actual imported
interior-key witness, source/root injection, disjointness from all old
BT tokens, SA2, every finite SA3 tail, and SA4 with exact rational
lambda=3/2. It retains the entire original word's W/C/scans.

245 complete histories pass, including 240 ordinary saved/random
histories and five explicit 2-sorted source families through N2048.
For N=2^L, L=7,...,11, choose offset K=4ceil(N/6), use distinct raw values
2i+2K at even sites and 2i+1 at odd sites, then rank-compress. With
B=2^(L-2), those actual words contain complete shared depth L-3, through
8 in the checked range. These finite witnesses show why constant-depth
assumptions are unsafe; no all-size depth formula is claimed from them.

Whole totals:190950 moves,2142745 comparisons,1985381 scans,1742258 actual
triple tokens;3555 depth-two roots use37032 NEW distinct tokens, disjoint
from36905 original BT tokens. Fifty exact exponential-tail checks pass.
The245 histories contain35211 actual record moves,28275 nonshared record
moves and3381 unbalanced shared charges; every chosen nonshared parent
has load at most two and SA5a is checked on each complete history.
The separate audit is scratch-agent-oct27-joint-geometry-shared-ancestry-audit.json.
No old validator/audit, shared handoff/index, Lean source or goal changed.
The final main goal remains active: D and the fresh-event stock can still
be large, and no new asymptotic Shellsort upper is asserted.

## SA6. Whole record traffic costs ONE terminal population, with constants

The fresh population in SA5 need not be separately priced. Use OP's exact
same-history transition identity, writing b_t,rho_t,F_t for transition t,

    W_(t+1)=W_t-b_t+rho_t+F_t.

Since N0=W0 and N_j=2rho_(j-1)+F_(j-1) for j>=1,

    sum_j N_j = W0+2sum_t rho_t+sum_t F_t
              =2WJ-W0+2sum_t b_t-sum_t F_t.

Substitution into SA5 gives the ALL-event block estimate

    sum_(j=0)^J W_j
      <=6WJ-3W0+6sum_t b_t-3sum_t F_t+|Z2|
      <=6WJ+6sum_t b_t+|Z2|.                         SA6a

Every ordinary event in every actual record is included. Old untouched
fresh inventory is retained and cancels with its true negative sign in
the terminal accounting. There is no factor J or log B multiplying the
single terminal event count WJ. No independent entry population was
maximized to obtain this estimate.

The same proof works if a real contiguous record block is stopped at
ANY terminal quotient Q>=1; it need not finish at quotient one. Every
BT token multiplier in this prefix is >=Q, and every SA2 root quotient
is >=Q. Define Tsel as the union of the actual BT and SA2 token sets
selected from this SAME prefix. They are disjoint by SA2. Therefore

    sum_prefix W <=6Wterminal+6 Tsel/Q.               SA6b

Indeed6 sum b+|Z2| <=(6/Q)(sum m_t b_t+sum_(Z2)q_e)
=6Tsel/Q. Tsel is a subset of actual tokens in the real prefix; its
value is not reset to the full original inversion stock at a boundary.
The root event itself may have its source two records earlier, all
within this prefix as required by its definition.

For Q=1, using Tsel<=Tprefix and the exact literal inversion decrease
DeltaInv=Wprefix+2Tprefix gives the optional corollary

    Wprefix <= (3/2)Wterminal+(3/4)DeltaInv.

This is only a constant-factor bound using a possibly quadratic actual
inversion decrease, not the final asymptotic result. SA6b with growing Q
is the useful truncation interface: a long high-quotient block pays just
one lower-quotient terminal population and its own selected density
stock divided by Q. Different residues must still share those actual
stocks and terminal populations through JG1--4/HP. Zero-residue and
exceptional acquisition, comparisons and scans remain in the full word.

The fresh driver now checks BOTH SA6a inequalities on all1469 actual
whole record blocks in its245 complete histories. Its token-union checks
already establish the all-prefix payment premise; the proof supplies
SA6b at arbitrary real truncations. No new input or word distribution
is introduced. The final global complexity goal remains active.
The latest fresh audit additionally checks SA6b at ALL4270 real nonempty
record prefixes in those245 histories, using the accumulated selected
BT/SA2 tokens and that prefix's actual terminal quotient Q. All pass.

## SA7. Selected triple tokens are distinct future physical inverse pairs

JG1--3 also hold if the analysis entry host contains ALL physical gaps
h in[H,C) with valuation v, including arithmetically omitted/inert ones.
JG1 is valid for every such h, and the same pair-sum argument forbids
entry two-edge directed paths. The real actual word still executes only
its original retained gaps and every paid helper.

Each SA2 or BT selected token is an earlier high key c imported to an
interior SINK physical site k before the recipient event at SOURCE i.
Just before the recipient exchanges A>B, the pair(i,k) is inverted
A>c; afterwards its values are B<c, so that physical pair is permanently
ordered for the rest of this valuation bank. Its gap is at least H, less
than C, and has the SAME valuation v:

    BT donor gaps = (m+k)H+r, 0<=k<m,
    SA2 donor gaps = (3m+k)H+r, 0<=k<m.

Thus the union of BOTH selected-token pools injects into bank-entry
inverse physical source/sink pairs in this enlarged host. Each pair can
be charged only once because its source decreases and sink increases.
Unlike the mere token identity, this statement couples different source
passes/residues through one immutable physical entry pool. It remains
valid when the rank currently residing at that sink changes afterwards.

These donor edges are genuine future inverse possibilities killed by
the current actual event; many are omitted non-power-of-two quotient
gaps. Counting only actual retained-support entry edges would omit
these donors and be incorrect. Counting the enlarged host alone can
still be quadratic, so SA7 is a more geometric common-stock interface,
not a small-budget conclusion. It is suitable for HP's shared physical
column/rank stream; it does not permit rerunning an independently
maximized entry for each donor gap.

The fresh audit now checks the physical pair injection with identities
(H,valuation,source site,sink site) across all245 whole histories:
73937 selected tokens map to73937 distinct physical donor pairs.
