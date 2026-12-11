# Two-chain physical nesting gives a common height-allocation path

Independent structural theorem for full histogram-linked marked flows. No main-text edits. This couples complete height laws, not the local merge-order labels, and must not be interpreted as a complete global-rank routing theorem.

## Theorem: bounded-increment quantile coupling

Consider two physical chains C,E of capacities a,b, with a+b=D. At every threshold t=0,...,D suppose a genuine joint height law is supported on
\[
 (I_t,J_t),\qquad I_t+J_t=t,
 \quad0\le I_t\le a,\quad0\le J_t\le b.
\]
This is the situation in a two-chain cut-factor formulation when first/second total-moment equality forces exact cardinality pointwise. Suppose all expected physical low occupancies are nondecreasing from threshold t to t+1. Since each chain low word is a prefix, full histogram linkage identifies its occupancy tail with its height marginal:
\[
 \Pr(I_t>k)\le\Pr(I_{t+1}>k),\qquad
 \Pr(J_t>l)\le\Pr(J_{t+1}>l)
\]
for all k,l. Then there exists a **single common joint distribution over the whole sequence of heights** having exactly the given per-threshold height laws, such that almost surely
\[
 (I_{t+1},J_{t+1})-(I_t,J_t)\in\{(1,0),(0,1)\}.
 \tag{Q1}
\]
Thus the complete height-allocation sequence is a path in the a-by-b cardinality grid. Every one-step distribution can be implemented by a nonnegative transport flow from i to i or i+1, and the sequence can be coupled globally.

**Proof.** Let X_t have the marginal law of I_t. Physical nesting on C means stochastic domination X_t<=st X_{t+1}. Physical nesting on E, together with J_t=t-I_t, means
\[
 \Pr(X_{t+1}>k+1)\le\Pr(X_t>k),
\]
equivalently X_{t+1}<=st X_t+1. The two one-step inequalities therefore sandwich the quantiles:
\[
 Q_t(u)\le Q_{t+1}(u)\le Q_t(u)+1
 \quad(0<u<1).
\]
Use one common uniform U in (0,1) and define I_t=Q_t(U), J_t=t-I_t. Each I_t has its prescribed marginal; since J_t is determined by I_t, this reproduces the complete prescribed joint height law as well. The quantile bounds force I increments 0 or 1, and J receives the complementary increment. Endpoints are deterministic (0,0) and (a,b), so this is the asserted full cardinality path. ∎

## Explicit rational implementation

When all marginal probabilities are rational, collect the finitely many cumulative-probability breakpoints of all X_t. On each interval between adjacent breakpoints, every Q_t is constant. The corresponding height path has probability equal to the interval's length. There are at most
\[
 1+\sum_{t=0}^D |\operatorname{supp}(X_t)|=O(D^2)
\]
such paths, and their weights are rational. This is an explicit constructive common height distribution, not merely a pairwise existence assertion. It also supplies adjacent-threshold transport marginals by projecting the path mixture. No optimizer is required.

## What it does not couple

A merge-flow cut vertex contains more information than its physical prefix length: it carries how many tokens from each prior increasing list are low, and it may be paired with an entire merge-path label. The theorem only uses the sum k=number of low positions on a physical chain. It says that for TWO physical chains, expected physical nesting and exact cardinality already repair the joint-height transport defect. It does not couple the marked vertices to one common distribution of shared local routing orders, and does not produce globally nested named-token low sets respecting history.

For three or more physical chains, the second coordinate is no longer determined by the first. Coordinatewise stochastic height domination does not imply a common cardinality path. The actual D10 counterexample in scratch-agent-combined-nesting-gap-61.md gives an explicit Hall failure: all threshold-1 height mass lies on (0,0,1),(0,1,0), but their supported threshold-2 neighbors contain only 4/5 of the next distribution's mass. It satisfies expected physical and named-token nesting, full histograms and per-threshold true joint laws, yet cannot have a common height path.

Consequently, two-chain agreement in small diagnostic LPs should be interpreted carefully. The theorem closes one precise layer of coupling; any remaining two-chain integrality gap would have to involve named-token/merge-order correlation rather than failure of complete height-law transport. In more-chain problems, adjacent-threshold height flows are a genuine additional constraint family.
