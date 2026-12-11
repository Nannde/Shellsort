# Real cross-order stocks in unit-seed rectangles, including alternative minus seeds

2026-10-27. New applications of GS to an existing legal gap family, plus
an explicitly paid bridge to the original special seeds. This is not a
new gap family or improved final upper. The unit family is already RG's
binary digital grid. Its actual signed ledger remains much too loose
to close the whole-row budget in the tested hard histories.

## US1. Positive and negative unit rectangles are genuinely legal

Fix H=2^h,B=2^b,C=BH and a real H-sorted entry with old DenseTail(C).
For plus seeds execute u(q,v)=qH+2^v, q=B/2,...,1 dyadically, v=h-1
down0. For minus seeds execute m(q,v)=qH-2^v, q=B,...,2 dyadically,
with the SAME descendingv order. Keep original acquisition cost ofH
and the old tail on the same input. Omit only genuinely held/vacuous
passes, or use the full specified seen-once list.

These are the two signs of RG's parent-shared grid, not a new family.
Both have current-row and previous-row positive certificates. Write
g(q,v)=qH+epsilon2^v, epsilon in{-1,+1}. Then

    2g(q,v)=g(q,v+1)+qH,
    3g(q,v)=g(2q,v)+g(q,v+1).

At topv=h-1, g(q,h)=(q+epsilon)H is a positive H-multiple (q>=2
for the minus list). Top earlier-row parents are in the real old tail
or positive H-multiples. Every actual pass therefore is matching.

The stronger new local observation is its pair of REAL cross-orders:
for d=2^v,

    g-d and g+d are qH and g(q,v+1), in either order.

They are truly held beforeg. GS2 consequently applies on the actual
ordinary full insertion history and gives

    W_g<=M_d(before)-M_d(after),
    M_d(x)=sum_(i+d<N)(x_i-x_(i+d))_+.                 US1

This needs no assumption that previously acquired highervalue gaps
belowH are themselves small generators. Only the specified H-multiple
and actual current-row higher seed are used.

## US2. Exact cross-valuation signed ledger, without reserve resets

At the real rectangle entrance define all h stocks M_(2^v). For every
actual pass of columnv charge its US1 drop to that column. For columnj
record every OTHER pass's SIGNED change of M_(2^j), including negative
changes. Let R_j be their total and W_j be actual column moves. Then

    W_j<=M_(2^j)(initial)-M_(2^j)(final)+R_j,
    W_rectangle<=sum_j[M_j(initial)-M_j(final)+R_j].    US2

These are ONE original input's actual arrays. No independently optimized
entry or per-row fresh stock appears. The right side still weights
numeric rank spans and can be very large compared with moves. US2 is
an exact usable interface, not a proved O(NlogB) or O(NlogHlogB) bound.
The latter known baseline comes separately from true matching/counts.

## US3. A real terminal bridge from plus units to the old special family

After the plus rectangle, u_v=H+2^v is held for everyv<h. Extend notation
u_j=H+2^j also forj>=h; those are positive H-multiples, genuinely held.
For the old s_v=H+3*2^v,

    2s_v=u_(v+1)+u_(v+2),
    3s_v=u_v+2u_(v+2).

Thus EVERY oldspecial can be acquired by one true matching complete
pass, in any fixed order, at mostN/2 moves andN scans each. The total
bridge cost W/C/scans is O(NlogH), paid on the actual unitrectangle
output. For specials s_v>=N the pass is vacuous. The output need not
equal the old coefficient3 rectangle's output; the retained orders do.

An alternative is to use the plusunit terminals themselves as the
valuation seed under algebra's anyseed lemma, avoiding this bridge.
That lemma already exists separately and is not claimed here as new.
The bridge is useful whenever a later word explicitly requests the
oldspecial positive-order certificates.

## US4. Full finite reproduction and current proof boundary

Run:

    python scratch-agent-oct27-global-build-unit-stock.py

The new standalone script first executes and counts a real H-pass on
its original ordinary source; C>=N provides genuinely vacuous old tail
in these runs. It then runs both sign rectangles by literal insertion,
checks actual2g/3g andg-d/g+d before everypass, checks matching at each
microexchange and US1 at each completedpass. It updates every stock
after everypass and checks US2 with signed recharges. Plus cases also
execute the entire oldspecial bridge, with actual parent checks and
key comparisons/scans. No old verifier is imported or rerun.

Completed144 histories across h1..6,b2/4/6/8, bit-reversal residue,
reverse-residue and random original inputs, with1426922 rectangle moves,
5040 actual matching-parent checks and5040 actual cross-order checks.
The accompanying NEW unit-stock-audit.json retains all paid prefix,
rectangle and bridge fee triples plus every signed stock column.

The hard bit-reversal input is an ordinary H-sorted array

    x_i=B rev_h(i modH)+floor(i/H), 0<=i<BH.

All earlier completeH-runner sorters are inert on it. In a representative
H64,B256,N16384 plus case, actualW186139 whereas US2's right side is
131108776, despite signed recharges summing to-168042. Thus the
particular signed rank-span interface does not become small merely
by keeping negative terms. This is a concrete countercheck to a
proposed PAYMENT shortcut, not a lower bound on all schedules.

The minus variant also retains substantial actual cost on these sources:
at H64,B256 it has actualW172032. The finite tested values fit
N h(b-1)/4, but no all-size identity or optimality is claimed here
without a separate complete carry/bit-transition proof. Choosing a
mirrored seed family alone has therefore not produced a new uniform
upper from these experiments.

The active constructive obligation remains a different actual prefix,
a seed family with provably better all-input history, or a joint move
payment sharper than independent rank-span stocks. This note retains
the legal positive-order bridge and exact same-input accounting while
making the failed small-stock inference explicit.
