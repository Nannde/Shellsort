# Actual full-pass random gap service from one quadratic bank

2026-10-19. This is a fixed-input expectation theorem for literal
ordinary Shellsort passes. It does not supply one deterministic word
whose cost bound holds simultaneously on every input. No fixed left
and right roles, cyclic substitute, truncated insertion, or omitted
boundary operations occur in the theorem.

## RS1. Statement

Let x be a permutation of N distinct ranks. Put

    Q(x)=sum_keys (position(key)-key)^2.

Fix q>=2, and assume Q(x)<=A N q^2 for an absolute constant A. Choose
D integer gaps independently and uniformly from {q,...,2q-1}, and
execute the corresponding complete standard insertion passes. For
1<=D<=q^2/4, the ordinary expected successful exchange count obeys

    E W <= C_A N sqrt(D).

The number of insertion scans is at most O(ND+W), so total expected
comparisons are O(ND+N sqrt(D)). The same bounds hold if each new gap
is conditionally uniform given the entire previous actual history.

## RS2. One current state: short numeric spans

Fix the actual state immediately before a new gap is drawn. Every
inverted transposition decreases Q, hence its current value is at
most its initial value. A complete g-sort swaps each of its entry
inverted pairs once, and only those pairs. Such a pair starts at
physical distance h g for a positive integer h.

Fix 1<=S<=q/2. For a pair of original numeric span delta<=S at distance
h g>=h q, the triangle inequality gives

    |disp(first)|+|disp(second)| >= h q-delta >= h q/2.

At least one endpoint therefore has displacement at least h q/4.
There are at most 16 Q/(h^2 q^2) such keys. Each has at most 2S
possible numeric partners of span at most S. For fixed h, each pair
can be hit by at most one gap in the uniform interval. Summing its
probability, then summing h, gives

    E[W_new(delta<=S) | past]
       <= (C S/q) sum_(h>=1) Q/(h^2 q^2)
       <= C S Q/q^3 <= C A N S/q.                 RS1

Counting a candidate pair more than once only enlarges this upper
bound. No maximum displacement bound is needed, and all runner
distances h, including the long ones, are included.

## RS3. One shared bank: long numeric spans

For an actual inverted exchange with ranks a>b, physical separation
g, and delta=a-b, direct calculation gives

    Q_before-Q_after=2 g delta.

Thus every exchange whose original numeric span exceeds S spends at
least 2qS of the same decreasing quadratic bank. Across the ENTIRE
D-pass actual history, pathwise,

    W_total(delta>S) <= Q(x)/(2qS) <= A N q/(2S). RS2

Combining conditional RS1 for all D steps with RS2 gives

    E W_total <= C A N D S/q + A N q/(2S).

Take an integer S comparable to q/sqrt(D). Under the range of RS1,
this is legal and proves the stated bound. The factor A here is
absorbed in C_A. Nothing in this proof claims a square-root dependence
on arbitrary A.

## RS4. A route to the initial bank from actual q-fronts

Suppose x is q-held. For rank cut v, let n_r(v) count the keys less
than v in physical residue r modulo q. The q-held condition makes
their positions the initial segment in each finite runner. Hence

    P_v=sum_(key<v) position(key)
       =sum_r [r n_r(v)+(q/2)n_r(v)(n_r(v)-1)].

For every permutation, summing rank cuts gives the exact identity

    Q(x)=2 sum_(v=1)^N [P_v-v(v-1)/2].             RS3

Let m_r(v) be the corresponding counts for the sorted array. They
differ from v/q by at most one. Write d_r=n_r-m_r, so sum_r d_r=0.
Since r+q m_r(v) ranges over an interval of length q, expansion of P_v
and Cauchy--Schwarz give

    P_v-v(v-1)/2
       <= (q/2)sum_r d_r^2 +(q/2)sum_r |d_r|.

Consequently a simultaneous front variance certificate

    sum_r (n_r(v)-v/q)^2 <= C q       for EVERY v

implies Q(x)<=C' N q^2 by RS3. For example, an actual symmetric
constant-gap residue expander with bounded edge differences yields
this variance certificate by its Poincare inequality. This refers to
the genuine full finite q-fronts, not an independently chosen model
front for each threshold.

## RS5. Remaining deterministic obligation

RS1--3 control each fixed input averaged over a random word. The word
may not be selected after seeing the input. Exchanging the worst-input
supremum and the expectation is unjustified. Spectral control of the
static gap set alone does not automatically supply the conditional
uniform gap average used in RS1 along an adaptive actual history.

A useful next step would be a deterministic compensator for this
short-span counting argument, with its error charged to the same Q
bank or another genuinely shared actual-history bank. This note
establishes the literal physical mean to be approximated; it does not
assert that the compensator has been proved.
