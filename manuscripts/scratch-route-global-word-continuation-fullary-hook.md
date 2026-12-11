# Directed internal-hook potential in every true local helix frame

2026-10-17, unregistered positive structural result. This generalizes the
directed splice to the actual recursive entry<d,bd+1>. It does not prove
a local-phase fee inequality or a wholeword move bound.

Use d-chain LOW counts a and chips

    z_0=b+1+a_(d-1)-a_0,
    z_r=b+a_(r-1)-a_r (r>0).

They are nonnegative with massbd+1. Encode each runner r by one internal
token of step+b followed by z_r leaf tokens of step-1. Total step is-1.
The cycle-lemma root gives a full ordered(b+1)-ary tree with d internal
nodes andbd+1 leaves. Define s_v to be the number of INTERNAL nodes in
v's subtree (zero for a leaf), and

    Hook_b(T)=product_(v internal) s_v.

Its associated heap-labelling count is d!/Hook_b(T). The leaves are
structural slots; including their full subtree vertex counts would
define a different potential.

A genuine rank edge a_r++ moves one chip from r to r+1 modulo d.
Equivalently it moves the last leaf L preceding the next internal
vertexv=r+1 across v: the local preorder steps-1,+b become+b,-1.
The added leaf becomes v's first child. To keep its fixed arity, v's
old last child subtree C detaches and replaces v at its old parent u.
The remainder rooted at v attaches in L's old position. In the cyclic
root case C becomes the new root. Leaf labels are irrelevant, so
placing L first or last among the consecutive first leaves describes
the same outdegree word.

Put s=s_v, t=s_C and h=s-t>=1. Only v's internal subtree count shrinks,
froms toh. Internal ancestors from L's old parent up to but excluding
u each grow byh. In the root case useu=v. All other internal subtree
counts stay fixed. Consequently

    Hook_b(T')/Hook_b(T)
       =(h/s) product_(that ancestor path) (1+h/s_w),
    ln Hook_b(T')-ln Hook_b(T)>=-ln d.

The loss bound is independent of the helix parameter b. This is the
correct local potential object when actual physical parity restriction
changes(d,b) to(d/2,2b); one need not pretend the child holdsd/2+1.

Common physical translation plus a new LOW at zero rotates the chips:
a'_0=a_(d-1)+1,a'_r=a_(r-1). Thus the rooted unlabelled fullary tree and
its internal Hook are invariant under the rank-graph normalizations.
An empty LOW set or a finite full LOW prefix has chips allb except one
b+1. Its fullary tree has its d internal nodes on one chain, so both
ordinary endpoints have Hook_b=d!. Therefore a valid rank-edge dual in
this frame would telescope with exact finite endpoints.

The pure implementation `scratch-route-global-word-continuation-fullary-hook.py`
independently enumerates compositions in several(d,b) ranges. All6415
legal rank-edge ratios matched exact rational hook products, including
cyclic root changes and cases with a last-child leaf. The splice proof
above is the all-parameter argument; the finite checks validate it.

What remains is a word-dependent fee domination. In particular the
earlier same-original-plane-frame phase drift can grow byTheta(d);
changing to this correct local helix tree does not by itself establish
a favorable drift sign. Actual odd-phase action and the transition
between parent and child hook frames must still be jointly paid.
