# A parent-sharing ternary-wrap stage construction

2026-10-19. New constructive model after the short-tube reduction.
This records an actual fixed-word architecture and its retained-order
identities. Its ordinary shared fee is open; no improved final order
is inferred from an invariant or from one-pass bounds.

## TW1. Descend a held expander by one dyadic scale

Let K be a power of two. Suppose K and a collection A of actual old
gaps in [2K,4K) are held at a complete checkpoint. For each a in A
there is exactly one integer g in [K,2K) satisfying

    3g == a (mod K).                                TW1

The inverse exists since gcd(3,K)=1. As 3g-a lies in (-K,4K), its
being a multiple of K implies

    3g=a+mK,                 m in {0,1,2,3}.        TW2

In particular m is nonnegative: no subtraction of held orders is
used. Therefore every such 3g is ALREADY genuinely held. All its
positive multiples 3*2^j*g are held as well.

To acquire g, execute its not-yet-held power-of-two multiples in
decreasing order, ending at g. Before each actual c=2^j g pass,
both 2c and 3c are held. Its actual successes therefore form a
matching. The block consists entirely of multiples of g, so it
outputs exactly the ordinary g-sort of its actual entry, and its
total successful shifts do not exceed the direct g-pass count.
All monotone numeric-span tail costs have the same domination,
by ST6 in the short-tube note.

The input-independent word first acquires the dyadic K anchor,
then acquires these g values in a fixed order, removes duplicate
requests or leaves them as inert passes, and continues to K/2.
Gap 1 is eventually acquired, hence the complete word sorts every
ordinary input. All acquisition and parent costs are part of this
same actual history.

## TW2. The directed Fourier checkpoint survives the wrap

If the old residues a modulo 2K have empirical Fourier bias at
most rho<1, their projections modulo K have the same bound: the
nontrivial K-characters are a subset of the old 2K-characters.
Multiplication by 3^{-1} permutes these nontrivial characters, so
the multiset of new residues g modulo K has bias at most rho.

Thus this operation inherits the directed-expander height bound
of DE2--4 without independently buying an unrelated new support.
The dyadic anchor is held and the selected positive gaps are in
[K,2K), exactly as required for that height argument. At the next
stage the retained new gaps supply the old collection for TW1.

This Fourier assertion concerns a multiset. Colliding residues
give repeated, inert actual gap requests, and keeping multiplicity
in a spectral certificate is legitimate. If the number of retained
lineages is to decrease with K, one must choose a genuinely
small-bias submultiset from the inherited empirical measure;
discarding arbitrary members is not justified by TW2. A single
initial O(log N) lineage collection already gives the elementary
whole baseline O(N log^2 N), using O(N) per main acquisition.
It gives no gain merely by changing the labels of that baseline.

## TW3. The nontrivial shared obligation

Writing one lineage as a_(2K) -> a_K gives

    3 a_K = a_(2K) + m_K K,       0<=m_K<=3.        TW3

The same actual old gap is a positive parent for a later gap,
with only a dyadic wrap correction. Unlike DE8's independently
selected mixers, these generators deliberately have short
cross-scale relations. Relation-free repeat-pair or cache lemmas
cannot be applied to them unchanged.

Conversely, each actual main call now has only a one-dimensional
power-of-two parent tube; its 3-parents are free retained orders.
At common main-call boundaries it preserves the original gap-sort
output, and the directed checkpoint still supplies the ordinary
Q and displacement tail at each dyadic scale. The potential gain
would have to pay several lineages or stages jointly, retaining
their shared TW3 digits and the actual numeric rank populations.
Bounding every main call by O(N), or its short parent tube by its
number of phases, recovers the old squared logarithm and is not
a solution of that obligation.

No ordinary worst-case asymptotic improvement is claimed here.
The purpose is to specify a different executable support with
shared parent ancestry, rather than search again among pure
2,3-smooth reorders, which the actual Apéry obstruction excludes.
