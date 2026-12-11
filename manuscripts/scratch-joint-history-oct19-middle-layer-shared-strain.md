# Spaced middle-layer cubes and the shared ordinary displacement bank

2026-10-19. Positive continuation of DT1 in
`scratch-joint-history-oct19-dissociated-band-traffic.md`.
This note uses the actual global numeric ranks at one actual checkpoint.
It does not identify an arbitrary successful component with a cube.

## ML1. Exact variance on one Hamming layer

Let g_1,...,g_d be distinct positive integers, let

    p(epsilon)=p_0+sum_j epsilon_j g_j,

and assume that the positions under discussion are distinct. Write

    v_g=(1/d)sum_j(g_j-mean(g))^2.

For epsilon uniform on the layer |epsilon|=k, its coordinates have
variance k(d-k)/d^2 and distinct-coordinate covariance
-k(d-k)/(d^2(d-1)). Consequently, for d>1,

    Var(p(epsilon) | |epsilon|=k)
       =[k(d-k)/(d-1)] v_g.                         ML1

If the g_j have pairwise separation at least r, order them increasingly.
Using Var(g)=(1/d^2)sum_(i<j)(g_j-g_i)^2 gives

    v_g >=r^2(d^2-1)/12.                            ML2

Indeed every difference g_j-g_i is at least (j-i)r, and equality
in the displayed bound holds for an arithmetic progression.

Take two complete neighboring layers k,k+1, with
d/4<=k and k+1<=3d/4. Let M be their total number of vertices and
P the position of a uniform vertex in their union. Conditional
variance and ML1--2 imply

    Var(P)>=c_0 r^2 d^3                             ML3

for an absolute c_0>0. For example c_0=1/128 suffices for d>=4
under the stated central-layer restrictions. The two layer means
may differ; their contribution to total variance is nonnegative.

## ML2. One actual narrow numeric population pays the strain

At ONE actual state assign to these M sites their actual distinct
global ranks Y, and suppose all those ranks lie in one numeric
interval of diameter at most K. No permutation of the assigned
ranks and no separate normalization of this population is made.
Then Var(Y)<=K^2/4, and the triangle inequality in centered L2 gives

    sum_piece (position-rank)^2
      >= M Var(P-Y)
      >= M [max(0,sqrt(Var(P))-K/2)]^2.              ML4

This statement needs no initial inversion assumption. It is a
geometric price for placing a narrow actual numeric population
on the two physical layers. In particular its stock can persist
after the layer's comparisons; it is not automatically a drop.

Now use the live DE stage parameters. There are at most D selected
mixers in [q,2q), with pairwise separation

    r>=q/(C_s D),

where C_s is one absolute constant (the floor-corrected live value
can be taken as 2^21). For any d chosen mixers, and K<=epsilon q
with fixed epsilon, ML3--4 give

    Q_piece >=M q^2 [max(0,c_1 d^(3/2)/D-epsilon/2)]^2. ML5

Thus for d>=A D^(2/3), where A depends only on epsilon and C_s,

    Q_piece >=c_2 M q^2 d^3/D^2.                   ML6

The number of cube edges between these two layers is

    E=(d-k) binom(d,k)
      =M (d-k)(k+1)/(d+1)<=M(d+1)/4.

Consequently any actual history charging each such edge at most
once has fee at most

    E<=C (D^2/d^2) Q_piece/q^2.                    ML7

This covers all-success middle-layer examples as well as their
subhistories, provided the actual population assumption at the
chosen checkpoint holds. In particular the estimate does not
silently use DT1's coordinatewise antitonicity, which is absent
on a middle Hamming layer.

## ML3. A genuine shared price, with its exact extraction condition

Suppose a collection of such pieces is presented at the SAME
actual stage checkpoint, with vertex-disjoint physical site sets,
and each has numeric diameter at most epsilon q. Assume that its
charged gates belong to that piece and each gate is charged once.
The live entry bank Q<=C N q^2 then implies

    sum_piece fee <=C' N D^(2/3).                  ML8

To prove this, put all pieces with d<A D^(2/3) in the small class;
their fee is at most C D^(2/3) times their total population. For the
large class use ML7 and D^2/d^2<=A^(-2)D^(2/3), then sum Q_piece
inside the ONE actual bank. Bounded vertex load Lambda multiplies
the right side by Lambda. One must also bound the small pieces'
population load by Lambda.

The same conclusion holds at any later common checkpoint with
the same Q bound, since inverted exchanges never increase Q.
It does not hold merely because each piece has some independently
chosen checkpoint. Nor does vertex disjointness of cubes imply
disjointness of their containing physical intervals: no such
interval packing is used here.

ML8 improves the degree-D bill on this entire jointly presented
class, by a growing D^(1/3) factor. It is not yet an ordinary
whole-stage or whole-word bound. A general successful giant core
need not contain complete Hamming layers, its keys may have been
injected from other numeric populations, and pieces found at
different times may reuse this same displacement stock. The
remaining obligation is an actual-history extraction with bounded
load, or a replacement that pays these reuses. No final
asymptotic Shellsort improvement is claimed by this note alone.

## Why the spacing and population assumptions matter

For gaps g_j=q+2^j with q much larger than 2^d, central layers can
have position variance only O(4^d), much smaller than d q^2.
Assigning the lower layer high ranks and the upper layer low ranks
in a suitable colex order permits every middle-layer edge to
succeed under the coordinate order. Therefore the unrestricted
DT1 conclusion E<=C Q/q^2 is false for partial successful cubes.
These gaps violate the live stage spacing and short-relation
conditions. ML2 uses the spacing explicitly instead of treating
this obstruction as an initially inverted full cube.

Conversely, replacing the actual ranks of a sparse piece by local
ranks would artificially force K to be its population and can
create a false ML4 price. The K in ML4 is the diameter of the
original global rank set present at the actual sites.
