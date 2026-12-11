# One common gap set for all orders of the static odd windows

2026-10-17, unregistered positive structural lemma. This removes
unnecessary semigroup randomness from the static-window word law. It
does not replace the missing actual fee or risk theorem.

At node(d,R), d a power of two andR=bd+1, complete the even child and
putK=max(Cchild,R). Every newly introduced static-window gap anywhere
in that subtree is at leastR in its own coordinate. Consequently the
parent's phase-entry semigroup has multiplicity exactlyd: its generators
are initiald,R and scaled child acquisitions, all at leastd. Let

    A={oddg in[K,K+d):g is a hole at phase entry}.

Everyg inA is genuinely fundamental at phase entry, because2g is even
and>=2Cchild, while3g is odd and>=2Cchild+R. These orders are genuine
earlier acquisitions, not free threshold assumptions.

For distinctg,h inA withh<g, their positive differenceg-h is even and
less thand, so is not in the entry semigroup. Also ANY sum of at least
two members ofA is already held at phase entry: two terms give a held
even>=2Cchild; three terms give a heldodd>=2Cchild+R; every longer sum
partitions into two- and three-term groups.

Therefore adjoining any subsetB ofA produces exactly

    S_B=S_entry union union_(h inB)(h+S_entry).

Ifg inA\B, it cannot belong toh+S_entry for anotherh: a positive
difference would be belowd, and a nonpositive difference cannot furnish
a positive-semigroup representation. Hence every still-unvisitedg inA
remains a genuine hole until its own turn. Gaps outsideA were already
held and are inert in every order.

Thus every permutation of the static odd window executes precisely the
SAME noninert gap setA and reaches the SAME output numerical semigroup.
Inducting over the real even-child recursion shows that all orientation
variants and random recursive odd-priority variants have one common
GLOBAL gap set, identical conductor, and identical pass count. Only
their actual ordinary histories and successful-move fees depend on order.

In particular the random-trie construction can be compiled as an
input-independent law on a fixed set, without a hidden adaptive change
of candidate gaps. Its conditional fee filtration must still retain
the actual evolving numeric values, but need not reoptimize semigroup
postconditions after random outcomes. The rich child entry remains
available in full for any subsequent occupied-time/record argument.
