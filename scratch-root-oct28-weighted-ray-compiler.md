# Exact weighted ray compilation, including the whole-word incidence vector

2026-10-28. All-size reduction for a specific semigroup certificate model.
This extends the unweighted reduction in
`scratch-route-global-positive-weighted-expansion.md` to exact finite
position-pair prices. The pointwise move comparison is REUSED from MR1 in
`scratch-root-oct19-all-word-matching-move-reduction.md`, not a new result.
No new optimal asymptotic Shellsort complexity is asserted.

## WR1. Fixed input-independent objects

Fix N >= 2. All semigroups below contain 0 and every integer >= N; only
their restrictions below N are stored. Start at S0={0} union [N,infinity).
For a requested ordinary complete gap g, let

    R(S,g) = {h : 0<h<N, g divides h, h notin S},
    T = S + g N_0,
    Q_N(S,g) = sum_(h in R(S,g)) (N-h).

The semigroup is the additive closure of actually executed prior gaps,
plus the vacuous distances >=N. Previously held orders survive complete
insertion passes. Thus the prefix S is genuinely available on every
input, including every threshold of the same original ranked input.

If g in S, R is empty and the actual pass is an identity; it may be
deleted to improve comparisons and scans. The statements below use the
reduced word with such redundant passes deleted. This does not assert
that an executed redundant pass has zero comparisons or scans.

## WR2. Exact compiler, with no redundant requests inside a macro

Replace a request g by the members h of R(S,g) in strictly decreasing
numeric order. Before executing a listed h:

1. Each of 2h and 3h is either >=N, originally in S, or a larger member
   of R(S,g) that has already been executed. Thus h is fundamental-ready.
2. The target h is still missing. Every new generator executed in this
   macro is larger than h, so no nonnegative sum using one of those new
   generators can equal h. An expression using only S was excluded by
   h notin S at macro entry.

Consequently EVERY listed request executes: no dynamic omission is
necessary. This sharpens the optional-omission language of the earlier
unweighted compiler; for this particular decreasing-multiple compiler,
omissions cannot occur.

All newly added generators are multiples of g, so the macro's final
closure is contained in T. Conversely, g is the last member of the list,
so the final closure contains T. The two final closures are exactly equal.
The literal macro scan cost is therefore exactly

    B_macro = sum_(h in R(S,g)) (N-h) = Q_N(S,g).       (WR1)

This argument uses only positive sums and finite truncation. It applies
to every N, any legal prefix S, and every gap order.

## WR3. Whole-word vector equality, not just a scalar inequality

For any reduced complete acquisition word w, define its ray-incidence
vector by

    v_h(w) = sum_(requests g in w) 1_{h in R(S_before,g)},
    1 <= h < N.

Every counted h enters the closure at that request, and remains held
forever. Hence every v_h belongs to {0,1}. Compile each request using
WR2. The exact final-closure equality preserves the entry S of every
subsequent original request. Thus the compiled fundamental word has
exactly v_h(w) occurrences of the gap h.

Conversely, in a fundamental step at gap h all multiples kh, k>=2,
are already held (integers k>=2 are nonnegative combinations of 2 and
3). Its ray-incidence vector is therefore the single unit vector e_h.
Each fundamental word is already an ordinary acquisition word.

It follows that the following TWO SETS OF VECTORS ARE IDENTICAL:

    {v(w): arbitrary complete acquisition words from S0 to gap1}
      = {gap-occurrence vectors of complete fundamental words}.  (WR2)

The construction also holds from any specified starting closed S, with
that same S on both sides. Starting from a nontrivial S is a local
statement, not permission to grant an unpaid prefix in a construction.

For arbitrary fixed prices c_h (in particular c_h=N-h), exact vector
equality implies exact equality of minimum total prices:

    min_w sum_requests sum_(h in R(S_before,g)) c_h
       = min_fundamental_u sum_(h in u) c_h.             (WR3)

No monotonicity assumption on c is needed for this equality. More
generally, any objective depending only on the aggregate vector v has
the same attainable set on both sides. A nonlinear function of that
aggregate vector cannot distinguish the two models. This does not rule
out a chronological or actual-input-dependent analysis.

In the scan case, write F_N(S) for the minimum remaining fundamental
scan bill. Then F_N also satisfies the general full-acquisition Bellman
equation

    F_N(S) = min_(g notin S) [Q_N(S,g)+F_N(S+g N_0)],
    F_N(full)=0.                                        (WR4)

Indeed WR2 gives F_N(S)<=Q_N(S,g)+F_N(T) for every request, while the
fundamental requests are included in the minimization with Q_N=N-g.
This is an exact nonlinear completion-cost characterization. It is NOT
a closed-form, uniformly small or large estimate for F_N, and it does
not prove the outstanding all-size Pratt pass-count conjecture.

## WR4. Literal moves, comparisons, and scans

For a genuine entry array x, complete g-insertion performs exactly its
entry g-runner inversion count. Every possible inversion at distance
h=kg has h notin S, with at most N-h possible starting sites. Therefore

    W_g(x) <= Q_N(S,g),
    C_g(x) <= W_g(x)+(N-g),
    scans_g = N-g.                                      (WR5)

For a nonredundant step, g belongs to R(S,g), so Q_N(S,g)>=N-g.
Thus the original pass has TOTAL<=2Q_N+2(N-g)<=4Q_N.

All compiled gaps are multiples of g and the last is g. MR1 implies
that the macro has exactly the same ordinary output as the original
pass, and no greater actual successful-move count. On distinct ranks
there is even the exact telescoping audit identity

    W_g(x)-W_macro(x) = 2 sum_(macro swaps) b_swap >=0,  (WR6)

where b_swap counts intermediate sites on that SAME g-runner whose
keys lie strictly between the two exchanged keys at the swap time.
Each inverted transposition drops the g-runner inversion count by
1+2b_swap. This is an actual-history identity, not a sum of independent
entry maxima. Thresholded binary inputs have the same macro endpoint
by the same runner-set sorting argument; WR6 as written is for distinct
ranked keys.

Every compiled pass is truly fundamental. FS2 from
`scratch-root-oct28-fundamental-scan-dp.md` gives

    TOTAL_macro <= 3 B_macro = 3 Q_N(S,g).              (WR7)

The extra scans are nevertheless real. For example, from S0 a single
gap1 request has scan cost N-1, whereas its decreasing-all-holes macro
has scan cost N(N-1)/2. Thus actual comparisons and scans are not
preserved or pointwise improved by this compilation.

For the ORIGINAL reduced full word let Q=sum Q_N and B=sum(N-g).
Then B<=Q, and WR3 gives Q>=F_N(S0). Conversely, a scan-optimal
fundamental word has Q=B=F_N(S0). In particular

    F_N(S0) <= min_w (Q(w)+B(w)) <= 2 F_N(S0).          (WR8)

Allowing nonmatching full passes and charging bare pair-hole mass plus
their original scans therefore cannot improve the ASYMPTOTIC ORDER of
the best fundamental scan certificate. This conclusion holds without
knowing that order. It does not apply to packing-discounted hole prices,
joint constraints between entry inversions, or amortized actual moves;
those can be substantially smaller than bare Q. The subsequent all-size
example in `scratch-root-oct28-paid-joint-discount.md` proves that this
discount can grow even after every prefix acquisition, comparison, and
scan is paid. It compares different objectives on the same word and
does not contradict WR3's equality of minimum bare-ray prices.

The unrestricted final goal remains open. In particular Q is an upper
certificate for moves, so a lower bound on Q or on F_N must NOT be
reversed into a lower bound on actual moves of the original word.

## WR5. Independent finite audit

Run `python verify_root_oct28_weighted_ray_compiler.py`.
The checker uses repeated set closure, not the earlier bitset solver.
For N=2,...,15 it checks 1,206 states and 8,984 macros, including exact
scan equality, every chronological double/triple premise, exact final
closure, the nonlinear completion inequality, and agreement of TWO
independently specified Bellman recurrences at every state.

For N<=6 it additionally checks 26,492 literal permutation macros and
2,812 binary macros from actually executed prefixes. These verify exact
ordinary endpoints, actual move domination, the rank-surplus identity,
and the stated comparison/scan/TOTAL bounds. The saved JSON reports PASS.
These finite checks audit implementation and identities; WR1--8 are
proved above for all N, while no asymptotic estimate for F_N is inferred
from the finite optima.
