# Direct-fold cost as an exact interaction count of the real matching helpers

2026-10-27. A same-history expansion of the actual nonmatching direct
row fee, intended to expose cross-node payment. It reuses the classical
inverted-transposition identity and exact macro endpoints; neither is
claimed new. It is not yet a small whole-row fee theorem.

## PE1. One actual helper on a genuinely two-sorted macro state

Let the actual ordinary entry hold 2g. Let z=kg where k is odd, and
suppose its complete ordinary z-pass is genuinely matching (for example
its true 2z and 3z parents are held). Its actual entry inversion edges
are (i,i+z), with values A_i>B_i. These edges are disjoint and are the
real complete-insertion successes. They execute in increasing i.

Within each g-runner define X to be the number of pairs of real success
starts i<j satisfying

    0<j-i<z,
    j-i in 2g Z,
    B_j<A_i.                                           (PE1)

The retained 2g order automatically gives B_i<B_j and A_i<A_j for
such same-parity starts. Thus the last condition is precisely the
proper value-interval crossing B_i<B_j<A_i<A_j, in addition to the
physical crossing i<j<i+z<j+z.

Then the exact actual whole-pass identity is

    Inv_g(before)-Inv_g(after)=W_z+2X.                 (PE2)

Inv_g is the total ordinary inversion count in the g-runners. This
expansion uses a pair of real success events, rather than assigning
the full entry quadratic stock independently to each direct macro.

## PE2. Proof with the literal microevent states

At complete-pass entry, an odd-g-distance inverted edge A_i>B_i has
NO intermediate g-grid key C with B_i<C<A_i. An intermediate site of
the left endpoint's parity is larger than A_i by true 2g-order; an
intermediate site of the right endpoint's parity is smaller than B_i.

Consider the literal microexchange at start j. All previously executed
edges have smaller start i. Their left sites are outside j's physical
interval. An earlier right endpoint i+z is inside it exactly when
j-z<i<j. If the two starts have opposite g-parity, entry 2g-order gives
A_i>B_i>A_j>B_j, so its imported high key A_i lies above A_j and
does not contribute an interior cancellation. If the starts have the
same parity, A_i<A_j and B_i<B_j; its imported high key contributes
exactly when B_j<A_i, which is PE1. Every other intermediate g-grid
key is unchanged and still outside (B_j,A_j).

Thus the actual number of g-grid interior points at j's microexchange
is exactly the number of prior events paired with j in PE1. Matching
ensures each imported high key stays at its actual right endpoint until
j; no endpoint is reused. The classical inverted-transposition formula
therefore gives a drop 1+2 times that count. Sum the real events to
obtain PE2. No entry rectangle is silently substituted for a microevent
rectangle; the imported keys are counted explicitly.

## PE3. Exact expansion of a complete paid macro and a strict row

Suppose macro g has true 2g and 3^a g parents and executes its real
ternary kernel 3^(a-1)g,...,g. Every helper is matching and every full
helper preserves 2g. Its endpoint equals the direct F_g on its actual
entry, so its true direct-pass move cost satisfies the equality

    W_direct(g)=sum_(real helpers z) [W_z+2X_(g,z)].    (PE3)

All X's are evaluated on the compiled macro's own single trajectory,
with its true g-grid, not a separately optimized helper input. Summing
PE3 over chronological macros of an OP/SF direct row uses the same
macro endpoints, so it gives its exact direct-row cost on ONE original
input. The fact that complete macros have different g-runners is kept
in X's first coordinate; they are not treated as the same inversion bank.

For each helper a right edge has at most (k-1)/2 eligible same-parity
left starts. Consequently X_(g,z)<=(k-1)W_z/2, and PE2 recovers
Inv_g drop<=k W_z. Using that crude bound alone returns the independent
degree/cap price and supplies no saving.

The sharper question is to pay the actual event-pair X counts JOINTLY
across the strict row (or choose actual kernels where those pairs can
be expensive). Generic bounded-degree packet entropy still permits
the same large packet to merge with another large packet repeatedly;
the old SF/OP coefficient orders must enter any stronger bound.
PE3 does not itself establish n(h+B^c), nB sqrt(h), or nB log B.

## PE4. Comparisons, scans and the constructive gate

If every macro is actually direct, its scans are the true
sum_g(n-g)_+ and its comparisons are at most direct W plus those
scans. The helper trajectory in PE3 is an ANALYSIS of that direct move
cost; its own scan bill is not substituted for the direct word's scans.
If a macro is actually compiled, it pays its own real helpers instead.
The macro endpoint identity permits a fixed input-independent mixture,
but each selected implementation keeps its own complete fee.

An actual row bound W_row<=C n(h+B^c), for a fixed c>0, would suffice
with B a suitable fixed power of h and J=Theta(h/log h), just as the
earlier sharper nB log B gate would. No such joint X-pair budget has
been proved here. This representation is retained to pursue that budget,
not promoted to a finished global rate.
