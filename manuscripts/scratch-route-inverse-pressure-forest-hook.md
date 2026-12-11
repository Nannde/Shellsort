# A true cyclic plane-forest Hook for every coprime anchor pair d<R

2026-10-18. New all-parameter exact representation and directed potential.
It extends the consecutive-anchor tree to real recursive helix children.
It does NOT yet prove the shared successful-move budget. No registered
file, registration script, or old verifier was changed or executed.

## Arbitrary retained pair as one cyclic forest

Let0<d<R be coprime and let B be ONE finite ordinary LOW ideal retaining
d and R. In the R-chain frame write its counts a_0,...,a_(R-1). For
j set i=(j-d)modR, ell=(i+d)//R, and

    z_j=ell+a_i-a_j.

The held d-order gives z>=0. Since sum ell=d, one has sum z=d. Read
these chips in cyclic preorder with step -d modulo R. Its Lukasiewicz
increments z-1 have sum -k, where k=R-d>=1. It is a cyclic plane forest
with exactly k roots, on R vertices and d edges.

To construct it, start immediately after the FIRST minimum among the
R prefix sums of z-1 and parse the usual ordered-tree child slots. Before
wrapping the shifted prefix is nonnegative; after wrapping it is greater
than -k until the very end, where it equals -k. Thus precisely k trees
finish and no child slot is left open. Starting at another valid root
only rotates these same k completed trees: the decomposition is uniquely
specified by the next first descent by one at every available root.
Consequently the product of subtree sizes

    Hook_(d,R)(B)=product_v s_v

is independent of the chosen cyclic forest root. The ordinary physical
translation covariance a'_0=a_(R-1)+1,a'_r=a_(r-1) rotates z physically
by one. Coprimality makes this just a cyclic shift in the -d preorder,
so Hook is invariant under physical translations and count normalization.

Conversely every nonnegative chip word of length R and mass d comes
from such a retained LOW ideal. The equations a_i-a_j=z_j-ell traverse
one whole R-cycle because gcd(d,R)=1; their sum is zero, giving integral
counts unique up to a common addition. A sufficiently large common
addition makes all counts nonnegative. Thus the forest is a genuine
ordinary retained-state representation, not a detached abstract tree.

## Legal rank covers retain the exact last-child splice

Adding a next LOW at a legal frontier of R-residue r increments a_r,
hence decreases z_r by one and increases z_(r+d) by one. Legality is
exactly z_r>=1. The node v=r+d is the cyclic preorder predecessor of r.
Detach r's last child subtree C, whose size is t. Put s=s_r,h=s-t>=1.
Attach the h-node remainder rooted at r as the last child of v, and let
C replace r in its parent's child list.

If r was a forest root and k>1, C becomes a root while the remainder
is attached inside the PRECEDING tree. If k=1, this is the old single
cyclic tree splice, with C becoming the new root of that same tree.
In either case the total number of roots remains k.

Only r shrinks from s to h. The ancestors of v up to but excluding
parent(r) each grow by h in the nonroot case. In the root case include
all ancestors of v in its previous tree when k>1, or stop before r
when k=1. Every other subtree size stays unchanged. Therefore EXACTLY

    Hook(B+key)/Hook(B)
       =(h/s) product_(u on this growing path)(1+h/s_u).    (FH1)

The forest has only d edges. Every subtree consequently has at most
d+1 vertices, regardless of how large the second anchor R is. Thus

    Delta lnHook >= -ln(d+1).                             (FH2)

This is particularly useful for the actual child pair(d/2,R), where R
can greatly exceed d/2. The negative directed budget depends on the
child's smaller modulus, not the large common odd anchor.

## Exact ordinary endpoints and zero-sum dual use

For the empty LOW set, z has d consecutive ones in physical order and
R-d zeros. The -d preorder is the step k=R-d modulo R. Its trees are
chains in residue classes modulo k, with lengths differing by at most
one. Write R=kL+t,0<=t<k. Then

    Hook_empty=(L!)^(k-t) ((L+1)!)^t.                      (FH3)

Any full ordinary LOW prefix is a physical translate of this boundary
state in the runner-count gauge, so it has the SAME Hook. Along every
complete ordinary numerical rank path in ANY retained d,R input,

    sum_rank Delta lnHook_(d,R)=0.

The same holds at every actual checkpoint of a fixed word, because the
checkpoint output retains d,R and its threshold rankpath has those same
endpoints. No paid potential bank is reset at a checkpoint.

For original q=2^J,R=q+1, restrict B to any residue class modulo2^j,
then scale positions down by2^j. It truly retains d=q/2^j and R: original
q gives d, and original R implies2^j R by additive order closure. The
sum of these forest Hooks over all2^j local residue chains is therefore
another genuine checkpoint potential with equal ordinary endpoints.
Each initial rank cover changes only the forest of the chain containing
its actual key. Fixed signed combinations across j and actual checkpoints
are allowed as zero-sum dual fields. Their existence DOES NOT prove a
fee inequality or allow a fresh O(logq) allowance at every node.

## Independent finite identity checks

The standalone scratch-route-inverse-pressure-forest-hook.py exhausts
all chip compositions for every coprime1<=d<R<=9. It constructs27626
cyclic forests, checks27626 physical rotations, and checks114280 legal
rank covers. Every direct rational Hook quotient agrees with FH1 and
is at least1/(d+1) (the initial implementation also checked the weaker
1/R). It runs no old verifier. These checks validate indexing; the
forest parsing and changed-subtree argument prove the all-parameter
identity and endpoint use.

The continuing positive obligation is to relate the SAME Gray queue
windows and inverse equality components to these actual multi-resolution
forest splices, producing a shared sub-log-squared ordinary move record.
No such domination, global complexity gain, comparison gain, or scan gain
is asserted by this exact potential theorem alone.
