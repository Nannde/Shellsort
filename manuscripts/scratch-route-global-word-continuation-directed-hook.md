# Directed hook ratio on the genuine q,q+1 entry class

Mutable positive research note, 2026-10-17. Nothing here registers a new
asymptotic bound. The fixed reflected-Gray word remains an unproved
candidate. The lemma below provides an exact directed potential on the
whole ordinary rank graph, with no scan/comparison credit.

Let m=q+1. Describe a binary LOW ideal, already fixed by gaps m and m-1,
by its m-chain counts a_0,...,a_(m-1), extending a_(r+m)=a_r-1. Put

    z_r=1+a_(r+1)-a_r.

Gap m-1 sortedness gives z_r>=0, and sum z_r=m-1. Consequently the
cyclic word (z_r-1) has sum -1. Starting immediately after its first
prefix minimum gives a plane rooted tree with vertices in cyclic
preorder and outdegrees z_r. Write s_v for its subtree sizes and

    Hook(T)=product_v s_v,  H(T)=ln Hook(T).

The construction is insensitive to a common physical translation. In
particular adding a LOW at physical zero and translating all old LOWs
by one changes m-chain counts to

    a'_0=a_(m-1)+1,  a'_r=a_(r-1) (r>0),

and rotates z one place. Thus the unlabelled rooted tree and Hook are
well-defined under the normalizations of an ordinary rank path.

## Exact splice for one rank edge

Adding the next LOW at a legal physical frontier of residue r increments
a_r, hence replaces (z_(r-1),z_r) by (z_(r-1)+1,z_r-1). Legality is
exactly z_r>=1. In the usual preorder convention this detaches the LAST
child subtree C of r. Let

    s=s_r, t=|C|, h=s-t>=1,

and let v be the cyclic preorder predecessor of r. If r is not the
root, put w=parent(r). The h-node remainder rooted at r is attached as
the last child of v; C replaces r in w's child list. When v=w these
operations simply keep the remainder in its old position and place C
immediately after it. If r is the root, C becomes the new root and the
same cyclic operation attaches the old root's h-node remainder to v.

This description follows by reading the two outdegree words: the only
degree changes are -1 at r and +1 at its cyclic predecessor. It also
shows exactly which subtree sizes change. Only r shrinks, from s to h.
The vertices on the ancestor path from v up to but excluding w each
grow by h. In the root case use w=r. Every other subtree retains its
size. Therefore

    Hook(T')/Hook(T) = (h/s) product_(u on that path) (1+h/s_u).

In particular the strict directed estimate is

    H(T')-H(T) >= -ln m.

The module `scratch-route-global-word-continuation-directed-hook.py`
implements this rational identity. Independent finite checks covered all
33097 legal normalized rank edges for q=2,...,9, including rotations
caused by the original q-frame normalization; every ratio agreed
exactly with the direct hook products. These checks validate the frame
and implementation. The splice argument proves the displayed formula.

## Precise missing bridge

For a fixed paid word let f(T,r) be its actual ordinary smaller-endpoint
move count on this rank edge. A sufficient wholeword theorem for the
reflected-Gray half-conductor construction would be

    f(T,r) <= C ln(q+1) + H(T')-H(T)

with an absolute C (a constant rescaling of H is also allowed). Summing
over the SAME ordinary rank path would telescope the hook terms. There
is also an exact finite-endpoint cancellation in the ordinary sorting
problem: the empty LOW set and the full LOW prefix [0,N) each give a
chain tree, up to cyclic rotation. Indeed for N=km+t the m-chain counts
are k+1 on residues r<t and k otherwise, so every z is 1 except one 0.
Thus both endpoints have Hook=m!, and the summed hook contribution is
zero for every N. Original q-frame normalizations only translate this
prefix, which preserves Hook as shown above. A uniform max-marker
O(log q) bound would be stronger but is not required for this route.

The directed estimate alone does NOT prove the missing bridge. A local
left event need not decrease the marked hook ratio, a local right event
need not increase it, and stationary events can change it in either
direction. The actual Gray order must control the combined refunds of
the entire word. In particular, no per-band account may be restarted
without paying for that restart.

The factor h/s has an interval interpretation: h is the forward
preorder distance from r to its last child's root. The growing factors
belong to a laminar family of ancestor intervals containing v. This
gives a concrete object for a possible Gray search/doubling injection;
such an injection has not yet been established.

There is also a finite combinatorial upper envelope. The growing-path
subtree sizes are distinct positive integers, each at most m-h: those
subtrees exclude the h-node remainder before the splice. Consequently

    Hook(T')/Hook(T)
       <= (h/s) product_(k=1)^(m-h) (1+h/k)
        = (h/s) binom(m,h).

Thus -ln m<=Delta H<=ln binom(m,h)<=m ln2. A bound such as
O(log m) for EVERY directed hook increment would be false in general;
the available rank budget really can encode a binomial number of
placements of the h-node remainder. Conversely when h or m-h is
bounded, this increment has only logarithmic size. The same leaf
placement interpretation may be useful for bounding the fibers of a
Gray-word subset-sum encoding, but supplies no such encoding by itself.
