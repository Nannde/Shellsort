# Fixed initial inversion components localize the joint color budget

2026-10-14. Root alone. All-size extension of402 and a localized
signed-defect identity for arbitrary fixed-role proper-colored graphs.
Not Lean-verified. Current-component repricing from404 is not used.

## The partition is analytical and comes from ONE actual entry state

Fix one input x_0 and a fixed bipartite properly colored comparison
graph G; uniformly permute its colors once. Let K_0 be the graph of
initially inverted AVAILABLE edges. Partition its nontrivial connected
components as C_1,...,C_s, ignoring isolated vertices. This does not
choose a new comparison graph based on the input: it partitions the
state only for analysis. The actual algorithm continues executing its
original fixed color word with all its gates.

Each physical left value only decreases and each right value only
increases. Hence an initially ordered available edge stays ordered,
and the current inverse graph is a subgraph of K_0. All successful
exchanges have both endpoints in ONE fixed C_b; no key can leave
its original component. An isolated entry key never moves. Even when
a current component splits or loses active vertices, we KEEP the
entire original endpoint set and its local numeric key set for this
budget. This avoids charging a new normalization at every split.

For each C_b sort its actual left values decreasing and right values
increasing, and define its complete-graph Phi_b with weights1/max(p,j)
as in395. Put

    U(x)=sum_(b=1)^s Phi_b(x restricted to C_b).

At every history U is computed on those SAME fixed endpoint sets.
It is nonnegative, and U(x)<sum_b |C_b| whenever some component is
nontrivial, by395's linear complete-graph ceiling. Large rank pools
outside these components do not enter its local denominators.

## Componentwise inversion cover, weaker than global cover

Assume that for every b, ALL initially inverted cross pairs whose
endpoints lie in C_b are available in G. There is NO hypothesis on
missing inversions between different C_b or between components and
isolated keys. Such pairs cannot become actual successful gates:
if available they would have joined K_0's components at entry.

The component's available-edge process inherits proper colors. Some
of its edges or colors may initially be inert, and several different
components may use the SAME color; no independence is assumed or
needed. Conditional on a full exposed global history, the next color
is uniform over the same global remaining list. Within each component,
every current cross inversion is available and unprocessed, by402's
cover invariant. Thus its full-edge Bellman sum and actual matching
rebate give conditional zero drift for fee+Phi_b+rebate_b.

Sum over b in the SAME global round. Let B be the sum of ACTUAL
batch rebates evaluated with these fixed local component denominators.
Then paid W+U+B is a martingale. Terminal U=0 under componentwise
cover, whether or not the full array is sorted. Therefore EXACTLY

    E_COLOR W + E_COLOR B = U(x_0),
    E_COLOR W <= U(x_0) < sum_b |C_b| <= P+Q.

The P_b,Q_b rectangular395 maxima may be summed as individually valid
uppers on this ONE entry partition; no independent input maximizers
are asserted attained. Edge/color feedback is not frozen. No random
word is separately selected for different components.

This strictly extends402: global missing inversions can persist between
entry components without affecting either actual cost or local cover.
For standard H-macro inputs the same conclusion uses literal complete
insertion passes H+d (chains of length at most2); complete sorting
of the two halves or the full input is not inferred.

## A strict, ordinary macro example

Take H=3 and

    x=(1,2,4 |5,0,3).

The initial available inverse components are {L_0,L_1,R_1} and
{L_2,R_2}; L_2>R_1 is an UNAVAILABLE inverse between those components,
so402's global cover fails. Each component is locally inversion-covered.
Their local Phi values are3/2 and1, hence U=5/2. Each selected color
has at most one successful gate per fixed component, so every local
rebate is0 and E_COLOR W=5/2 EXACTLY. The global complete Phi is7/3.

This explains a previous finite EW/Phi ratio15/14 without pretending
that the missing cross-component inverse itself had to be priced by
the true component process. A fixed partition removes that irrelevant
global normalization while preserving joint local rank coupling.

403's active complete component plus isolated external rank pools also
satisfies this localized theorem and recovers its <2m actual budget.
404's connected bridge construction does not: its M m missing U--R
inversions lie INSIDE the single initial component, so they remain a
genuine debt rather than disappearing from the hypothesis.

## Exact localized defect for arbitrary inputs, without the cover assumption

Keep the same fixed entry components but allow unavailable internal
inverse pairs. At current x let I_b be current inverted available
edges within C_b, and J_b its current missing COMPLETE inverse edges.
Let delta_e^b be its single-edge Phi_b drop. For color d denote the
component's actual successful matching S_(b,d), its batch rebate
R_(b,d)>=0, and define the signed internal export

    X_b(x)=sum_(e in J_b)[delta_e^b(x)−1].

Complete395 Bellman and397's matching identity give

    sum_(global remaining colors d)
        [fee_d(x)−U(x)+U(T_d x)]
      =sum_b X_b(x)−sum_(b,d) R_(b,d)(x).

Every processed color has no current inversion and zero contribution.
For r global remaining colors, D_fix is the right side divided by r.
Summing over the actual full color history gives

    E_COLOR W = U(x_0)−E U(x_T)+E sum_globalrounds D_fix(x_t).

The only remaining missing-edge terms are INTERNAL to initial
components. Missing pairs between distinct components are not included,
and can be arbitrarily numerous without changing the identity. This
is an exact localization of397's signed debt, not its O(P+Q) bound.
Both negative exports and the terminal local reserve stay in the formula.

An effective-color version divides by the CURRENT global active-color
count instead of r and sums only effective events. One must not
independently divide each component's export by its own active-color
count in a shared global round; the probabilities are different.
For a given fixed component considered alone, uniform relative word
restriction is valid, but the global identity uses one common law.

## Stopping-time use without free arbitrary repricing

At an exposed stopping-time prefix the unprocessed colors retain a
uniform conditional order. Its current available inverse graph again
has immutable future components; processed edges are now inert. If
each CURRENT component satisfies local inversion cover at that prefix,
the same proof bounds CONDITIONAL future cost by the sum of its local
Phi values (<current active endpoint count).

This is a valid conditional remainder certificate. Restarting such
certificates at many prefixes and adding their prices is not justified:
404 showed component repricing can produce an unbounded coefficient
requirement. This theorem supplies a bound at ONE actual entry state
or stopping-time state, and the localized defect for its fixed partition.
A global proof must still pay whatever work precedes the certificate
or creates its cover condition.

## Independent verification and full-objective boundary

The new verifier uses direct numerical components at entry, then keeps
their vertex sets fixed through every word. Weighted-pair local Phi
and literal standard insertion separately check the cover martingale,
actual batch rebates and general signed internal-defect telescope.
Shared colors across components are retained in every numeric run.
No old source, optimizer or frozen verifier is imported.

The theorem gives a broader genuine random-COLOR linear subclass and
an exact remaining debt interface. It does not prove general macro
linear expectation, cross-band transfer, or a deterministic word
which is good on all inputs. Main matching worst-case bounds and
secondary uniform-INPUT expected TOTAL NlogN remain OPEN/ACTIVE;
these probabilities are over WORDS and comparison scans remain paid.

Completed independent audit:41066 complete macro input states,15246
locally covered states including11890 not globally covered;41066
internal-defect identities,359570 complete shared-color histories,
1428514 covered-prefix martingale checks,15546 full-input localized
debt telescopes and1988 exposed stopping-time remainder certificates.
All checks passed. Pair-Phi memoization accelerates identical numeric
queries without changing the direct reference calculation or law.
