# Canonical dyadic rank×residue coverage for actual moves

SCOPE CORRECTION: this is an event label, not a closed §480 charging proof.
The selected size s obeys L/4<s<=L/2, not a guaranteed L/2 lower bound.
For a microexchange in a g-pass, gcd(j-i,g)=g identically and does not
encode all divisor atoms. §480 instead uses gcd(q,g) with an actual
retained q, or explicitly retains all chosen d. Merely positive weights
do not cover unit fees: their weighted kernel sum must be >=1.
The canonical subset cannot inherit the nonnegative dissipation of its
containing monotone kernel. Also §334 already has a different LCA
partition with four signed kernels per node. These qualifications
supersede the stronger coverage/flux claims in the exploratory text below.

The positive-kernel incompatibility is recorded in
`scratch-root-oct27-positive-kernel-partition-nogo.md`: a canonical
one-atom partition is necessarily nonmonotone, while §480's flux requires
nonnegative inclusion-monotone interval kernels. Any future use must pay
overlap or carry signed Möbius reprice terms.

The naive signed repair has its own boundary: exact finite zeta inversion
of canonical selection has linear coefficient variation; see
`scratch-root-oct27-canonical-mobius-variation-barrier.md`.

The move-only optimization-domain reduction in
`scratch-root-oct19-all-word-matching-move-reduction.md` applies here:
every fixed legal word has a pointwise no-more-moves parent-ready matching
compiler. Thus this canonical occupation interface may be studied on the
matching representative without losing the unrestricted worst-case move
optimum. The compiler does not preserve comparisons or scans; those remain
separate ledgers below.

2026-10-27. Solo, unregistered, not Lean verified. This is a coverage
interface for §480's weighted rank-interval kernels; it is not an energy
upper bound by itself.

## 1. One canonical rank atom per successful exchange

For a successful exchange of numeric ranks b<a, let I=[b,a] and

    L(I)=a-b+1.

There is a small alignment correction that must not be omitted. If L=1,
take the singleton atom D(I)={b}. If L>=2, choose

    k=floor(log2 L)-1,
    D(I)=[2^k ceil(b/2^k), 2^k ceil(b/2^k)+2^k-1].

Then 2^k<=L/2, so the aligned-grid rounding error is at most 2^k-1
and D(I) is contained in I. The factor-two loss is essential: for example
[1,4] contains no aligned dyadic interval of length four. This corrected
choice is deterministic from original numeric rank labels and does not
inspect the input history or the gap word.

Define the rank kernel f_D([u,v])=1 if D⊆[u,v], 0 otherwise, but charge a
move only to its canonical D(I), not to every dyadic interval it contains.
Every actual successful move receives exactly one rank atom.

This differs from summing all monotone rectangle kernels: the latter can
count one long move at O(a-b) atoms. Canonical assignment is a partition
of actual events, so no hidden logarithmic or interval-length multiplicity
is introduced at the coverage step.

## 2. Add physical residue atoms without changing the assignment

For a move at physical sites i<j, choose the residue atom d=gcd(i-j,
current requested gap) already used by §480. Assign the event to the pair

    (D(I), d).

If a fixed schedule has a finite set of residue scales, this gives an
input-independent rank×residue label for every actual successful move.
The labels are based on original numeric ranks and physical positions;
they are not reselected from a separately optimized stage input.

For each fixed pair (D,d), §480's signed endpoint-flux identity remains
valid for the monotone kernel f_D. The canonical event assignment is an
extra bookkeeping layer: it partitions the left side into exact event
subsets before any weighted telescoping or reprice operation.

Consequently a sufficient deterministic coverage condition for a proposed
mixture of §480 kernels is simply:

    every successful event's canonical (D,d) label has positive weight.

There is no need to require positive weight for every interval containing
the event. This is the precise way to avoid the overcount that blocked
earlier static rank×residue sums.

## 3. Remaining cost obligation

Canonical coverage does not bound the atom inventories. A single atom
(D,d) may receive many events across stages, and changing its weight at a
checkpoint incurs the actual §480 reprice term. The required next theorem
is a joint occupation estimate for these canonical atoms on ONE complete
history, including the first bridge, all divisor atoms, and endpoint
recharges. Independently maximizing each atom or each residue is invalid.

The construction is compatible with arbitrary gap order, repeats and
long insertion chains. It also separates moves from comparisons/scans:
the event partition covers successful moves only; §480's actual records
and scan terms must still be transferred separately.

This note is therefore a valid rank×residue interface improvement, not a
global Shellsort complexity result. Goal remains active.
