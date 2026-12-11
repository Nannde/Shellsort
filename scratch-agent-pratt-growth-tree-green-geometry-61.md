# Exact final Green geometry from chronological predecessor trees

2026-10-11. New standalone analytic note and verifier. Frozen registered
notes and scripts unchanged. This gives a closed combinatorial recurrence
for the final Green wire slots used in the stock and terminal-gate analyses;
it does not assert a stock-tail upper.

## Two different trees must be kept separate

A recursive node N has subtractive ideal T in the semigroup S_{>c}, offset
a, and physical positions a-t. Its ordered **rank tree** has anchor 0, then
consecutive child groups T at birth g in descending g order, recursively.

There is also a chronological **predecessor tree** on the vertices t in T:

\[
 \operatorname{parent}(t)=t-H(t)\quad(t>0).         \tag{1}
\]

Subtractive closure puts the parent in T. Canonical Pratt birth removes a
single H(t) coin, with the remainder in S_{>H(t)}; hence a nonzero parent
has strictly larger birth coin than t. This is a rooted tree at 0: parents
strictly reduce t and all vertices eventually reach 0.

Order each vertex's children by descending birth coin. Birth coins of
siblings are distinct, because parent p and coin g determine t=p+g. The
node's own Green gates are exactly the predecessor-tree edges, processed
chronologically by descending H(t). Each parent edge occurs before every
edge farther down that child's predecessor subtree. Edges at the same
birth coin form a disjoint matching.

## The postorder-cycle lemma

For any finite rooted tree whose edges are processed parent-before-child,
with siblings in a fixed chronological order, compose the endpoint
transpositions in that order. The resulting token-position permutation is
the single cycle with cyclic word

\[
 [0,\ \operatorname{postorder}(U_1),\ldots,
             \operatorname{postorder}(U_k)],        \tag{2}
\]

where U_1,...,U_k are the root's child subtrees in chronological order and
postorder lists each child's descendants before that child. A singleton
root gives its identity cycle.

Proof: operations in different child subtrees have disjoint endpoints and
commute, so the chronological word can be regrouped as one root-child
transposition followed by that child's full subtree word, for each child.
Inductively that subtree word is a cycle beginning at its root. Performing
the root-child transposition inserts its descendants-before-root word
immediately before the outer root in the current cycle. Successively
inserting the chronological child words gives (2). Equivalently, a leaf
edge inserts that leaf immediately before its parent in the current cycle;
recursing yields the stated postorder. This proof tracks the actual
token-to-position permutation, rather than its inverse.

For the predecessor tree (1), denote the successor map of (2) by phi_T.
Applying only node N's own Green gates sends a token initially at local
coordinate t to coordinate phi_T(t).

## Child-first conjugation and the exact final-slot recurrence

The global fixed Green schedule interleaves node and descendant gates.
Nevertheless all descendant Green gates can be moved before all of the
node's own Green gates without changing the final permutation.

For a child born at g, its Green gates have gaps q>g. They operate on that
future child's prescribed support g+T_g. Every parent gate earlier than
this child birth touches only current and old groups, and is disjoint from
that still-future support. Such parent gates commute with the child gates.
Parent gates at g or smaller already occur after the child's Green prefix.
Thus move the entire child's word to the front by disjoint commutations.
Repeat across children and recursively. This uses future-child support
protection, not protection of retired children.

Let F_N(r) be the final local t-coordinate of original rank r after the
Green-only schedule internal to N, including all its descendants. Then

\[
 \boxed{
 F_N(\operatorname{anchor}_N)=\phi_T(0),\qquad
 F_N(r)=\phi_T\bigl(g+F_{N_g}(r)\bigr)
        \quad(r\text{ in birth child }g).
 }                                                  \tag{3}
\]

All child coordinates g+T_g together with 0 partition T, so (3) is a
permutation onto T. At the complete-band root with offset M_h,

\[
 \boxed{f(r)=M_h-F_{\rm root}(r).}                 \tag{4}
\]

Equations (1)--(4) give the final Green slots solely through predecessor
tree postorders and the original recursive rank hierarchy. They do not
simulate extra swaps or assume their old-token identities.

## Agreement with the canonical-face circuit

The retree agent independently identified the complementary face-toggle
description; its equality with (3) is audited here. Canonical coin words
are strictly increasing, each coin occurs once, and their coin sets form
a downward-closed complex: deleting any canonical coin leaves the canonical
word of the remaining sum. Otherwise a larger-birth representation of the
remaining suffix, with the deleted legal coin restored, contradicts the
original suffix's birth. Iterating proves closure under every subset.

For a node with cutoff c, its local faces use coins >c. A rank in child g
has full local face {g} union a face of T_g, whose coins all exceed g. The
ancestor path contributes smaller coins. Thus original rank addresses are
the chronological recursive ordering of full canonical faces.

Every node's own Green edge at q deletes the **first local coin** q while
preserving its larger suffix. Across all ancestor prefixes the union of
these edges is exactly every full face-coordinate edge F <-> F minus {q}.
Different local cutoffs simply separate the prefix that has already been
stripped from the larger local face. There is no mismatch between the
global face circuit and recursive node words.

Sweep the coin coordinates in descending order. A token with q initially
present cannot acquire q earlier, and its larger-coordinate toggles preserve
that q membership. At the q sweep downward closure provides its deletion
edge, so the token moves physically right by q. If q is initially absent,
the q sweep can either add it, moving physically left, or leave it absent.
That coordinate is never visited again. Therefore each wire's right steps
are exactly its initial face and its left steps are exactly its final face;
the two faces are disjoint.

The final circuit permutation is the same Green schedule as (3), so its
final face sums are F_root(r). In particular

\[
 \sum_r\#\{\text{left Green steps of wire }r\}=C_h,
 \qquad
 \sum_r\sum\{\text{left-step coin values}\}
              =\frac{h(M_h-h)}2.                  \tag{5}
\]

These identities concern fixed Green wires, not actual token left-step
counts after extra routing. They provide a finite directional resource;
a reuse bound for the contact or backward-gate sources is still needed.

## Structural obstruction to a naive tree-boundary charge

Original birth-child rank intervals are not generally predecessor-tree
subtrees. Already at h=4 the root ideal is T={0,6,9,15}. Its H=9 birth group
is {9}, but the predecessor subtree at 9 is {9,15}, because parent(15)=9.
The H=6 birth group is {6,15}, crossing two root-child predecessor branches.

Thus a positive component-contact loss cannot be assigned to a single
predecessor subtree merely from its original rank LCA. The two hierarchies
are different even in the smallest nontrivial example. A valid coarea proof
must control their interaction through the composition (3), or use the face
toggle geometry. Treating birth groups as growth-tree subtrees is false.

## Verification and scope

`verify_agent_pratt_growth_tree_green_geometry_61.py` checks each local
postorder cycle against direct chronological composition of that node's
own gates, then checks the recursive final map against the original global
Green schedule. Independently it reconstructs canonical faces, checks
downward closure, equality of all global face-coordinate matchings with
node gates, disjoint initial/final faces, and both step budgets in (5).

All 26 complete inputs passed: every smooth 1<h<146, plus 243,512,729,1024.
The audit checked 3,500 local cycles with 15,004 local token occurrences,
454 global face matchings, and 3,500 wire face trajectories. The explicit
h=4 subtree counter is also asserted.

This is an exact link from final-slot geometry to canonical coin trees.
It does not bound the actual contact uptake or conservative DSU stock gap
by O(C_h), nor prove that the gap exceeds C_h along an infinite family.
