# A same-original-input reverse construction for arbitrary fixed gap words

2026-10-27. Lower-bound continuation, unregistered and not Lean verified.
This is an exact all-word common-source certificate and a quantitative
occupation interface, not the final asymptotic lower. The full matching
inverse fiber is ALREADY the old scratch-root-matching-inverse-fiber-2cnf.md;
this note does not repackage that encoding or rerun its validator.

## RU1. Arbitrary gap orders, repetitions and complete insertion

Fix ANY finite input-independent wordQ and lengthN. It need not be
parent-ready, monotone or short. Discard vacuous gaps and all occurrences
of a gap after its FIRST occurrence only for the reverse construction;
those actual original passes remain in the forward cost record. They
are move-inert because full insertion retains previously held orders.
A complete sorting word contains1; trim no actual scans in this note.

Start from the final identity permutation and inspect distinct gaps in
REVERSE original order. At current gapg choose ANY physical matching
whose edges are(i,i+g) with currentvaluesa,a+1 in that ordered direction.
Reverse those pairs. The choice can depend on the already reconstructed
future, which is a deterministic OFFLINE construction of the original
input, not adaptation by the sorting algorithm on its actual input.

Swapping adjacent NUMERIC labels changes only the comparison between
those exact two original keys. Hence one chosen reversal changes the
physical order predicate only at the physical pair of distanceg. All
other retained gap orders remain true. After any disjoint matching of
such reversals, its forward completeg-pass returns EXACTLY the previous
array and executes exactly those unit-span successes. It cannot create
other successes, since each such unit numeric exchange leaves all other
pairwise comparisons unchanged.

Induct through the entire reverse word. The final reversed arrayx is ONE
ordinary permutation. Replaying the ENTIRE original word, in its original
order with repeats, makes precisely the prescribed successes and sortsx.
Every success has numeric span1, so the exact ordinary inversion drop is1:

    W_Q(x)=Inv(x)=sum_(all chosen reverse matchings)|M_t|.  RU1

All mandatory scansB_Q=sum_(g in originalQ)(N-g)_+ and all actual root
comparison continuations remain in the replay. No scale input is chosen
independently, and no move count is transferred to a differently ordered
word. This construct is valid even when the original passes are not
matching on OTHER inputs.

## RU2. Complete characterization of the pure-unit source class

Conversely take any ordinary input whose complete actualQ-history has
ONLY global-numeric-unit successes. A completed g-pass cannot have one
key participate in two such successes. If its runner insertion swapped
adjacent numericA>B, the earlier runner prefix is sorted, and its next
predecessorC<A must satisfyC<B becauseA=B+1. The insertion therefore
stops; similarly no later insertion can moveA orB again through an
adjacent-numeric success without changing their ordering against a
third value, which a unit swap cannot do. Thus its successful edges are
a physical matching. (Equivalently, each successful key pair is the
only comparison changed by its exchange.)

Reverse those actual pass matchings. At each reverse step the source
meets exactlyRU1's adjacent-numeric eligibility. Hence RU1's reverse
branches enumerate ALL pure-unit original inputs, not a relaxed set of
feasible independent snapshots. Distinct branch histories cannot yield
the same original input: the fixed forward insertion execution recovers
the history uniquely.

This characterization does not extend to arbitrary mixed-span success
preimages. Those are covered by the old 2-CNF model when the true2g/3g
matching premises hold. Dropping its implication-compensation closures
and keeping only individually admissible swaps is FALSE, because two
simultaneous inverse swaps can restore an old order that either single
swap violates. The failed new independent-set prototype was removed
when root identified its exact old2-CNF correction.

## RU3. A single original-input law and exact occupation payment

At any reverse stateY and gapg letE_g(Y) be the eligible edges above.
Its physical graph is a union of PATHS: it is a subgraph of disjoint
physicalg-runners, and each edge joins increasing adjacent numeric ranks.
Choose a matching with conditional probability proportional to
lambda^|M|, for any predeterminedlambda>0. Use this same rule successively
in reverse across the WHOLE word. This defines ONE fixed original-input
lawmu_Q on the RU source class; it does not independently resample a
forward input at every scale or pass. The probability of an originalx
is the product of its actual reverse conditional probabilities.

For a matching Gibbs law on a path graph, letp_e be an edge's inclusion
probability. The exact conditional occupancy identity implies

    p_e=lambda*Pr(e absent and all neighbors absent)
       >=lambda[1-p_e-sum_(f neighbor e)p_f].

Summing, each edge has at mosttwo neighbors, hence

    E[|M| |Y,g]>=lambda |E_g(Y)|/(1+3lambda).

Tower expectation andRU1 give the all-word SAME-INPUT lower

    E_(x~mu_Q)W_Q(x)
       >=lambda/(1+3lambda) sum_t E|E_(g_t)(Y_t)|,
    max_xW_Q(x)>=E_(mu_Q)W_Q(x).                     RU3

Forlambda2 the explicit multiplier is2/7. Local partition functions and
conditional occupancy can be calculated by the standard two-state path
matching recurrence; no enumerated full-array Gibbs sampler is needed
to sample this law. It still requires a quantitative lower on the REAL
reverse contact occupation. Replacing itsY_t by separate worst states
would destroy the original-input quantifier and is not permitted.

## RU4. Why this class alone cannot close the final lower

The old S-unit support/codegree theorem in the October19 unit-pool route
already gives O(N) moves for a wholly global-unit history on the2,3-smooth
support, for arbitrary prefix order. Consequently RU1--3 alone cannot
prove a universalOmega(Nlog²N) lower: Pratt is an allowed word whose
hard AW source necessarily uses mixed spans. This is a source-class
boundary, not an all-word upper or evidence that the main lower is false.

RU3 can combine with input-independent scan costs for many-pass branches,
but it is not valid to import the large-pass comparison branch into
moves. Poonen's universal comparison lower remains
Omega(N(logN/loglogN)²), and his one sparse-window construction is not a
common source carrying the sum of all chosen windows. The manuscript's
r^-2 inversion-density loss and large-first-generator applicability
condition are distinct issues. Plaxton--Suel's author manuscript gives
a different combinatorial template/OR-shift construction with a stronger
short-word exponent constant, but likewise selects ONE sparse stage;
it does not supply the missing all-stage common input by itself.

Primary papers read for this continuation:
BjornPoonen, The Worst Case in Shellsort and Related Algorithms,
https://math.mit.edu/~poonen/papers/shell.pdf ,Sections9--10;
C.G.Plaxton andT.Suel, Lower Bounds for Shellsort,
https://research.engineering.nyu.edu/~suel/papers/shell2.pdf ,Sections3--4.
The classical results are not claimed as project progress.

## Fresh independent all-unit verification

scratch-agent-oct27-joint-geometry-reverse-unit-fibers.py constructs actual
ordinary inputs viaRU1, then replays the ORIGINAL complete insertion
word, including all repeats/vacuous requests and actualC/scans. For112
arbitrary words throughN8, it independently enumerates ALL original
permutations, classifies their actual all-unit histories, and checks
that their entire input set and maximumW equal the reverse enumeration.
17801 all-unit original sources across these112words agree exactly.
The selected exact witnesses total610moves,1561comparisons,1301scans.

Larger same-input greedy witnesses throughN1024 are saved with full
original arrays and originalword types in the separate audit. They are
attained lower certificates, not asymptotic estimates. E.g.N1024 full
descending support has one actual all-unit witness with134950moves,
590049comparisons,523776scans; a random support order can have much less
pure-unit traffic, and no universal rate is inferred from this example.

The separate audit is
scratch-agent-oct27-joint-geometry-reverse-unit-fibers-audit.json.
No old inverse2CNF validator was rerun and no shared index/handoff/goal
or Lean source was changed. Main final all-schedules matching lower
remains active. The next necessary extension is compatible MIXED-span
reverse population or a new multiscale input construction with its
external transport paid, rather than more pure-unit experiments.
