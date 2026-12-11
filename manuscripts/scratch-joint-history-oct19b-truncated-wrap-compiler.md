# Actual truncated one-dimensional wrap compilation

2026-10-19. A replacement actual whole history for the ternary-wrap
construction of `scratch-joint-history-oct19-ternary-wrap-lineages.md`.
This pays every nonmatching event and leaves only matching short tubes.
It does not yet improve the unrestricted whole-word asymptotic order.
The ordinary inputs, original numeric ranks, and all insertion scans
are retained throughout.

## TC1. Coherent bounded-size lineage dictionaries

Fix a largest dyadic modulus Q=2^H appropriate to the actual length N.
Draw one initial list of independent uniform residues a_i modulo Q.
For q=Q/2^s define

    r_i(q) = 3^(-s) a_i modulo q,
    g_i(q) = q+r_i(q),
    D(q)   = ceil(C log(8q)).

Use only indices i<=D(q). At every fixed q these residues are uniform
and independent. The ordinary character concentration bound and a
union bound over characters and dyadic q show, for a sufficiently
large absolute C, a positive probability that every active dictionary
has all nontrivial empirical Fourier coefficients of magnitude at
most 1/2. The sum of the failure probabilities is bounded by
sum_q 4q exp(-cD(q)), which can be made less than one. One can take
the lexicographically first complete initial array satisfying the
finite collection of tests. This defines a deterministic word before
the input is known.

Because D(q)<=D(2q), every retained current index has an actual retained
parent at the preceding scale. Writing a=g_i(2q) and g=g_i(q),

    3g=a+m q,                 0<=m<=3.                 TC1

The nonnegative range follows from a in [2q,4q), g in [q,2q), and
divisibility by q. Thus once q itself is acquired, 3g is genuinely
held through a positive sum of already acquired orders. Every positive
multiple of 3g is held as well. Repeated residues are harmless inert
requests, and multiplicity remains legitimate in the spectral test.

This coherent-prefix selection is the root's October19 construction;
it resolves the thinning issue in TW2 without arbitrarily discarding
members from a certificate or resampling a current dictionary.

## TC2. A short tube may have one honestly nonmatching boundary

At stage q first execute the complete q-pass. Its entry footrule
satisfies F<=C_0 N q from the preceding actual Fourier checkpoint
(and initially from q being comparable with N). The direct first-
moment pass bound FM1 pays this entire anchor by O(N), including any
nonmatching participation. It produces the actual held q order.

For each requested g=g_i(q), put

    J(q)=ceil(log_2 D(q)),       M(q)=2^J(q).

Execute the literal complete standard insertion passes

    Mg, (M/2)g, ..., 2g, g.                            TC2

Delete vacuous gaps >=N and any genuinely already-held gap, or keep
the latter as an inert pass if convenient. The only nonmatching pass
that has not been justified away is the boundary Mg. Every smaller
c=2^j g has its 2c-pass already completed or vacuous, and 3c is held
by TC1. Therefore each such lower pass is genuinely matching.

All TC2 passes are multiples of g and the block ends in g. Its exact
output on its ACTUAL entry is the direct g-sort Q_g x. No new favorable
input or separately optimized reference is introduced. Inverted swaps
preserve the global entry bound F<=C_0Nq at every intermediate state.
FM1 therefore pays the boundary by

    W_(Mg) <= 2F/(Mg) <= 2 C_0 N/M.                  TC3

If Mg>=N there is no boundary event; the first surviving lower pass
has its doubled gap vacuous, so it is still genuinely matching.

There are D(q) requests and M(q)>=D(q). Thus ALL genuinely nonmatching
boundary successes in one stage cost at most 2C_0N. Together with the
actual anchor passes, every nonmatching success in the ENTIRE word is
paid by O(N log(2N)). No conductor cutoff, unpaid far acquisition, or
exponential tail is needed for this statement.

## TC3. Every main checkpoint and direct move domination survive

TC2 finishes at exactly the direct main g-pass output. Induction over
the actual request order shows that every main-call boundary agrees
with the original ternary-wrap main word. Its retained q and selected
g orders therefore supply the same Fourier height and displacement
checkpoint for the next dyadic scale. In particular the first-moment
entry cap used in TC3 is paid by the same original input history.

For any nondecreasing phi(delta)>=0, the actual weighted runner-
inversion argument ST6 gives

    sum_(TC2 successes) phi(original numeric span)
      <= sum_(direct g-pass successes on its same entry) phi(span).

For phi=1 this proves whole move domination by the direct main word.
For threshold indicators it proves simultaneous original numeric-span
tail domination. The endpoint agreement is essential when summing
across main requests; arbitrary independent direct-g entries are not
being used.

Consequently, writing V for all matching successes in the lower
one-dimensional tubes,

    W_truncated_wrap <= C N log(2N)+V.                TC4

The residual support is exactly 2^j g_i(q) with j<J(q), rather than
an independently populated two-dimensional 2,3-smooth parent cone.
Each success remains attached to its actual main lineage and stage.
Relations TC1 deliberately couple different stages. Old independent-
mixer relation exclusions and codegree claims do not transfer to
this support automatically.

## TC4. Full costs are still distinct from the move reduction

The word sorts: the actual q anchors eventually include 1. Each main
block has J(q)+1=O(1+loglog(8q)) formal passes. All actual scans satisfy

    B <= N sum_q [1+D(q)(J(q)+1)]
      = O(N log^2(2N) [1+loglog(8N)]).                TC5

Complete insertion gives C<=W+B. Thus TC4 alone cannot yield an
improved comparison or total bound: the helper scans in TC5 exceed
the direct main word's O(N log^2N) scan baseline. Even an improved
move bound on this compiled word would have to be reported separately
unless those scans are paid or the compilation is redesigned.

The direct first-moment bound W_g<=2F/g<=C N and the exact-output
domination show that its proved whole move upper is still
O(N log^2(2N)). The new constructive reduction is a single actual
history with every nonmatching event prepaid at O(N logN), coherent
shared parent ancestry, and a remaining purely matching one-
dimensional tube problem. Paying that actual remainder jointly across
lineages and scales, together with a legal scan-saving construction
when comparisons are claimed, remains required for a final advance.

## TC6. Uniform stage codegree can coexist with all shared lineages

Choose one sufficiently large ABSOLUTE dyadic cutoff q_0. In addition
to the Fourier gates of TC1 impose the following finite test at every
active q>=q_0. In a signed relation of at most four terms from

    R_q={2^j g_i(q): i<=D(q), 0<=j<J(q)},

group coefficients by the original lineage index i. Forbid the
relation if at least one grouped coefficient is nonzero and at least
two distinct indices occur with nonzero coefficients. A relation with
only one nonzero grouped coefficient is impossible, since its core
g_i(q) is positive. Thus the allowed relations have every grouped
coefficient zero, or are wholly inside one core tube.

Here is a direct simultaneous existence proof, independent of any old
DE support exclusions. At one fixed q the g_i(q) are independent
uniform integers in [q,2q). For a specified signed term tuple having
nonzero grouped coefficient c_i, condition on all other g values. The
equation c_i g_i = fixed integer has at most one admissible value of
g_i, so its probability is at most 1/q. This remains true when c_i
is even or large; the equation is an INTEGER equality, not a modular
one. There are at most

    sum_(ell=1)^4 [2D(q)J(q)]^ell
       <=C [D(q)(J(q)+1)]^4

term tuples. Repetitions and signed cancellations are included, so
the test also excludes duplicate cores and duplicate mixed-core gap
descriptions. Its failure probability is therefore at most

    C [D(q)(J(q)+1)]^4/q.                            TC6

Since D(q)=O(log q) and J(q)=O(loglog q), the sum of TC6 over dyadic
q>=q_0 tends to zero as the absolute q_0 grows. Choose q_0 so it is
less than 1/4. Choose the fixed Fourier concentration constant C in
D(q) large enough, then enlarge q_0 again if necessary, so all Fourier
failures together have probability less than 1/4 as well. Their
intersection has positive probability for EVERY finite N. Select the
lexicographically first initial array in the intersection.

No independence between different stages was used. Each retained
prefix at a current stage remains the coherent prefix of the SAME
initial array, so TC1 and every free retained 3-parent remain valid.
Only same-stage four-term relations have been tested. In particular
cross-scale TC1 relations have neither been excluded nor hidden.

For q<q_0 one may omit all mixers and finish with the complete 1-pass.
At that point F<=C Nq_0 on the actual input, so FM1 pays the ENTIRE
finishing pass by O(N), with an absolute constant depending on q_0.
If there was no active stage, N is bounded by a constant multiple of
q_0 and the same conclusion follows directly. Alternatively all the
finitely many small-scale anchor passes can be retained and paid.
This is an absolute finite tail, not a cutoff growing with N.

At the top stage take q comparable with N and 2q>=N. Its would-be
old parents can be regarded as vacuous orders in [2q,4q); more
directly, every 3g>=3q>=N is vacuous. No unpaid initial parent array
has to be acquired.

## TC7. The actual unit fee is shared over the whole word

The stage graph with physical distances R_q has codegree at most4.
For two distinct sites, comparing any two two-term signed distance
representations of their difference gives the four-term test above.
If different cores occur, their grouped coefficients must all cancel,
so there is only one mixed-core unordered representation (at most
two physical common neighbors). Otherwise every representation lies
inside one fixed core tube.

Inside one core divide by its g_i. A positive integer D has at most
one unordered representation D=2^a+2^b and at most one unordered
representation D=|2^a-2^b| with a!=b. For a difference, the smaller
exponent is exactly v_2(D) and the other is determined. For an
unequal sum the same argument uses its smaller exponent; for an
equal sum D is a power of two and the exponent is again determined.
A sum supplies at most two interior common neighbors and a
difference at most two exterior ones. This proves codegree<=4,
uniformly in q, D(q), J(q), N, and the actual input.

Apply the actual moving-rank-cache argument ST4 SEPARATELY to each
stage. Let H_q count its prepaid anchor and boundary successes, U_q
the remaining matching global-numeric-unit successes, and V_q all
remaining matching nonunit successes. Partition the FIXED original
numeric ranks into intervals of a sufficiently large absolute size K
under one uniform integer shift. Every real crossing success edits
the corresponding physical cache; the expected edit count is at most

    U_q/K+V_q+H_q.

Each lower gap is executed at most once and matching, hence every
physical edge charged by U_q is used at most once. The codegree4
edge-cache inequality gives

    U_q <=C sqrt(K)[N+2(U_q/K+V_q+H_q)].

Choose the fixed K sufficiently large and absorb the U_q term. This
proves U_q<=C'(N+V_q+H_q). All original events, including nonmatching
boundary microsteps, are retained when determining membership edits.
No boundary permutation is reset and no unit subsequence is executed
in isolation. The fresh N appears ONCE per actual stage, so its sum
over the O(logN) stages is O(NlogN), which is an already acceptable
whole-history fee. There is no need to assert global cross-scale
codegree to remove this harmless overhead.

Combining TC3 with this inequality gives on the ONE actual input

    W_truncated_wrap <= C N log(2N)+C sum_q V_q.        TC7

Thus the coherent ternary-wrap construction, despite its deliberate
cross-scale parent relations, has a genuine mixed unit payer. This is
a new actual word with its own proved stage tests, rather than an
assumption that independent-mixer DE8 survives a changed support.

## TC8. Its unpaid nonunits can also be restricted to the premature thin core

The Fourier checkpoints used here are exactly the premises of DE3's
binary area bound and DE6's ordinary displacement moment. At stage-q
entry they give, on this actual input, simultaneously

    M_tau<=Cq^2 for every original numeric threshold tau,
    Q_rank<=C Nq^2.

These bounds persist during all inverted exchanges. Every actual
helper gap is at least its requesting q. Each success of span delta
therefore drops Q_rank by 2g delta>=2q delta. For fixed epsilon>0,
ALL events in the word with delta>=epsilon q have actual total count
O(Nlog(2N)/epsilon).

Likewise the exact midpoint potential RT2--RT5 applies without any
support-independence assumption. For a numeric rank-tree level K,
the stage bill of events crossing one of its aligned midpoints is
at most C Nq/K. Summing actual dyadic q<=K gives O(N) per rank level,
hence O(NlogN) for all events whose original numeric-pair LCA
halfwidth K is at least their requesting q. Parent events retain
their requesting stage; they are not relabeled by 2^j q.

Add these already paid events to H_q in the cache proof, retaining
each as a real membership-edit hook. For fixed epsilon the complete
move reduction becomes

    W_truncated_wrap <= C_epsilon Nlog(2N)+C V_thin,    TC8

where V_thin counts only actual matching lower-tube successes with

    q>=q_0,  physical gap 2^j g_i(q), j<J(q),
    2<=original numeric span<epsilon q,
    original numeric-pair LCA halfwidth K<q.

Every event belongs to the same coherent actual history and keeps
its TC1 retained-parent lineage. Its remaining giant mesoscopic
traffic and the full scan issue of TC5 are still unpaid. TC8 is a
positive whole-history reduction for a different executable support;
it is not an unrestricted asymptotic upper improvement or a stopping
result.

Fresh independent `scratch_joint_history_oct19b_wrap_compiler_probe.py`
finished with1,600 ordinary histories,9,360 complete stages,82,400
genuinely lower matching passes,35,200 boundary passes,59,611 lower
matching successes and228,351 total successes, terminal0. The literal
standard insertion runner verifies retained3-parents, actual2/3
deadlines at every lower pass, persistent footrule, each honest
boundary's FM1 price, exact direct-main-call endpoints, pointwise
move domination and the true sorted endpoint. Finite tuples are
random discovery models rather than astronomical Fourier-certified
dictionaries; the all-size root selection and price arguments above
are separate. No old verifier or frozen registration was imported or
changed.
