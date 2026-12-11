# Same numerical input: lacunary mean grows, full macro support has exact linear mean

2026-10-14. Root alone. All-size SAME-input comparison of412's sparse
law with399's actual one-child law; not Lean-verified. This is a
support/order-law distinction, not a complete sorting-time theorem.

## An exact fixed-slot embedding of the descending-parity family

Keep412's input E_n=(descending even ranks |descending odd ranks)
on2n keys. Its last left slot has value0, and its first right slot
value2n−1. Both are numerically inert under ALL macro gaps n+d,
0<=d<n. Color0 is entirely inert: every left even value is smaller
than its same-index right odd value.

The remaining left participant slots are0,...,n−2, and right slots
have side coordinates1,...,n−1. Subtract1 from each participant value;
their values are EXACTLY

    D_(n−1)=(2n−3,2n−5,...,1 |2n−4,2n−6,...,0).

Original color d>=1 compares Li with R_(i+d); on local participant
coordinates it is color c=d−1 of the size n−1 macro D process.
Thus EVERY full-support word on colors0,...,n−1 restricts to a
literal same-history D_(n−1) word on colors c=0,...,n−2. No key
reset, no independence assumption, no suppressed active gate.

Uniform color0,...,n−1 order has a uniform relative order on1,...,n−1,
so399's exact distribution and range apply:

    E_FULL W(E_n)=n−1,
    min_FULL W=ceil((n−1)/2),
    max_FULL W=n(n−1)/2.

The n=1 case is trivial0. These facts reuse399's proved one-child
distribution; the new connection is the actual fixed-slot embedding
and its contrast with412's SAME input under sparse selected offsets.

## Sparse record law, extremal order and arbitrary word distributions

For the SAME E_n and offsets a_j=4^j,0<=j<p, n>=2a_(p−1),412 gives
the exact wordwise fee sum_(record a)(n−a). Therefore

    min_SPARSE W=n−a_(p−1),
    max_SPARSE W=pn−sum_j a_j.

The descending offset word attains the minimum: its first largest
offset makes all remaining selected gaps inert. The ascending word
attains the maximum: every exposed offset is a record. Every word
contains the largest offset as one record and each other record has
positive fee, proving the range without optimization or sampling.

For ANY distribution on these sparse permutations chosen independently
of this fixed input, let q_j be the probability that a_j occurs before
ALL larger selected offsets. Then exactly

    E W=sum_j(n−a_j)q_j,
    (n−a_max) E[number records]<=E W<=n E[number records].

Thus for a growing family satisfying n>=2a_max, O(n) mean on this
source is equivalent to O(1) expected record count. Uniform sparse
orders have E records=h_p; descending has1. This is a necessary
condition only for these selected supports on this source, not a
general constraint on all gap schedules or on smaller sorting suffixes.

## Adding intermediate increments changes actual expected traffic

With n=16^p, the uniform sparse law has

    E_SPARSE W=n h_p−sum_j4^j/(p−j)=n h_p+o(n),
    E_FULL W=n−1,
    E_SPARSE W/E_FULL W ~h_p=Theta(log log n).

For ALL n>=2 the constructor p=floor(log_4(n/2))+1 instead gives
the same unbounded ratio up to an additive bounded term. These are
different column laws on the SAME fixed numerical input. Their
relative orders can be coupled by sampling a full word first and
restricting it to the sparse offsets; each marginal is the stated
uniform law. Positive reduction in expectation implies some actual
full words pay LESS than their sparse restrictions, despite executing
additional real insertion passes. No pointwise domination of either
law is asserted, and it is not necessary for the exact mean contrast.

This refutes a proposed monotonic expected MOVE lower under adding
gap passes to a uniform-word support. The older passes can change
later actual traffic; their fees cannot simply be appended to the
old sparse process while its state trajectory is left unchanged.
It does not refute monotonic nonnegative cost when appending a suffix
AFTER the entire sparse word has already run; that distinct statement
remains true.

The comparison count under these macro laws moves the other way:

    C_SPARSE=pn−(4^p−1)/3=Theta(NlogN),
    C_FULL=n(n+1)/2=Theta(N²), N=2n.

Hence move suppression by dense support does not supply the secondary
uniform-INPUT average TOTAL target. This experiment is fixed INPUT,
random WORD, and neither band alone is a complete sort. A schedule
design must pay its actual scanning architecture and sorting suffix.

## Verification and remaining research

The verifier checks the embedding numerically at every participant
checkpoint for ALL small full words, computes exact dense moments
independently by standard insertion, and compares sparse record fees
and extrema on the SAME inputs. It supplies an explicit full/restricted
word pair with reduced actual moves. Larger sampled coupled words
check only implementation; all-size formulas follow from412/399 and
the literal participant embedding given above.

Main matching and secondary uniform-INPUT expected TOTAL NlogN remain
OPEN/ACTIVE.412's graph-universal competition gate is FALSE, while
support-specific density and a correctly paid actual history are
essential to any continuing linear macro budget proof.

Completed independent audit:46233 complete dense words and362879
participant checkpoints;153 complete sparse record words and10 exact
extremal order checks;40320 coupled full/restricted word pairs at n8,
with mean move reduction1/2. The explicit full word(0,1,5,2,3,4,6,7)
costs10 while its sparse restriction(1,4) costs11. Another36 larger
sampled restrictions check implementation only. All final checks passed;
all-size formulas use the literal D embedding and412's wordwise theorem.
