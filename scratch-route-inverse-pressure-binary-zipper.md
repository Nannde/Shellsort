# Actual rank splices as binary zippers, with weighted capacities

2026-10-18. This is an exact representation of the real retained-state
rank cover, not a wholeword access lemma. It continues the forest Hook
route and does not change the ordinary ALL-input or comparison boundary.

## Fixed-root binary representation

For a plane tree, delete its root and encode each remaining vertex by

    binary left child = previous plane sibling,
    binary right child = last plane child.

The binary root is the last plane child of the deleted root. Binary
inorder is exactly plane preorder with the plane root omitted, so this
is a genuine binary search tree on that fixed ordered vertex set.

Take a legal rank cover at a NONROOT plane vertex r, and let C be its
last child. In this BST, C is the right child of r. The actual plane
splice is exactly the following binary rotation burst:

1. Left-rotate at r, promoting C.
2. While r has a binary left child, right-rotate at r.

The second step moves r down the right spine of its OLD binary left
subtree. That subtree represents the previous plane sibling and its
descendants. Its rightmost vertex is the plane-preorder predecessor v
of r. Thus r ends immediately after v; its retained plane children stay
attached, and C replaces r in the old plane sibling list, as required.

If L is the old growing-ancestor-path length in the exact Hook formula,
the burst uses exactly 1+L binary rotations. This is a zipper or
erase-and-reinsert operation. It is a single rotation only when the old
binary left subtree is empty. In particular, identifying every actual
rank cover with one ordinary splay rotation would be incorrect.

The fixed-root statement deliberately excludes a cover at the sole plane
root: that cover changes the cyclic cut and hence the BST's omitted
vertex. Forests can use a virtual plane root, but a cover crossing the
selected cyclic cut must still carry its actual cut change. It cannot
silently use a fixed-key-set BST access lemma.

## Arbitrary fixed positive vertex weights

Give every actual plane vertex a fixed positive weight w_v, and let
M_v be its subtree weight. For the same real splice put

    h = M_r - M_C.

Exactly the same changed-subtree argument as for the unweighted Hook
gives, INCLUDING root-changing and multi-root cases,

    weightedHook(after)/weightedHook(before)
       = (h/M_r) product_(u on growing path)(1+h/M_u),
    weightedHook = product_v M_v.

Consequently the directed loss is at most log(W/w_min), where W is total
weight. This is a true capacity formula, not a choice of a fresh weight
system for each independently optimized event. Any amortization must
specify one legal weight assignment and pay actual weight transport or
endpoint differences. Fixed nonuniform physical-residue weights do not
automatically retain the unweighted physical-translation invariance.

There is also an exact linear limiting capacity. Let

    D(T) = sum_v (subtree_size(v)-1) = total plane depth.

For the real splice, with unweighted h=s_r-|C| and growing-path length L,

    D(after)-D(before) = h L - |C|.

It is the large-single-heavy-vertex limit of weighted Hook, summed over
the possible heavy vertices: a heavy vertex contributes one log-weight
for every ancestor containing it. Thus the weighted family includes the
whole actual ancestor-incidence record, rather than only logarithmic
subtree sizes. The identity exposes the residual term |C| honestly; it
does not prove that this term can be paid once across the Gray word.

## Positive research obligation

The binary form makes a concrete access-lemma target possible: the true
Gray background evolution and named marker transport would need to
organize these rotation bursts into a shared bounded sequence of
accesses, with the root-cut changes and retained child masses included.
The current formula by itself does not identify that sequence, and the
number of rotations in one burst is not the marker fee. No splay
complexity theorem is being applied without that missing correspondence.

The separate fresh checker exhausts cyclic chip words for sizes3,...,9,
compares every NONROOT splice with explicit binary rotations, and checks
the weighted ratio also at root covers. It validates the indexing; the
subtree and sibling arguments above establish the general identities.

## Rotation-averaged nonuniform weights have legal ordinary endpoints

The loss of physical-translation invariance for one fixed nonuniform
weight pattern has an exact remedy without restarting a bank. Fix ONE
positive cyclic preorder weight pattern w of length m. Average the
logarithmic weighted Hook over all m cyclic rotations of that pattern.
Physical translation only permutes the rotations, so this average is
translation invariant on the genuine retained-state graph.

Every plane subtree is a contiguous cyclic preorder interval. Therefore
the average has the explicit unlabelled shape form

    H_wavg(T)=sum_v F_w(s_v),
    F_w(l)=(1/m) sum_(s=0)^(m-1)
                    log(sum_(j=0)^(l-1) w_((s+j) mod m)).

Its exact real-splice increment is consequently

    Delta H_wavg = F_w(h)-F_w(s_r)
          + sum_(u on growing path)[F_w(s_u+h)-F_w(s_u)].

F_w is increasing. On one complete ordinary numerical rank path at ONE
fixed checkpoint, the initial and final forest shapes agree, so these
increments sum to zero. Thus the sum of the nonnegative growing terms
equals the sum of the nonnegative shrinking terms, bounded by

    N [log(sum w)-log(min w)].

This is one honest ordinary N-rank capacity, independent of the number
of actual swaps. Repeating it independently at every checkpoint still
requires its repeated price and is not authorized by the identity.

For the single-tree case take one weight M and m-1 weights1. As M grows,
F_w(l)/log M tends to l/m. The normalized averaged weighted Hook tends
to (sum_v s_v)/m, and its splice identity becomes

    Delta(sum subtree sizes)/m=(h*path_length-|C|)/m.

Thus the normalized total-depth field is a precise limiting member of
the legal weighted family, with a once-only N-sized growing capacity.
These capacities provide concrete weights for an actual access record;
the record connecting Gray fees to them remains to be constructed.
