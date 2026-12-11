# Synchronized midpoint inventory in one same-valuation block

2026-10-19. Unregistered constructive geometric supplement. The root and
other two agents supplied the no-cloning inverse-edge inventory lemma.
This note isolates the new simultaneous constraint on all tokens at one
midpoint. It is not yet a service bound or a whole-word improvement.

## MI1. Exact hypotheses

Fix v>=0 and H>0. At all checkpoints in the considered block the array
genuinely holds every distance d>=H having v2(d)>v. The block passes have
v2(g)=v and g>=H, are complete matching passes, and preserve the stated
orders. Track actual inverse physical edges of lengths h>=H with
v2(h)=v. Edges can share a midpoint, including half-integer midpoints;
the endpoints must be actual finite array sites.

The inverse-inventory lemma used below is the true physical-edge lemma,
not a same-key-trajectory assertion. A surviving output inverse edge of
length h either descends from the old same physical edge, whose old
numeric interval contains the new one, or descends from the old edge of
length h+2g at the same midpoint. The latter case is the double anti-role
update and carries the same endpoint pair into the inner edge. This
inventory transport is injective; consumption is at the current g-edge.
Finite boundaries only remove possible edges.

## MI2. Only one radius class can be active at one midpoint

Write the normalized length class as h/2^v mod4, which is 1 or3. Suppose
two inverse edges with common midpoint m have lengths h1,h2 in opposite
classes. Put their left and right endpoints at

    l_i=m-h_i/2,       r_i=m+h_i/2,

and their endpoint values A_i=x(l_i)>B_i=x(r_i). The two cross distances

    r_2-l_1 = r_1-l_2 = (h1+h2)/2

are integers, at least H, and have valuation strictly larger than v.
They are therefore genuinely held, giving A1<B2 and A2<B1. Together
with both inversions these give

    A1 < B2 < A2 < B1 < A1,

a contradiction. Thus ALL current inverse lengths at m lie in a single
normalized odd class modulo4. This holds independently at every actual
checkpoint, including after each pass.

## MI3. The whole surviving pool translates together or stays together

Same-site inventory transport preserves normalized class. An inward
transport h+2g -> h changes it, because 2g/2^v is2 modulo4. Every old
token at this midpoint has the same old class by MI2. If both kinds of
transport survived at the same midpoint after the pass, their output
classes would be opposite, contradicting MI2 at the actual output.

Consequently, conditional on the surviving inventory being nonempty,
all surviving tokens at a fixed midpoint either remain at their old
physical radii, or all undergo the SAME translation h -> h-2g. The pool
may additionally lose arbitrary tokens by ordering/consumption. There
is no creation or cloning. Empty output pools require no assigned type.

This is stronger than saying every single ancestral chain has bounded
length: it constrains the entire pool at once. It still does not bound
the total number of consumed tokens over all midpoints.

## MI4. Numeric intervals have a reversed nesting across distant radii

Take two currently inverse edges at the same midpoint with h_out>h_in.
By MI2 their normalized classes agree. If

    (h_out-h_in)/2 >= H,

the distance between the two left sites, and also between the two right
sites, has valuation greater than v and is genuinely held. In physical
left-to-right order this yields

    A_out < A_in,       B_in < B_out.

Since the outer edge is itself inverse,

    B_in < B_out < A_out < A_in.

Its numeric inversion interval is strictly CONTAINED in the inner edge's
numeric interval. The containment direction matters. A token inventory
moving inward also carries a nonexpanding numeric interval under MI1;
it cannot be replaced by arbitrary motion in a radius array with fresh
independent numeric labels.

## MI5. The remaining constructive fee obligation

Neither MI3 nor the finite bound on inward translations pays the initial
inventory. Even with no regeneration a bad fixed diagonal order can
make quadratic many fixed-role comparisons succeed. The actual Gray
priority, all retained child orders, and the common ordinary input must
remain in the service problem.

For a potential shared fee argument, MI3 gives one monotone offset per
midpoint and a shrinking subset of its original inverse lengths. The
unpaid task is to control diagonal consumption of these simultaneous
translated pools from a common initial budget; independent per-token,
per-midpoint, or per-epoch maxima would discard precisely the shared
constraint. No such bound is asserted here, and the research continues
toward an actual whole-word gain.
