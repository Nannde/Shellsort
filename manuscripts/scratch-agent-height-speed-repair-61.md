# Height transport and marginal speed repair the D10 finite joint gap

Independent follow-up to scratch-agent-combined-nesting-gap-61.md. No main-text edits. This note gives exact finite rational certificates, and distinguishes speed constraints from full joint-height transport.

## 1. The missing valid constraints

In an actual poststate, increasing a rank threshold t to t+1 adds exactly one token globally. Consequently each physical h-chain height kC satisfies
\[
 k_C^{t+1}-k_C^t\in\{0,1\}.
\]
If $\tau_{C,t}(a)=\Pr(k_C^t\ge a)$, its marginal consequences are
\[
 \boxed{\tau_{C,t}(a)\le\tau_{C,t+1}(a)\le\tau_{C,t}(a-1).}
 \tag{V1}
\]
The left inequality is expected physical prefix occupancy nesting. The right is an additional unit-speed bound. Threshold a=1 has the trivial upper 1; for a>=2 it is a nontrivial linear inequality in the marked-cut vertex marginals. Full histogram linkage makes these tails explicit; no independent histogram variable is needed.

A stronger lift uses the full height-state distribution at each t, and transport variables between thresholds on edges $k\to k+e_C$. Their flow marginals agree with the threshold joint-cut height laws. It is polynomial for a fixed chain count, with cardinality grid size O(D^(h-1)); a growing chain count creates a higher-dimensional state set.

The D10 witness from the preceding note fails even (V1): at t1 chain C0 has zero height surely, whereas at t2 it has height2 with probability1/5. Thus $\Pr(k_0^2\ge2)=1/5>\Pr(k_0^1\ge1)=0$. Its Hall violation was a useful diagnostic, but full joint-height transport is not necessary to reject that particular witness.

## 2. Exact finite certificates for the D10 state

Retain D10, completed sorted-input prefix (8,7,6), next h=q=3, full histograms, shared complete local merge-order marginals, token singleton nesting and physical singleton nesting. Each threshold has a genuine full joint law on the three orders/cuts, rather than just pair factors. There are 2468 admissible joint entries. All fixed prehistory arcs, preserved postsemigroup physical arcs and acyclicity of the selected local orders are enforced.

Add only the chain marginal unit-speed inequalities from the right side of (V1). The finite LP then has 2480 variables, 111 equality constraints and 216 inequalities: 160 singleton token/physical nesting and 56 nontrivial speed inequalities. Exact rational dual certificates prove
\[
 \boxed{F\le24,\qquad R+F\le27,\qquad R+2F\le51.}
 \tag{V2}
\]
Here F denotes the fully linked expected physical footrule objective, not the value of a single actual permutation. The first two imply the third directly. An actual compatible assignment has R3,F24, so the relevant objective maximum is exactly 51, agreeing with the actual joint maximum.

The three speed-dual files record all integer model rows and exact rational multipliers:

- scratch-agent-speed-dual-0-1-61.json: F<=24; 34 nonzero equality and 22 inequality multipliers.
- scratch-agent-speed-dual-1-1-61.json: R+F<=27; 37 nonzero equality and 17 inequality multipliers.
- scratch-agent-speed-dual-1-2-61.json: R+2F<=51; 44 nonzero equality and 35 inequality multipliers.

The standard-library verifier verify_agent_height_transport_dual_61.py independently reconstructs every active constraint, all 2468 admissible actual-threshold rows, rewards, shared-order marginal equations, singleton nesting and speed rows. It does **not** trust the stored row coefficients. It verifies nonnegative inequality multipliers and checks every variable column against the objective using Fraction arithmetic. Summed equality right sides give exactly 24,27,51. Thus no optimizer rounding or numerical PSD claim remains in the certificate.

For comparison, adding full adjacent-threshold height-state transport instead gives 2612 variables, 227 equalities and 160 singleton inequalities, and exact certificates R+F<=27 and R+2F<=51. Those are retained in scratch-agent-height-transport-dual-1-1-61.json and scratch-agent-height-transport-dual-1-2-61.json and checked by the same verifier. They are valid but heavier than the speed constraints for this example.

This is a strict finite repair: the old strengthened model had a rational feasible objective52, while the speed-enhanced model has exact optimum51. It is not an asymptotic integrality-gap theorem or a multiscale cost bound.

## 3. Marginal speed still does not imply common joint-height transport

There is a smaller actual geometric counterexample to identifying (V1) with a joint cardinality path. Let D8, complete gap7 on sorted input, and choose next h=q=4. The exact history is P={0->7}; chains are (0,4),(1,5),(2,6),(3,7). Their two prior-list components are singletons, so no illegal gap8 pass is needed. Share the no-swap local order on every chain.

Use the following threshold low token/physical laws (the two notions agree under these identity local routes):

| t | distribution |
|---:|---|
| 1 | half {0}, half {1} |
| 2 | half {0,1}, half {2,3} |
| 3 | half {0,1,2}, half {0,1,3} |
| 4 | deterministic {0,1,2,3} |
| 5 | deterministic {0,1,2,3,4} |
| 6 | deterministic {0,1,2,3,4,5} |
| 7 | deterministic {0,1,2,3,4,5,6} |
| 8 | full set |

Every threshold law is a mixture of true ideals for the actual prehistory and postsemigroup <7,4>. All singleton named-token and physical nesting holds. Each chain's height marginal satisfies both speed inequalities (V1): before t4 all heights are 0/1, and subsequent deterministic additions increase a single height from1 to2. Full histograms, pointwise cardinalities and PSD height moments are true distributions. Routing is common and deterministic, so there is no shared-path-law defect.

Yet at t1 all height mass is on e0,e1. At t2 the joint height law is half e0+e1 and half e2+e3. The t2 neighbors of the entire t1 support contain probability only1/2, whereas t1 total mass is1. Hall's transport inequality fails. Therefore no common nested allocation path has these joint laws.

This is a structural counterexample, not an objective gap: its terminal Hamming sum is only4 and it need not exceed a true optimum. It establishes the exact scope of the D10 repair: singleton speed can fix a finite objective without being equivalent to a complete joint-height flow in general. It also violates stronger pair-token nesting and is not a counterexample to every hierarchy level.

## 4. Two chains are special

For two chains, exact cardinality determines the second height from the first. Full histograms plus physical expected nesting already imply a common quantile height-allocation path; the proof and rational O(D^2)-path construction are in scratch-agent-two-chain-height-quantile-61.md. Even that theorem couples only heights, not the low named-token sets and merge-order correlations. Three or more chains separate coordinate marginal nesting/speed from joint cardinality-path feasibility, as the two counterexamples illustrate.

Current positive interface: full boundary histograms eliminate free unary moment artifacts; expected physical nesting and speed impose valid rank-step restrictions; finite rational duals can exploit them to pay a genuine joint reward-plus-terminal objective. The outstanding question is whether analogous compact certificates pay an asymptotically useful correlated prefix. No such general certificate has been proved here.
