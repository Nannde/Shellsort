# Product helper density on exponentially larger physical sets

2026-10-19 root continuation of PD2--4 in
scratch-joint-acquisition-oct19b-finite-helper-product-density.md.
The result concerns the actual selected unpaid physical support. It
does not pay all moving-cache hooks or prove a final Shellsort order.

Assume every zero signed sum of at most ell unpaid helper gaps h*g_i
has zero grouped coefficient in every core i. Let m_* be the largest
finite smooth multiplier cutoff. We prove, with absolute constants,

    e(A)<=C(1+log m_*) |A| log(2|A|)
    whenever ell>=C_0 log(2|A|).                       LD1

This replaces PD3's |A|<=ell/2 by an exponential range |A|<=exp(c ell).
Only elementary probability in the proof is used; the actual gap word
remains deterministic and independent of the input.

## LD2. Keep half the edges in clusters of logarithmic strong radius

Let G be ANY graph on n vertices. Work separately in its connected
components. Give every vertex v an independent exponential random
shift delta_v of rate beta=1/16. Assign each u to the unique center
v maximizing delta_v-dist_G(v,u); ties have probability zero.

If adjacent u,w have different centers, the largest two scores at u
differ by at most2, since every center's score changes by at most1
along their edge. The top-two gap is at least2 with probability at
least exp(-2 beta). To prove this, fix a proposed winner v and all
other shifts. Winning requires delta_v to exceed a fixed threshold
a, with its actual threshold max(a,0). Winning by a margin2 requires
threshold max(a+2,0), at most2 larger. The exponential survival law
therefore gives the conditional factor at least exp(-2 beta).
Sum over the possible winners. Consequently

    P{one fixed edge is cut}<=1-exp(-2 beta)<1/8.

Put R=ceil(16 log(64n)). The union bound gives
P{some delta_v>R}<=1/64. On the complementary event, each assigned
vertex lies within distance R of its center: the center's winning
score is at least the vertex's self-score delta_u>=0. Along a shortest
path to the winning center, that center stays the winner; its score
increases at unit speed while no competitor increases faster.
Thus each cluster is connected with strong radius at most R.

The expected number of retained edges is at least(7/8)e(G).
Discarding every edge on the exceptional max-shift event loses in
expectation at most e(G)/64. There is therefore a particular partition
with strong cluster radius<=R retaining at least e(G)/2 edges.
Nothing about geometric coordinates or vertex degrees is assumed.

## LD3. Radius, rather than vertex count, controls the core lift

Apply LD2 to the graph induced on the physical set A. In each retained
cluster choose a shortest-path tree from its center, of height<=R.
Assign every tree edge of physical length h*g_i the signed formal
coordinate increment h*e_i. For any internal nontree edge, its tree
path plus that edge is a zero signed relation of length<=2R+1.
If ell>=2R+1, the selection premise forces its net coefficient to be
zero in each core. Every retained edge therefore becomes an edge of
one separate finite smooth-helper coordinate graph.

The lift is injective: the original physical position is the root
position plus sum_i g_i z_i. Equality of all formal coordinates
would imply equality of the original sites. Coordinates can be large
or negative; no artificial physical padding or extra passes occur.

## LD4. Entropy tensorization and recombination

PD2's congruence-refinement argument bounds powers-of-two edges in
an f-set of integers by f log_2 f. Split finite smooth multipliers
2^a3^b<m_* by b, then split a fiber into residue classes modulo3^b.
This gives C(1+log m_*) f log f edges in any one coordinate fiber;
singleton fibers contribute zero.

For a uniform point X in one lifted cluster C, summing the fiber
bounds over coordinates yields

    e(C)<=C_1(1+log m_*) |C| sum_i H(X_i|X_-i)
         <=C_1(1+log m_*) |C| H(X)
         = C_1(1+log m_*) |C| log |C|.

The middle inequality follows by the entropy chain rule: conditioning
on all other coordinates is at least as informative as conditioning
only on the preceding ones. Sum over clusters and use |C|<=|A|.
At least half the original edges were retained, proving LD1.

With the PD globally selected ell~L0/log^3 L0, the result holds on
sets of size exp(c L0/log^3 L0), with L0=log(2+N), rather than only
polynomially many sites. The same paid actual kernel construction and
all excluded paid hooks remain necessary. The result improves the
static density available for cache epochs; charging their membership
edits and the remaining large-span matching traffic is still open.
