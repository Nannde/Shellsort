# Complete rank-balance variation gives static trace exactly2, for all inputs

2026-10-16. Root alone. Extends449's separated complete-core energy
calibration to EVERY complete-graph numeric rank arrangement and to
verified fixed initial components with shared global color words.
Uses393/395 complete-edge probabilities/Phi,405 fixed initial components,
449 actual shared-word innovation identity. Rational algebra, total
variation and finite martingale isometry are classical; no priority
claim. Not Lean-verified. No general FULL-macro or optimal Shellsort
asymptotic bound is established.

## The actual complete-EDGE law and ONE numeric rank path

Fix a complete bipartite min/max graph with P left and Q right slots,
distinct numeric keys, and uniform random independent EDGE order.
Equivalently each active edge has a unique color, and the full color
word is uniform before the input is executed. The two internal side
orders are arbitrary; only the joint numeric rank-side word matters.

Reveal actual numeric ranks from low to high. At a cut let p be the
number of unrevealed left keys (HIGH sources), q the number of
revealed right keys (LOW sinks). A left step deletes one source;
a right step adds one sink. Adjacent thresholds share ONE word.
Let mu_a be the expected signed matching-difference vector for rank a.

In a complete current pool, every active edge's future matching
inclusion probability is1/max(p,q): the final matching saturates
min(p,q), and uniform remaining-edge symmetry gives equal marginals.
There is no replacement by two independently resampled matchings.
Subtract the lower and upper probabilities on the SAME physical edges.

For a left rank step, p>=1:

    ||mu_L(p,q)||^2 = 1/q,                 p<=q,
                       q/[p(p-1)],        p>q,p>=2,
                       0,                 (p,q)=(1,0).       (1)

If p<=q, common-edge means cancel and q marker-row edges contribute
q*(1/q)^2. If p>q, the marker row has q entries1/p; each of the
(p-1)q common edges changes by-1/[p(p-1)]. Summing squares gives(1).

For a right step adding the marker sink:

    ||mu_R(p,q)||^2 = 1/p,                 p>q,
                       p/[q(q+1)],        p<=q,q>=1,
                       0,                 (p,q)=(0,0).       (2)

The same row/column subtraction proves this, including empty-side
cases. These are exact expected DIFFERENCE squares, not expected
gross recourse;449 demonstrated that those quantities can differ
by a harmonic factor at one rank.

## Static energy is exactly the variation of a bounded balance ratio

Define b(p,q)=min(p,q)/max(p,q), with b(0,0)=0. Directly from(1)/(2):

    ||mu_L||^2=|b(p-1,q)-b(p,q)|,
    ||mu_R||^2=|b(p,q+1)-b(p,q)|.                  (3)

Along the SAME actual input's rank path, p only decreases and q only
increases. Starting(p,q)=(P,0), the balance rises until p=q and
then falls to0 at(0,Q). It has just one peak. If every left key is
smaller than every right key, the path passes(0,0) and remains at
balance0. Otherwise the path must cross the diagonal at some p=q>=1,
so its peak is exactly1. Therefore for EVERY ordinary input,

    sum_a||mu_a||^2 = 0, if no cross-side inversion,
                         2, otherwise.             (4)

In fact p-q=P-a after revealing a ranks, so the unique balance cut
is precisely after the P smallest keys. Its positive size means
that at least one right key belongs to those P ranks, equivalently
there was a cross-side inversion. This proves the one-peak claim
without any assumption about the detailed rank interleaving.

This is an ALL-input all-P/Q theorem under the complete-EDGE law;
it does not assume separated halves, a particular rank ordering or
independent rank events. Internal side permutations merely change
which physical row/column carries each already-paid contribution.

## Joint innovation energy now has a complete ALL-input budget

395 proves actual complete-edge expected moves

    Phi(x)=sum_(left decreasing ranki,right increasing rankj)
                    1_{L_i>R_j}/max(i,j)<P+Q.

449's SAME-word martingale identity summed over all actual rank edges,
and(4), give EXACTLY

    E sum_a sum_t||Delta Z_(a,t)||^2
        =2Phi(x)-2*1_{there is a cross inversion}.             (5)

It is zero on a cross-ordered input; otherwise it is nonnegative and
strictly below2(P+Q)-2. This extends449's old separated-core formula
4m-2h_m-2 to all rank interleavings and rectangular pools. The actual
expected cost linearity itself was already395, not a new discovery;
the new content is the exact ALL-input static trace and its explicit
joint innovation budget. We do not rebrand the complete-edge cost
upper as a new Shellsort complexity bound.

## Exact transfer to fixed initial components, with colors shared globally

Consider a fixed properly colored fixed-role graph on one numeric
input under a uniform GLOBAL color word. Let its nontrivial INITIAL
available-inversion components be C_1,...,C_c. Suppose, in EACH fixed
component:

1. EVERY initial cross-side inverse pair between its endpoints is
   an available edge (405's local inversion-cover premise).
2. Those initially inverse internal edges have distinct colors within
   the component. The same colors MAY occur in different components.

Initially ordered edges stay ordered forever; all successful swaps
stay inside one fixed component, retaining its original key set405.
Within the component, all complete cross inversions are available
and have distinct colors. Restricting the ONE global color permutation
to these colors gives a genuine uniform EDGE order there; adding
the missing initially ordered complete edges changes no trajectory.
We have not recolored arbitrary active edges or resampled components.
Even if the same global color executes edges in several components,
their orders and costs can be perfectly correlated. Linearity of
expectation and the joint trace, not independence, justifies summing.

Using local relative ranks inside each fixed component, every actual
global rank edge belongs to one component; all other markers are inert.
Thus the exact complete theorem yields

    sum_a||mu_a||^2=2c,
    EW=sum_b Phi_b,
    E sum_a sum_t||Delta Z_(a,t)||^2=2sum_b Phi_b-2c.           (6)

The last quantity is strictly below2*activeEndpoints-2c when c>0.
This is a positive actual shared-WORD joint-energy theorem for this
verified input class. The eventual static roottrace upper remains
unknown for arbitrary full diagonal macro inputs whose components
have internal missing inversions or repeated active colors.

## An actual component-completion clock gives the conditional density

There is a stronger chronological consequence inside this verified
class. In any fixed initial covered component, the current inverse
graph is exactly the COMPLETE cross-side numeric inverse graph on
its retained key/position sets, with initially ordered pairs omitted.
It is connected whenever nonempty: for any two inverse edges, the
larger of their left values also forms an inverse with the other's
right endpoint, giving a connecting edge guaranteed by local cover.
Hence an original component may retire, but cannot split into two
nontrivial inverse components. Components never merge405.

Let c_t be the number of nonretired original components after the
ACTUAL exposed global prefix, W_t its actual moves. Let D be the
joint rank-by-edge difference matrix for the whole word, and
Z_t=E[D|F_t]. Its already executed entries are fixed; its future
entries live only on unprocessed physical edges. The two supports
are disjoint. By the all-input theorem applied conditionally to the
TRUE current numeric state, the future mean matrix has squared norm
2c_t. The past matrix has squared norm2W_t, since each actual edge
has exactly one high-rank +1 and one low-rank -1. Therefore

    ||Z_t||^2=2W_t+2c_t,                            (6a)
    E[||Delta Z_t||^2 |F_t]
      =2 E[fee_(t+1)+c_(t+1)-c_t |F_t].             (6b)

Each color makes at most one successful internal swap per original
component, because its initial inverse edges have distinct colors.
Every retiring component must make its final successful swap in
that event. Thus fee+c_next-c_current counts exactly the successes
in components that remain active after this event. It is nonnegative.
The conditional innovation density is twice the expected number of
these NONTERMINAL successes. There is exactly one terminal success
per original active component. This realizes(6)'s total energy using
the actual completion clock, without separate rank maxima or
component-word independence.

Equations(6a)/(6b) are not claimed on arbitrary colored components;
repeated internal colors may make multiple successes when a component
retires, and missing inversions can break the exact future trace.
Even in this class the density alone is a cost identity; the linear
upper follows from the already established complete Phi budget,
not merely from giving nonterminal swaps a different name.

## Both premises and the actual law matter

The complete graph's rank-balance proof does NOT license replacing
the true diagonal COLOR law by independent EDGE priorities. A literal
H3 FULL-macro counterexample to dropping the color premise is

    x=(3,4,0 |5,1,2), gaps3,4,5 once, uniformly ordered.

Its initial nontrivial inverse component is the COMPLETE K_(2,2)
on left positions0,1 and right positions4,5. Its four edge colors
are gaps4,5,3,4: the two gap4 edges share a real matching batch.
The binary middle threshold always finishes a two-edge matching,
but actual numeric traffic has additional within-class exchanges.
In word order (3,4,5),(3,5,4),(4,3,5),(4,5,3),(5,3,4),(5,4,3),
the actual moves are respectively2,2,2,2,2,4. Thus EW=7/3.
Direct exact averaging of the actual rank-edge difference vectors
gives squared row norms, in numeric-rank order0,...,5,

    (0,1/2,11/18,11/18,1/2,0).

Consequently the root trace and innovation are

    sum_a||mu_a||^2=20/9>2,
    joint innovation energy=2*(7/3)-20/9=22/9.      (7)

Local inversion cover holds; only distinct active internal colors
fails. This is a TRUE ordinary FULL-word example, not abstract
recoloring or a missing-edge counterexample. It does NOT disprove
a linear general static bound (20/9<2H here). Unique colors are
sufficient for the exact2-per-component formula, not asserted
necessary for every possible linear bound.

405's component cover alone gives a linear cost bound but permits
same-color internal batching and397 rebates; then mean-edge formula
1/max(p,q) need not hold. Conversely unique colors without the
component cover need not make current pools complete. Neither
premise may be silently dropped. Source/word/output law stays fixed;
this is not a uniform-INPUT average theorem.

The general FULL-macro static2H conjecture from449's unregistered
samples remains unproved. Its generic single-rank squared-mean<=1
analogue is also only a discovery observation, not a theorem here.
The result established in this note is complete-EDGE ALL-input(4)
and the explicitly certified component transfer(6). No conclusion
about arbitrary full schedules follows merely from these premises.

## Next actual research gate

The complete model's static trace is determined entirely by one
bounded balance excursion; all the complex recourse lies in the
shared-order innovation trace. A general graph needs an analogue
that incorporates444's actual elimination geometry,397 missing-edge
export/batch rebates and terminal reserve. Missing edges and shared
color batches are exactly the two premises exposed by this proof,
not free lower-order perturbations. General joint bounds, paid prefix,
whole-tail regeneration, all atoms/rank-residue congestion, arbitraryN,
deterministic ALL-input word selection and comparison scans remain
unfinished. Main matching and secondary uniform ORIGINAL INPUT
expected TOTAL NlogN remain OPEN/ACTIVE. New not Lean-verified.

Final independent audit:559256 literal complete/shared-color word
histories;1754 ALLordinary rectangular inputs with10132 per-rank
mean-norm/balance checks;12854 complete side-rank words;150 larger
rank-interleaving diagnostics;15306 full-prefix joint martingale
checks/20 isometry crosschecks,24200 exact actual prediction/completion
clock checks and15296 conditional nonterminal-success densities;
60 shared-global-color component transfers,56 literal FULL standard
Shellsort complete-core embeddings,2 separate transfer-premise
rejections and2 UNKNOWN-without-energy limits. All final runs passed.
An initial unregistered boundary fixture assumed its two binary
matches equaled numerical moves; literal standard gates exposed extra
within-class exchanges in one word, correcting EW from2 to7/3 and
innovation from16/9 to22/9. Static20/9 and the color-premise failure
remain true. The final driver checks all six numeric word costs and
all squared rank-row norms. No failed run is passed evidence; no old
frozen driver/source was modified or rerun. The all-size proof uses
exact complete means, the one-peak balance path, fixed-component
premises and449's conditional isometry, not finite extrapolation.
