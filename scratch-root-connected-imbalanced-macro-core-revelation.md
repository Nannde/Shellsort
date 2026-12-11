# Even highly connected imbalanced macro pools can hide logarithmic rank recourse

2026-10-15. Root alone. Returns to the still-open general full-support
random-WORD macro gate. Extends394's warning about global imbalance:
removing initially isolated vertices and even requiring growing vertex
connectivity does NOT repair the proposed rankwise bound. Uses393's
proved complete-edge marked mean and392's first GLOBAL active-color
law. No priority claim for connectivity or conditioning tools. Not
Lean-verified. No whole-input superlinear mean or final lower claimed.

## One ordinary input under ALL legal macro colors

Let m>=2, J>=2m^2+2, H=J+m, N=2H. Execute ALL complete standard gaps
H+d,0<=d<H, once in a uniformly random fixed word. There is no random
INPUT here and no sparse-support omission. A threshold/marker code
uses LOW0, marked rank1, HIGH2. Set

    core left sources: 0,...,m-1, with marker at0,
    extra left sources: m^2+1,...,J,
    core right sinks: m,2m,...,m^2,
    bridge right sinks: J,J+1,...,J+m-1.

All other left slots are LOW and all other right slots HIGH. Every
listed source is HIGH except the marker. A source/sink gate exists
exactly when its left coordinate<=its right coordinate. Assign ranks
0,...,a-1 to all LOW slots in physical order, rank a to the marker,
and the remaining ranks to HIGH slots in physical order. This gives
an ordinary permutation of0,...,2H-1 with a=m^2+2m. Its genuine marked
route is exactly the ternary route by threshold commutation. Numeric
LOW/LOW or HIGH/HIGH exchanges remain allowed; they are not falsely
declared zero total cost, and cannot change this marker's route.

## The initial active graph is m-vertex-connected, not a padded disjoint core

In the lower adjacent threshold the active graph has

    P=J-m^2+m source vertices, Q=2m sink vertices.

The core is K_(m,m); every source connects to EVERY bridge sink;
extra sources have no edge to a core sink, since their coordinates
exceed m^2. Thus the graph is ONE connected component, has minimum
degree m, and has vertex connectivity EXACTLY m. Removing fewer than
m vertices leaves a core source and a bridge sink, which link every
remaining core sink/extra source. Removing all m bridge sinks disconnects
the extra sources. A matching saturates all2m sinks: match the core
to its m sinks and m distinct extras to the bridge sinks. Thus its
maximum matching size is Q, with source deficiency P-Q=J-m^2-m.

There are NO initially isolated active sources/sinks to discard.
The marker belongs to this highly connected component. The upper
adjacent threshold deletes the marker source; both matching protocols
retain all the same actual background gates during the argument.

## A real first background batch reveals a balanced complete core

The currently active color set in the UNION of the two adjacent
threshold processes is exactly the disjoint union

    C=[0,J+m-m^2-2] union [J-m+1,J+m-1],
    |C|=J-m^2+3m-2.

Core gates have every color1,...,m^2 exactly once, since their colors
are mj-i,0<=i<m,1<=j<=m. Extra-source/bridge-sink gates generate the
first color interval. Core-source/bridge-sink gates generate the second.
392's law gives a uniform FIRST GLOBAL ACTIVE color in C, even though
the full actual word also executes and pays its inert colors.

Call a first active color good when

    m^2+1<=d<=J-m^2-1.

For EVERY good d, each bridge sink j=J,...,J+m-1 is matched to the
distinct extra source i=j-d in[m^2+1,J]. The color contains no active
core gate (all core colors<=m^2) or core/bridge gate. Thus this ONE
actual background batch matches ALL m bridge sinks and leaves the
entire marked core unchanged. Its threshold swaps are present in
BOTH adjacent protocols; no background is frozen or removed for free.

Afterwards all unmatched extra sources are genuinely isolated from
the remaining LOW sinks. They stay inert for the marker forever.
The remaining actual ternary process is EXACTLY K_(m,m) on the core
with its m^2 distinct colors. None of these core colors has been
processed, because the first active color was good. Conditional on
the good event, their relative future order is uniform. Inactive
colors may still run but cannot modify the ternary core.

Consequently the exact conditional larger-endpoint marker mean is
393's complete-edge value(1+harmonic_m)/2. The event probability and
resulting unconditional bound are

    p_good=(J-2m^2-1)/(J-m^2+3m-2),
    E_WORD alpha_marker >= p_good*(1+harmonic_m)/2. (1)

The lower uses only nonnegativity on the complementary event. The
ENTIRE conditional core route law is the complete random-edge law,
not just an equality of cardinalities or an independently worst rank.

## A growing connected-pool obstruction

Choose J=m^4. Then H=m^4+m,

    P=m^4-m^2+m, Q=2m, connectivity=m,
    p_good=1-O(m^-2),
    E alpha_marker >=(1/2-o(1))*ln m
                         =Omega(log H).           (2)

The initial component's source/sink imbalance is Theta(H), despite
growing minimum degree and vertex connectivity. In particular ANY
proposed uniform rankwise bound of the form

 E alpha <= C*[1+ln(1+min(P,Q)/(|P-Q|+1))]         (3)

fails for every fixed C. The right side stays bounded while(2)
diverges. Also min(P,Q)/connectivity=2 stays fixed, so replacing the
imbalance feature by that simple connectivity normalization does not
give a constant rankwise bound either.

The complete random-EDGE formula A(P,Q)393/395 tends to0 for these
P>>Q: its p>q branch is at most
[Q/(P-Q)+(Q+1)/P]/2=O(m^-3). Even a fixed multiple of1+A(P,Q)
cannot upper-bound the chain/COLOR marker mean after initially deleting
all isolated vertices. The one connected component and growing
connectivity do not make the complete-graph premise true.

This does NOT exclude arbitrary state functions depending on P,Q or
full graph geometry, nor a joint whole-input O(H) potential. A constant
per-rank bound was already false393; the new conclusion is that this
specific attempt to recover it by INITIAL active-component imbalance/
connectivity still fails. The event explicitly identifies what it misses:
real background matching can consume an entire vertex cut in one
color, exposing a balanced core without having charged the marker.

## Whole-input and probability-law boundaries

All initial words use FULL support of H legal gap colors. The marker
is fixed in one genuine ordinary input; no future state or source is
chosen adaptively. Its Omega(logH) credit cannot be summed across
different independently attaining ranks as a whole-input lower394.
This argument prices one marked rank and its ternary core. Numerical
same-class exchanges outside that projection remain allowed and have
not been jointly priced here; it establishes no E_WORD W=Omega(HlogH).
The general full-support macro E_WORD W=O(H) gate remains OPEN.

The current word probabilities are NOT the secondary uniform-INPUT
law. The full band's deterministic comparisons remain H(H+1)/2, so
even a positive linear WORD move budget would still require sparse
word selection, scans and cross-band history to solve the main goal.
No final asymptotic bound or derandomization is asserted.

## Research implication

The new standalone audit independently enumerates362905 complete core
edge words through m=3 and all4750 small vertex cuts of size<m,
checks10 source graphs/explicit sink-saturating matchings,359 actual
good batches/71 ordinary numeric threshold outputs,240 FULL-support
numeric conditional route histories and192 complete small conditional
core-order representatives. It also checks999 growing parameter
probability/imbalance bounds and an honest explicit source-size limit.
All pass. The all-m theorem follows from the explicit graph, its real
first background batch and393's proved complete-edge law, not from
sampled word means. No frozen earlier verifier is run or modified.

A prospective rank/deficiency potential must resolve the possibility
of ACTUAL future core exposure, rather than declare a connected and
imbalanced current pool cheap. It must keep the real background batch
that removes the separator and the shared-color correlations. The
conditional core law gives an explicit test case for the inherited
credit transport433 and missing-edge export/batch rebate397 interfaces;
it is not a proof that all their resulting debts are small.
Uniform growing whole-tail signed occupation, all divisor atoms,
endpoint Green/Carleson packing, paid initial prefixes and all-N
comparison stitching remain unresolved. Goal ACTIVE, main/secondary
OPEN. New result not Lean-verified.
