# Literal random-color prefixes have a logarithmic ordinary price

2026-10-19. This is an alternative derivation of the registered section411 first-moment bound for one actual fixed-role bank,
not a worst-input fixed-word bound. It neither changes registered544 nor
supplies the final asymptotic advance. The same initial numeric labels
remain present throughout the prefix; no independent thresholds enter.

Let G be a simple bipartite graph on n fixed physical vertices. Its edges
are properly colored with C colors, so each color is a matching. Every
edge points from a source to a sink. At a color, compare every edge of
that color, put its smaller key at its source, and its larger key at its
sink. Choose a uniformly random permutation of colors in advance. For
one fixed arbitrary initial assignment of distinct ordinary keys, let
W_d count successful comparisons during its first d colors.

Then, uniformly for 1<=d<=C,

    E W_d <= c n [1+log(1+d)].                         (RD1)

The expectation is over the one color word, not the input. RD1 does not
permit moving the maximum over ordinary inputs inside the expectation.
In particular a fixed order may have n*d actual successes on a suitable
input even when the first moment for each preselected input is small.

## Conditional drift retains all simultaneous comparisons

At a checkpoint with c remaining colors let E be the number of currently
inverted edges. Every source key decreases and every sink key increases,
so inversion edges can only disappear. An edge of an already executed
color is ordered forever; thus all E edges have remaining colors.

Let d_v be the current inversion degree of vertex v. For every unordered
pair of inverted edges sharing a source, choosing the edge whose sink
key is smaller deletes the other edge. For a pair sharing a sink, choose
the edge whose source key is larger. These are genuine entry values;
the selected edge is a success and its color is a matching. Concurrent
successes can only assist deletion of the target edge. A target edge
can be charged at most once through each of its two endpoints for any
one chosen color. Therefore

    E[ E_before-E_after | current state ]
       >= [E + (1/2) sum_v binom(d_v,2)]/c
       >= E^2/(n*c).                                  (RD2)

The first displayed bound is conservative: charging own-edge deaths
and endpoint-pair deaths separately may overlap only by the stated
factor. Indeed no incident pair's target is the chosen edge, and an
edge deleted by a chosen color has at most two distinct incident chosen
edges. The degree identity sum_v d_v=2E gives the second inequality:
E+(sum d_v^2-2E)/4 >= E^2/n.

The conditional expected success count is exactly E/c. This equality
uses the proper coloring and actual current inverted edges.

## An explicit prefix calculation

For t<=C/2, c=C-t>=C/2. Writing e_t=E E_t and using RD2 and Jensen,

    e_(t+1) <= e_t-e_t^2/(n*C).

Initially E_0<=n*C/2. Induction with the elementary reciprocal drift
gives e_t<=n*C/(t+2). Hence

    E successes in color t+1 = e_t/(C-t)
                            <=2n/(t+2), t<C/2.

Summing proves RD1 for d<=C/2. For the whole word, apply the same
argument separately to dyadic portions of remaining colors, or use the
following direct potential. Put P(E)=n log(1+E/n). Concavity and RD2
imply, as long as E>=n,

    E[P(E)-P(E_after)] >= E^2/[c(n+E)] >= E/(2c).

Stop upon E<n. Until that cut, the expected successes are bounded by
twice the expected potential decrease. After it, at most n successes
remain because every success kills its own distinct edge and no edge is
born. Thus E W_C<=2n log(1+C/2)+n. If d>C/2 this is
O(n[1+log(1+d)]), proving RD1 without a logarithmic overshoot argument.
## Where it can and cannot enter the Shellsort construction

The registered full-N dense-bank fixed-role theorem makes RD1 apply
literally at a full dyadic band entered with every gap >=2q held. Its
complete band has C~q, so the resulting O(N log q) expected bound still
has the old whole-word log-squared order. A d~log q prefix alone costs
only O(N loglog q) in expectation, but its omitted colors must still
be paid if the next stage needs their orders.

The sparse DE stage has d~log q requested colors, but its actual entry
does not hold all gaps >=2q, and its ordinary sites need not have fixed
source/sink roles. RD1 is therefore not asserted for DE. Parent-ready
matching compilation by itself does not supply a common fixed role
through the whole stage. Finally a first moment for each input does
not select one deterministic priority good for every input. The two
remaining bridges are real obligations, not conclusions of RD1.

