# Exact legal toggle geometry at a three-anchor checkpoint

2026-10-19. Ongoing whole acquisition research. This is an exact
common-input component representation, not a move or total-cost bound.
No frozen registration or verifier is touched.

Let x and x' be the before/after states of a genuine disjoint inverted
matching pass at gap g. Gate a has physical source p_a, sink p_a+g,
and numerical interval [L_a,H_a], with L_a<H_a. Its untoggled values
are H_a at the source and L_a at the sink. Both full states hold every
order in a retained set S. All numerical ranks are original global ranks.

For any subset U of gates, toggle exactly U. The result holds S if and
only if U is a union of connected components of the following graph:

  a--b iff |p_a-p_b| belongs to S and
             [L_a,H_a] and [L_b,H_b] overlap.

To prove this, inspect each old-order comparison. If its two sites are
a source and a sink, their changes have opposite signs. Either both
changes improve the order, or both worsen it. In the latter case the
fully toggled legal state bounds every partially toggled state; hence
mixed source/sink comparisons never constrain U. A comparison with one
fixed site is bounded by its two legal endpoints too.

If two sources have p_a<p_b and p_b-p_a in S, their old values obey
H_a<H_b and their final values obey L_a<L_b. The translated sink
comparison is also present because both gates are real. If H_a<L_b,
all four toggle choices are legal. If H_a>L_b, toggling only b breaks
the source comparison, and toggling only a breaks the sink comparison.
Thus a and b must toggle together. Distinct labels exclude equality.
These are all comparisons and give the asserted equivalence.

At an actual {K-1,K,K+1}-held checkpoint, the component graph therefore
uses only source-base steps K-1,K,K+1; it does NOT introduce cross steps
a-1,a,a+1 when g=K+a. The latter arise from mixed endpoints, which never
constrain toggles. This graph is a strip with three forward diagonals.
Boundary rows and unequal runners require no correction.

If all gate numerical spans are at most D, sorting component vertices
by their distinct high labels gives a bandwidth at most D-1: an edge
with H_a<H_b satisfies H_b-H_a < H_b-L_b <= D. In particular the
bags consisting of vertices whose H-label lies in a sliding D-window
form an explicit path decomposition of width at most D-1. This is a
simultaneous label constraint on the actual component, not independent
thin profiles or a freely chosen geometric embedding.

The graph can still contain long horizontal zigzags at small D. Thus
its strip geometry or this bandwidth statement does not establish a
uniform component-size cap, entropy variation bound, or a final saving.
The constructive continuation is to combine its wide/thin component
geometry with the actual HC FIFO stock at the same three-anchor entry,
or with a shared multiscale numeric strain budget. Reinitializing the
HC stock at each helper would retain the old log-squared bill.
