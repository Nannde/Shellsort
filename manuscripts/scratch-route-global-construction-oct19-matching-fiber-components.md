# Exact actual-gate fiber components of a matching pass

2026-10-19. Mutable same-history structural lemma. This is not an
ordinary worst-moves upper bound. The next target is to account for the
reuse of these synchronized components across the compiled expander word.

Let x be an ordinary distinct-rank array held at every gap in S, and let
a complete g-pass be a true matching. Assume its output y retains all
S-orders, as every complete ordinary pass does. Denote the actual
successful gates by A. For gate A write

    source position i_A, sink position i_A+g,
    input values a_A>b_A, output values b_A<a_A.

For a bit vector e on these gates define x(e) by choosing the input
values on gate A when e_A=1 and the output values when e_A=0. Other
sites are unchanged. Thus x(1)=x, x(0)=y. Each actual gate uses distinct
sites, so all these vectors give distinct arrays.

Define a graph F on actual gates. Two gates A,B are adjacent exactly
when their source distance |i_A-i_B| is held (belongs to S) and their
closed numeric intervals [b_A,a_A], [b_B,a_B] overlap. Endpoints are
distinct, so overlapping here means a strict overlap, not touching.

Then the exact statement is

    x(e) holds S iff e is constant on each connected component of F.
                                                               (FC1)

In particular the restricted g-sort fiber contains exactly 2^c such
S-held toggle states, where c is the number of components. Every one
g-sorts to the same y. This counts no artificially reset input state.

To prove (FC1), consider each held comparison. A comparison involving
no gate, or only one gate and an unchanged site, is valid under every
toggle because it is valid in both x and y. A comparison within one
gate cannot have held gap g, since the gate is initially inverted.

For two gates order their sources i_A<i_B and put h=i_B-i_A. If h is
held, both the source-source and sink-sink comparisons occur. Validity
in x and y gives

    b_A<b_B,             a_A<a_B.

If a_A<b_B their numeric intervals are disjoint, and every toggle is
valid. If b_B<a_A, the mixed state (e_A,e_B)=(1,0) violates the
source-source comparison a_A<b_B, while (0,1) violates the sink-sink
comparison a_A<b_B. The states (0,0) and (1,1) are valid. Thus exactly
the equation e_A=e_B is imposed.

No other comparison between these gates imposes a one-sided implication.
For the comparison from source A to sink B, valid input already says
a_A<b_B, so the intervals are disjoint. If sink A lies before source B,
valid output says a_A<b_B, again disjoint. If instead source B lies
before sink A, valid input says a_B<b_A, making the B interval wholly
below A. In every case a held cross-endpoint comparison forces numeric
disjointness, hence is valid under all toggles. These cases exhaust
all physical endpoint orders because gates have disjoint endpoints.

Consequently all nontrivial clauses are equalities from F; there are
no genuinely directed ideal constraints. This proves (FC1). All arrays
x(e) have the same multiset on every g-runner and y is runnerwise
sorted, so their complete g-sort output is y.

An actual global-unit gate is an isolated vertex of F. A proper overlap
with [k,k+1] would require another distinct integer endpoint strictly
between k and k+1, which is impossible; containment cannot occur on a
held parallel pair because both lower and upper endpoints must be
in the same strict order. Thus even in a mixed pass every actual unit
gate is an independent toggle bit. This observation alone does not
give a worst-input entropy payment across earlier prefixes: prefix
fiber sizes can differ greatly between these toggle states.

Large components can already occur with bounded numeric span: intervals
[0,3],[2,5],[4,7],... have distinct integer endpoints, bounded length,
and a connected proper-overlap graph. Therefore numeric span bounded
by a fixed r does not bound component population. Any useful global
argument has to account for the actual spatial held-gap links and for
how such a component is acquired, fragmented, or reused later. Neither
2^c states nor the same-input binary confinement has been substituted
for that missing ordinary fee.
