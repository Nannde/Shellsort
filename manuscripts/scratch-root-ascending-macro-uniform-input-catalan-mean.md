# Ascending full macro: Catalan gates and exact uniform-INPUT mean moves

2026-10-15. Root alone. Secondary-direction actual INPUT analysis,
complementing400's fixed DESCENDING macro law. The gap WORD here is
fixed, and the initial ordinary input is uniformly random. No priority
claim for Catalan/Motzkin counting, stack matching or linearity of
expectation. Not Lean-verified. No O(NlogN) expected TOTAL result is
claimed, because this full band still has quadratic comparisons.

## The fixed legal band and its causal gate interval

Let N>=2, H=floor(N/2), b=ceil(N/2). Execute the standard insertion
word

    Q_up=(b,b+1,...,N-1).

Every nontrivial chain has length2, so each pass is a matching of
genuine compare-exchanges. Label the left positions L_i=i and right
positions R_j=b+j,0<=i,j<H. If N is odd its middle position H is
untouched. Gate(L_i,R_j) exists iff i<=j and has color d=j-i, gapb+d.
The word processes colors0,...,H-1; gates of one color are disjoint.

Gate(i,j) depends ONLY on the2n original participant keys

    L_i,...,L_j and R_i,...,R_j, n=j-i+1=d+1.

Indeed its left predecessor gate is(i,j-1), its right predecessor is
(i+1,j), and their recursively smaller causal triangles stay inside
this interval. No external gate can alter its inputs before its color.
The unused odd middle key is not one of these participants. Uniform
original permutations induce a uniform RELATIVE order on this fixed
causal set, without a uniform-image reset after any earlier pass.

## A successful outer gate exchanges the local median pair

Relabel the causal interval0,...,n-1. Just before its last gate
(L_0,R_(n-1)), all other triangular cross gates have been processed.
Every already ordered left/right relation remains ordered: left values
only decrease and right values only increase in this fixed-role band.
If the outer values A>B, the already held relations force

    all other n-1 left keys < B < A < all other n-1 right keys.

Thus the swapped values are EXACTLY local relative ranks n and n-1
(zero-based). Their original locations need not be the endpoints.
The gate succeeds iff it succeeds after projecting the n smallest
ORIGINAL causal keys to LOW and the n largest to HIGH. This criterion
retains the actual threshold orbit of the whole causal triangle.

## Ascending colors are canonical parenthesis-stack matching

For any binary initial state, a successful gate matches an initially
HIGH left source to an initially LOW right sink. They become inert for
the threshold forever. Place the potential active symbols in order

    L_0,R_0,L_1,R_1,...,L_(n-1),R_(n-1):
    HIGH at L_i -> opening parenthesis,
    LOW at R_j -> closing parenthesis;
    the other binary values are inactive symbols.

An eligible edge connects an opening to a later closing. Among current
eligible edges of minimum color j-i there is no active symbol between
its endpoints: an intermediate opening or closing would provide a
shorter eligible edge. Thus each effective ascending-color step removes
an adjacent open/close pair in the active-symbol sequence. Ties are
disjoint. Conversely a processed color cannot later become eligible
between still unmatched vertices, since those vertices were already
eligible when that color was processed. Therefore the complete ascending
process is EXACTLY the usual unique LIFO parenthesis-stack matching.
This statement is deterministic for every binary input, not an INPUT-
mean approximation or a random-color protocol.

The outer source/sink match iff they are active and the intervening
active parenthesis word is balanced with nonnegative prefix balances.
In particular R_0 must be inactive HIGH and L_(n-1) inactive LOW when
n>=2; otherwise the outer source is closed too early or the final sink
closes a later opening. The remaining n-2 cells(L_r,R_r) have four types:

    (HIGH,HIGH): up step,
    (LOW,LOW): down step,
    (HIGH,LOW): level step with an internal matched pair,
    (LOW,HIGH): level step with two inactive symbols.

The condition is precisely a nonnegative balanced Motzkin path of
length n-2 with TWO colors of level step. Its count is C_(n-1), where
C_m=binom(2m,m)/(m+1) is Catalan. One direct proof: these path counts
f_m satisfy f_0=1 and

    f_m=2 f_(m-1)+sum_(r=0)^(m-2)f_r f_(m-2-r),

which is the Catalan recurrence for f_m=C_(m+1). For n=1 the outer
pair succeeds on the unique HIGH/LOW assignment, also C_0=1.
Balanced active counts imply exactly n LOW keys in the2n participants;
thus the counting does not silently vary the required median threshold.

## Exact INPUT probabilities and all-N mean

The n original LOW sites under the median threshold are uniform among
binom(2n,n) subsets. The exact success probability at color d=n-1 is

    P_INPUT(gate i,j swaps)
      =C_(n-1)/binom(2n,n)
      =1/[2(2n-1)] =1/[2(2d+1)].                (1)

Different gates are NOT assumed independent. There are H-d gates of
color d, so linearity on the ONE original uniform input law gives

    E_INPUT W_(Q_up)
      =sum_(d=0)^(H-1)(H-d)/[2(2d+1)]
      =(2H+1)/4 * O_H - H/4,
    O_H=sum_(k=1)^H 1/(2k-1)
       =harmonic_(2H)-harmonic_H/2.              (2)

Consequently

    E_INPUT W_(Q_up)=(H/4)lnH+O(H)
                    =(N/8)lnN+O(N).            (3)

This is a genuine Theta(NlogN) input-average MOVE law for a specified
nonterminal full band. The harmonic factor comes from actual shared
color geometry/Catalan probability, not independent per-rank maxima.
It does not transfer to a different support/order or a preprocessed
entry distribution. Its causal dependence law is explicit and should
be retained if used as a local probabilistic occupation interface.

The complete band's comparisons are, for EVERY input,

    C_(Q_up)=sum_(d=0)^(H-1)(N-(b+d))=H(H+1)/2.  (4)

Thus expected TOTAL is still quadratic. Appending a completion suffix
cannot remove this cost. This does not construct a solution of the
secondary O(NlogN) expected TOTAL problem. Removing or thinning passes
changes the stack/causal matching and cannot inherit(1) for free.

## Paid prefixes and the actual remaining full-band law

For the first M colors,1<=M<=H, all causal histories of those gates are
unchanged by truncation. Thus their EXACT INPUT mean and comparison
count are

    E W_prefix(M)=(2H+1)O_M/4-M/4,
    C_prefix(M)=MH-M(M-1)/2.                     (5)

If the actual remaining colors M,...,H-1 are subsequently executed on
THAT prefix's output, their mean moves are exactly(2) minus(5), averaged
over the ORIGINAL INPUT law. No uniform law on the prefix output is
assumed. In particular a prefix of this order with O(NlogN) comparison
budget can include only M=O(logN) colors. Its expected moves are then
O(NloglogN), while completing the omitted full band still makes
Theta(NlogN) expected moves and pays the quadratic remaining scans.
This is a bound on one specified truncation/completion plan; it does
not exclude a different sparse order or a smaller-gap suffix that
changes the subsequent orbit.

## Contrast with the already proved opposite fixed word

For even N=2H,400 proves for Q_down=(2H-1,...,H), on the SAME original
uniform INPUT distribution,

    E_INPUT W_(Q_down)=H(H+5)/12=Theta(N^2).

Both orders have the same retained gap support, same output IMAGE and
same deterministic comparison count, but their actual pushforward laws
and move means differ in order: quadratic versus NlogN. The output
images are not uniform distributions and cannot replace either actual
law. The short-to-long result here is not the earlier fixed-input/
random-WORD mean399 or412; its quantifiers are explicitly different.

## Independent verification

The new standalone audit compares binary diagonal matching with a
separately implemented parenthesis stack on87380 complete binary
inputs, counts17576 median-threshold configurations, and checks the
eight complete Catalan gate counts. Literal ordinary insertion on46232
original input permutations checks438200 causal gates,123052 swapped
local median pairs,30 gate probability identities and7 exact means.
Another31380 larger numeric gate histories,1000 rational sum identities
and100 two-color Motzkin recurrences agree. Frozen earlier verifier
drivers are not imported, run or modified. The all-size theorem follows
from causal closure, deterministic stack equivalence and the Catalan
recurrence, not extrapolation from these finite checks.

Main all-schedule worst-case matching remains OPEN, as does secondary
uniform-INPUT expected TOTAL. This result supplies an exact nontrivial
input-average occupation kernel for further support/history research,
with its quadratic scan boundary intact. New proof not Lean-verified.
