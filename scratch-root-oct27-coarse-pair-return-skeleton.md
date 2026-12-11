# Paired-rank return skeleton on one complete mixed history

2026-10-27. Unregistered, not Lean verified. This continues the user-selected
CT1 -> BRN3 -> UG mixed-regeneration stage. It applies the already registered
section307 adjacent-label coalescence idea to a simultaneous disjoint-pair
quotient. The contribution here is the explicit return skeleton, its actual
comparison weights, compatible conditional extrema and joint cost law.
No new asymptotic complexity bound or priority claim is made.

## Why this is the resumed stage

The original local conversation was read at lines53942--54087 of
`C:/Users/25587/.codex/sessions/2026/10/15/rollout-2026-10-15T20-03-40-01a13f72-5803-7631-b162-cd6b76d0bce8.jsonl`.
Before the sentence specified by the user, the unpaid quantity was cyclic
small-rank traffic on ONE complete Gray history. BRN paid improving
historical bottlenecks. UG tracked births, but unit events can themselves
cause births and intervening contacts can stretch episodes. Later local
closure modules do not settle that obligation.

Later valid results remain available: MX forced successors, PR's unit to
nonunit transfer, and actual paid acquisition interfaces. The particular
large-B PR9 schedule has an expensive smooth prefix (RC1); no small-M
claim for that schedule is revived here. The goal remains active.

## CP1. A genuine fixed-input quotient and its wires

Fix any N and any finite positive integer gap word Q, including repetitions,
arbitrary order and vacuous gaps. Distinct input ranks are0,...,N-1.
Partition them into consecutive pairs {0,1},{2,3},..., with a last singleton
when N is odd. More generally any partition into consecutive blocks of size
one or two works. Replace every rank by its block index; call this coarse
input z. For a fixed z, its compatible original inputs form a fiber of
2^m permutations, where m is the number of pairs. All share one actual
coarse complete-insertion history.

For proof only, expand a g-pass into fixed adjacent-runner comparators

    for i=g,...,N-1:
        (i-g,i), (i-2g,i-g), ..., (i mod g,i mod g+g).

The extra comparisons after insertion would have stopped make no swaps:
the earlier runner prefix is already sorted. Thus this fixed network has
exactly the real successful shifts and endpoint, for distinct or tied keys.
Its gate count is NOT the actual comparison bill.

Give every initial physical site a wire identity. Run the coarse network:
swap wires when the two coarse values differ and are inverted; keep wires
in place when coarse values are equal. The two wires belonging to a paired
block route through all real external exchanges. This routing is determined
by z alone. Fine labels move between these two wires only at their mutual
comparators. Internal comparisons in other paired blocks do not alter z
or this wire skeleton.

At each mutual comparator record the identity o_t of the wire at its
RIGHT physical endpoint. The fine high label is ordered iff it occupies
o_t. After this comparator it always occupies o_t. Therefore:

* The first comparator costs e=0 or1, according to the initial assignment.
* Every later comparator costs exactly 1{o_t != o_(t-1)}.

The latter count R(z,p) includes ALL mixed-history regeneration of this
pair; it is independent of its initial orientation and of every other
pair's initial orientation. It is neither a count of initial inversions
nor a claim that physical distances contract.

## CP2. Actual comparison weights, with no expanded-network surcharge

For a complete g-pass, let Root be its number of successful swaps whose
LEFT endpoint is a runner root (site<g). Every insertion has one failed
comparison unless its inserted key reaches the root by successful swaps.
Hence, also with tied keys,

    C_g = W_g + (N-g)_+ - Root_g.

In the proof network, nonroot successful swaps are also real insertion
swaps; the padded gates never swap. Cross-block swaps and their locations
are identical in the coarse and fine executions. Their Root contributions
therefore cancel. Give a mutual comparator the weight

    chi_t = 1{its left site >= g}.

Its fine internal swap adds1 to moves and chi_t to actual comparisons.
Scans are exactly the common S(Q)=sum_g(N-g)_+.

Define R_W=sum_(t>=2)1{o_t != o_(t-1)} and
R_C=sum_(t>=2)chi_t 1{o_t != o_(t-1)}, summed over active pairs.
Write a for the number of active pairs, u for the sum of their first
chi flags, and W_0,C_0 for literal coarse costs. Then for EVERY compatible
original permutation, on its whole unchanged word,

    W = W_0 + R_W + sum_p e_p,
    C = C_0 + R_C + sum_p chi_(p,first) e_p,
    scans = S(Q).                                           CP2

This covers complete nonmatching insertion passes, not only Gray matching
histories. The original acquisition prefix and arbitrary common suffix
are part of Q and remain fully charged.

## CP3. Same-input conditional maxima really are compatible

For each active pair choose its initially HIGH label on the wire opposite
o_first. These choices are independent and give e_p=1 simultaneously.
Choosing every first direction correctly gives e_p=0 simultaneously.
Thus within THIS ONE coarse fiber:

    min W=W_0+R_W,       max W=W_0+R_W+a,
    min C=C_0+R_C,       max C=C_0+R_C+u.             CP3

The same explicit original permutation attains both maxima, and another
attains both minima. It also maximizes any nonnegative linear combination
of moves, comparisons and scans. No global interchange of independent
maxima is asserted: different coarse inputs can still maximize W and C.

For a complete sorting word every pair is active. Otherwise the two fine
orientations could not have coalesced to the same sorted endpoint. Thus
a=m=floor(N/2) for the standard pairing. For incomplete positive words
the inactive pairs remain explicitly allowed.

In particular the exact whole-word minimax reductions are

    max_x W_Q(x) = max_z [W_0(z)+R_W(z)+a(z)],
    max_x C_Q(x) = max_z [C_0(z)+R_C(z)+u(z)],
    max_x TOTAL_Q(x)
      = max_z [W_0+C_0+R_W+R_C+a+u+S(Q)].           CP3b

The maximum is over genuine original coarse arrangements with prescribed
multiplicities; no new state is selected at intermediate times. This
removes the fine orientation choices exactly, but does not bound the
remaining maximization over z.

## CP4. Exact INPUT law and an unconditional binomial factor

Uniform original INPUT conditioned on z gives independent fair choices
of the m initial pair orientations. Therefore the unnormalized joint
generating polynomial of this fiber is exactly

    2^(m-a) X^(W_0+R_W) Y^(C_0+R_C)
          (1+X)^(a-u) (1+XY)^u.                   CP4

This is ordinary INPUT randomness for a fixed Q, not random gap ordering.
In particular conditional expected costs are

    E[W|z]=W_0+R_W+a/2,
    E[C|z]=C_0+R_C+u/2,
    Var(W|z)=a/4, Var(C|z)=u/4, Cov(W,C|z)=u/4.

For a complete sorting word, a=m is constant. Uniform original input
projects uniformly onto the N!/2^m coarse arrangements, since all fibers
have equal size. Consequently, as a distributional identity,

    W = A(Z) + Binomial(m,1/2),   A(Z)=W_0(Z)+R_W(Z),             CP4b

with the binomial independent of Z. Equivalently the full move enumerator
has the exact factor (1+X)^m. In particular

    max_x W - E_INPUT W = m/2 + max_z A(z)-E_Z A(z).

This does NOT make a mean-to-worst bound automatic: variability of A is
the unresolved mixed-background question. The same limitation applies
to using the finite conditional spectrum in a risk argument.

## CP5. Whole-pass three-color oracle for every return, not just the first

For one paired block project z further to LOW / two equal MARKERS / HIGH.
Keep the identities of the two markers. At a pass entry, if their sites
are in different g-runners, there is no mutual comparator. If they share
a runner, they will meet; its direction is their physical order at entry.
The comparison flag chi is1 precisely if a LOW site precedes the later
marker in this runner. This is the root-record condition of section307.

Update the entire three-color array by STABLE sorting of every runner.
The equal marker wires retain their order within a runner; their relative
physical order can change when they travel through different runners.
Keep every pass, including those with no marker meeting. Record directions
only when they meet. Successive direction changes give exactly R_W;
weight a change by the new meeting's chi to get R_C.

Why this projection is exact: monotone color projection commutes with
each comparator. Reordering two lower or two higher ranks cannot affect
marker positions. Stable equal-marker routing is precisely CP1's choice
to move wires only at unequal comparisons. Within one insertion pass
all mutual comparisons have the same wire direction. Only their first
one can swap fine labels, and its root flag is exactly the LOW test.
Thus repeated extra gates have no hidden cost.

This gives an independent, finite whole-pass realization of the skeleton
without treating its gate count as actual comparisons. It retains the
external mixed history that the earlier three-position shortcut lacked.

## Reproducibility and current mathematical boundary

New standalone driver `scratch_root_oct27_coarse_pair_return_skeleton.py`
compares (1) literal complete insertion, (2) fixed proof-network wires,
and (3) stable three-color pass oracles. It enumerates whole conditional
joint spectra and constructs simultaneous maximizers/minimizers.

Fresh checks:6076 quotient fibers at N2..7, 47288 fine input histories,
30463 joint-spectrum terms, 15650 active pair cases;144 larger literal
histories through N65 with arbitrary-order repeated and vacuous gaps;
48 replays of the16 saved Gray sources and their conditional extrema.
All completed successfully. Old registered verifiers were not rerun.

For the saved N256,B4 source, using the actual pruned compiled Gray word,
coarse (W,C,S)=(1366,22592,21585), (R_W,R_C)=(122,115), a=128,u=106.
The original fine source has (1565,22769,21585). The SAME fiber has
simultaneously attained maxima (1616,22813,21585), and minima
(1488,22707,21585). These are conditional exact values, not global maxima.

The next substantive obligation is a uniform estimate or constructive
reduction of these real direction reversals together with coarse cost.
Passing to higher multiplicities does not preserve a two-wire state:
larger rank blocks contain genuine binary packet processes. Simply
iterating CP4b as though the quotient were a smaller ordinary permutation
would be invalid. No claim of O(NlogN), improved asymptotic order, or
completion of the final goal follows from this interface alone.

### Current construction probe, explicitly not a proved return bound

`scratch_root_oct27_marker_return_search.py` implements the same stable
three-color oracle using exact LOW bitsets and two marker positions. Its
best examples are independently checked by CP5's array oracle and lifted
to actual ordinary inputs with the first contact made successful. The
saved search JSON contains all inputs, contacts and complete actual fees.
Eight finite searches (N16/32/64/128, Gray bits2/4,5000 proposals each)
attained respectively3/3,4/4,5/5,5/6 direction changes. These are attained
counts, NOT exhaustive maxima or evidence proving a logarithmic bound.

An exploratory position-only overapproximation preserving all held
semigroup orders and forbidding marker separations expressible as two
positive held gaps permits6 returns at N32,bits1. That abstract trajectory
was not realized as one LOW/HIGH input and is not a Shellsort lower.
Thus a small-return proof must keep the actual background, not just the
two marker positions and held gap set. The exact CP5/MP programs do keep
that background. No position-only bound is being substituted for them.
