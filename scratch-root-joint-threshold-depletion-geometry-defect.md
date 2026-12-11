# Joint harmonic threshold depletion isolates the missing-edge defect

2026-10-14. Root alone. Exact structural identities and a deterministic
matching inequality; not a bound on accumulated geometry debt. Not
Lean-verified. Uses395's proved complete-graph Phi/Bellman identity.

## A second, genuinely joint representation of Phi

On P left and Q right slots with N=P+Q distinct ranks0,...,N−1, let
ell_n be the number of left keys below n, for1<=n<N. At threshold n,
the number of HIGH left sources is p_n=P−ell_n and the number of LOW
right sinks is q_n=n−ell_n. Put

    c_n=max(p_n,q_n)=max(P,n)−ell_n,
    b_n=|P−n|.

The minimum possible c_n at that same numeric threshold is b_n.
If h_r denotes the harmonic number and h_0=0, then exactly

    Phi(x)=sum_(n=1)^(N−1) [h_(c_n)−h_(b_n)].

Proof: the rank-side word with all left keys below all right keys has
ell_n=min(P,n), so every difference is0, as is395's weighted inversion
area. Interchanging adjacent rank labels RL into LR increases only
ell_n at the intermediate threshold; the decrease of this harmonic
formula is1/c_n=1/max(p,j), the exact395 curl. Adjacent interchanges
connect all side words, proving equality for every input. No separate
rank maxima or independently selected threshold states are summed.

## Exact fees for one swap and a whole physical matching

For a successful edge e exchanging left rank a with smaller right
rank b, the count ell_n increases by1 exactly when b<n<=a. Thus its
individual Phi drop, evaluated at the SAME pre-pass input, is

    delta_e(x)=sum_(n=b+1)^a 1/c_n(x).

Every denominator here is positive, since the edge itself supplies
both a threshold source and a sink. This is exact even when the
physical edge is unavailable in the macrograph: delta_e denotes the
hypothetical complete-graph swap only for the subsequent comparison.

For ANY physical matching S of currently successful edges, let

    t_n(S)=#{(a,b) in S:b<n<=a}.

All those endpoints are disjoint, so their simultaneous swaps give
ell'_n=ell_n+t_n. Also t_n<=min(p_n,q_n)<=c_n, and c_n−t_n>=b_n.
Hence the actual joint drop is exactly

    Delta_S Phi=sum_n [h_(c_n)−h_(c_n−t_n)].

The sum of individual drops is sum_n t_n/c_n. Therefore the batch
rebate is explicitly

    R_S(x)=Delta_S Phi−sum_(e in S)delta_e(x)
          =sum_(n:t_n>0) sum_(r=0)^(t_n−1)
                [1/(c_n−r)−1/c_n] >=0.

Parallel successful gates can only INCREASE the drop relative to
separate pre-pass swaps; they never reduce it. R=0 exactly when
every threshold is crossed by at most one successful edge. A crude
useful lower is R>=sum_n t_n(t_n−1)/(2c_n²), by bounding each r-term
below by r/c_n²; terms with t_n=0 are omitted.

This is a deterministic all-size inequality for any matching, not
an expectation argument and not a statement about sequential swaps
which share endpoints. The latter need their current states updated.

## Actual COLOR drift separates available edges and batch rebates

At a current actual macro state x, let I be its inverted AVAILABLE
chain edges (i<=j), and J all inverted complete-graph edges which are
UNAVAILABLE (i>j). Let C be its currently active colors, and S_d the
successful matching of color d. These S_d partition I.

395's complete-edge Bellman equality says

    sum_(e in I union J) delta_e(x)=|I|+|J|.

The exact simultaneous-matching identity above then gives

    sum_(d in C) [|S_d|−Delta_(S_d) Phi]
      =sum_(e in J)[delta_e(x)−1]−sum_(d in C)R_(S_d)(x).

Call the right side G(x). This isolates the signed missing-edge
contribution and the nonnegative compensation from batching. It
does not upper-bound the missing-edge contribution by its positive
terms: negative terms are genuine cancellation within the SAME state.

At any exposed actual color history, processed colors contain no
current inversions (left values have fallen, right values risen),
and currently inactive colors stay inert. Consequently the next
effective color is uniform in C, retaining every background gate.
If C is nonempty, the exact conditional payment deficit is

    D(x)=E[fee−Phi(x)+Phi(x_next) | current history]=G(x)/|C|.

For C empty define D=0. Summing until the actual macro process finishes
gives, along ONE input and its actual shared random color word,

    E_COLOR W=Phi(x_0)−E Phi(x_T)+E sum_(effective events)D(x_t).

At termination Phi can be positive: it also counts inversions on
unavailable edges. That terminal reserve MUST remain in the signed
identity. Dropping it while independently upper-bounding missing-edge
exports may lose precisely the cancellation needed for a linear sum.

The bound Phi(x_0)<2H is already proved by395. The still-unproved
joint gate is a suitable O(H) upper on

    E[sum_t D(x_t)−Phi(x_T)].

This gate is exactly equivalent to a linear general macroband mean,
not an independently easier replacement for the research objective.
Its value is the explicit formula for D: a future potential can try
to amortize unavailable-edge exports against real batch rebates and
terminal reserve, without replacing each threshold by its worst input.
No accumulated-debt estimate is asserted here.

## Calibrations and proof boundaries

For395's odd/even paired input, only diagonal0 succeeds. Its exchanges
are between adjacent numeric ranks, so the threshold intervals are
disjoint and R=0. The entire shortfall H−DeltaPhi is therefore exactly
the signed unavailable-edge contribution. This locates the source of
that counterexample: a loss from parallel swaps is absent.

For a half-rotation with diagonal0 applied first, all H exchanges cross
many common thresholds, so its batch rebate is large and positive.
Both examples are actual finite numerical histories. Neither implies
that rebate always compensates the unavailable-edge export in an
arbitrary state or over arbitrary subsequent colors.

The verifier independently uses direct weighted inversion Phi, the
threshold formula, literal swaps and insertion passes; it tests every
bounded successful matching and explicit conditional color suffixes.
All-size proofs use the threshold identities and395's complete-edge
Bellman law. Main worst-case matching and secondary uniform-INPUT
expected TOTAL NlogN remain OPEN. Current probabilities are WORD
probabilities, and actual dense scan cost remains paid.

Completed independent audit:1010 complete numeric threshold states,
8197 small successful matchings,746 current-state color-defect identities,
4370 complete small numeric/color histories,8129 conditional active-color
laws,746 full-input signed telescope identities and80 larger bounded
states. Thirty paired/rotation calibration parameters independently
locate zero versus positive batch rebates. All checks completed exactly.
