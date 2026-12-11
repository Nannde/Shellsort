# Exact overlap paths for real mixed-rank successors

2026-10-27. Solo continuation of MX and DA6. Unregistered, not Lean verified.
This is a same-history successor theorem; it does not assert a small total
cost or a new final Shellsort asymptotic bound.

## OP1. Premises and the two real successor ports

Let x be an ordinary distinct-rank array genuinely D-sorted. Execute one
complete g-pass and then one complete h-pass, where

    g>h>0, g-h=mD, m>=1.

Assume BOTH actual passes are matchings of successful exchanges. These
are real entry/output premises, not comparator replacements. Let E be
the first pass's success set, with e starting at i, ending at j=i+g,
and exchanging A=x_i>B=x_j. Write y=F_g x. Then y_i=B,y_j=A and y is
D-sorted by preservation. The two candidate next edges are

    lower-key port: (i,i+h),
    upper-key port: (j-h,j).

The old MX theorem proves both inverted when A-B<m. We now characterize
EXACTLY when either fails, with no small-numeric-span assumption.

## OP2. Every blocked port has one unique real sibling exchange

Put s=mD. The lower-key port is blocked iff E contains a source event
e^- starting at i-s, with high endpoint A^- satisfying A^->B. Then

    B^- < B < A^- < A.                               OP2a

Proof: x_(i+h)=x_(j-s)<B by genuine D-order. At this site the complete
matching g-pass either leaves its key unchanged, sends in a smaller key
from the right, or sends in the high key from the left partner i-s.
Only the last possibility can make y_(i+h)>B. It is precisely the
actual sibling event e^-. D-order gives its other strict inequalities.
If i-s lies outside the finite array, there is no such sibling and the
port must be inverted. No invented boundary key is used.

Symmetrically, the upper-key port is blocked iff E contains e^+ starting
at i+s whose low endpoint B^+ satisfies B^+<A. In that case

    B < B^+ < A < A^+.                               OP2b

Every unblocked port is an inverted edge at h-pass entry, and therefore
an actual success of that complete matching pass. This conclusion uses
the matching premise to prevent an intervening change of its endpoints.

## OP3. The blocking graph is a disjoint union of paths

Make a graph whose vertices are the ACTUAL events E. Join consecutive
starts i and i+s iff their numerical intervals overlap, namely
B_(i+s)<A_i. By OP2, this edge blocks exactly two ports: the upper-key
port of the left event and the lower-key port of the right event.

Each vertex has degree at most two. Along an edge the start coordinate
strictly increases by s, so every component is a path, including an
isolated vertex. In particular there are no cycles or branch duplication.
The two ends of each path have precisely the two unblocked ports of
that entire component. Thus with c the component count and b the number
of blocking edges,

    |E|=c+b,  number of productive ports=2c.          OP3a

Assign each productive port to its actual h-success. Every h-success
touches two keys, and each key was in at most one g-success; hence its
load is at most two. If T is the set of distinct assigned h-successes,

    c<=|T|<=W_h,
    W_g<=|T|+b.                                     OP3b

There is a sharper exact count. Connect ALL source starts separated by s,
whether blocked or not; let rho be the number of maximal spatial runs
of this graph. Each adjacent pair of sources has increasing low and high
endpoints. If their intervals overlap, they form a blocked edge. Otherwise
the higher source's low key exceeds the lower source's high key, and the
intervening h-edge is one real successor charged by BOTH sources.

These are exactly the double-loaded successor events. The full adjacency
graph has|E|-rho edges, of which b are blocked, so it has c-rho such double
successors. Therefore

    |T|=2c-(c-rho)=c+rho=W_g-b+rho.                OP3c

In particular every nonempty spatial run provides one extra distinct
successor beyond the component-only lower. No independence or numeric
rank-span hypothesis is used in this count.

In a consecutive-record block, each request is successor of only one
previous record. Therefore these event assignments can be summed on
one full history without silently charging a successor for several
different predecessor passes. A bound on c does NOT bound the sizes
of the paths: the b term is explicitly retained.

## OP4. The old small-span case is only the isolated-vertex subcase

At any blocked edge, D-order implies A_right-A_left>=m and
B_right-B_left>=m. Strict overlap gives BOTH incident numerical spans
at least m+1. Consequently every source with A-B<m is isolated, as
required by MX; some much larger-span sources can be isolated too.

For every isolated source BOTH real successors occur, and at the end
of the h-pass the same original keys lie at

    pos(A)=j-h=i+mD,  pos(B)=i+h.                    OP4

For Gray consecutive records g=qH+r, h=(q/2)H+r, D=H, the pair is
inverted again at separation r<H. This conclusion holds for every
isolated node of OP3, regardless of numerical span. The already proved
MX3 held-order argument freezes this compressed episode during its
remaining lifetime in the same valuation block. Death/rebirth and later
valuation blocks remain part of the full history, not ruled out here.

This replaces the SUFFICIENT small-span test by an exact event-neighbor
test. It does not imply that all isolated sources are paid by the old
rank-thick budget: their successors need not have large numerical span.

## OP5. Explicit energy fee for non-isolated paths

Let delta_e=A_e-B_e. Every vertex incident to a blocked edge has
delta_e>=m+1, while each vertex has degree at most two. Therefore

    (m+1)b <= sum_(e in E) delta_e.                 OP5a

Combine with OP3. Since a real g-success drops the ordinary squared
rank-displacement Q by2g delta_e, the SAME actual two-pass history obeys

    W_g+rho <= |T| + [Q(x)-Q(F_g x)]/[2g(m+1)].     OP5b

This is a genuine paid alternative: components transfer to actual next
successes, while internal blocking edges are charged to the first
pass's real energy decrease. When summing transitions, retain each
coefficient1/[2g(m+1)] and the actual per-pass drop. Replacing every
drop by a fresh full entry Q would invalidate shared budgeting.

OP5 does not by itself beat the older thick/thin estimates asymptotically.
Terminal records, zero-residue acquisition, and global cross-residue
traffic must still be bounded, and comparisons/scans remain paid.

## OP6. One terminal run budget for an entire real residue block

Write consecutive actual quotient records as g_0,...,g_J, keeping the
same D and original residue, as in the real Gray nonzero even-popcount
block. Let w_t be their actual move counts, b_t,rho_t the OP3 counts
between t and t+1, and f_t the number of next-pass successes not in T_t.
Each f_t is nonnegative and is counted on that same actual history.
OP3c gives the exact transition identity

    w_(t+1)=w_t-b_t+rho_t+f_t.

Summing ALL records in this one contiguous block yields

    sum_t rho_t = w_J-w_0+sum_t b_t-sum_t f_t
                <=w_J+sum_t b_t.                   OP6

So the accumulated number of source spatial runs is paid by a SINGLE
terminal-pass budget plus the actually charged blocking edges. Intermediate
requests do not each receive a fresh N/2 allowance. OP5 supplies an energy
payment for the blocking term, using its original per-pass coefficients.

This controls runs, not the total population in those runs. The total
cost of a long path, the initial acquisition and the joint costs of
different residues remain obligations. OP6 is not an asserted bound
O(NlogN) for all the complete word's moves or comparisons.

## Why source rectangle sparsity alone was insufficient

DA6's source rectangle is evaluated at the actual source exchange.
Other disjoint g-successes can import keys from outside its physical
interval during the same pass. OP2 identifies exactly the parallel
siblings responsible for blocking its candidate successors. Thus even
an empty source rectangle may lie inside a long blocking path. Removing
these simultaneous events to force two successors would change the
original history. The graph description retains them.

## Reproducibility

Fresh `scratch_root_oct27_successor_overlap_paths.py` checks the exact
iff conditions, both partner identities, complete matching execution,
path components, endpoint assignments/load, OP4 positions and OP5 budget.
It imports only pure constructors, not old registration or audit drivers.

1498 arbitrary small matching transitions from genuine D-sorted ordinary
arrays through N7 were checked, independently of Gray chronology.
128 complete Gray histories through N512 contain90777 real moves and
1999 consecutive-record transitions. For3008 source successes the graph
has2291 components and717 blocked edges, with4582 productive ports and
3664 distinct paying successor events.1898 sources are isolated;1861
lie outside the old delta<m hypothesis.728 source rectangles are empty,
of which165 have a blocked port. Maximum observed path size is13.
The sharper count has1373 spatial runs and918 double-loaded successors,
with3664=2291+1373.1290 complete multi-record blocks satisfy the exact
telescoping equation:1373=11099-493+717-9950. All counts are finite
calibration, not maxima or asymptotic estimates.

The all-parameter proofs are OP1--5. Newly obtained data and lemmas remain
unregistered and not Lean verified. The final optimal-complexity goal is
active; the next construction must pay the terminal/path and cross-scale
fees on the complete input-independent schedule.
