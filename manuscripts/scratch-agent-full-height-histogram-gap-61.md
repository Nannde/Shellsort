# Full postheight histograms and a surviving five-token rank-coupling gap

Independent continuation of §§125--127 and scratch-agent-merge-nesting-gain-61.md. No shared-main-text edits. The histogram lift below is valid for general q/h geometry; the rational five-token witness demonstrates a distinct gap after the lift and expected token nesting.

## 1. General q: use prefix boundaries, not convolution

Let h be the next pass gap, choose $1\le q\le D$ in its postpass semigroup, and index a q-chain by positions
\[
 i_{r,j}=r+jq,\qquad j=0,\ldots,N_r-1.
\]
Postpass preservation forces this chain increasing. Hence at every rank threshold its binary low word is a prefix, with integer height $\ell_r\in\{0,\ldots,N_r\}$.

For chain C's marked merge cut v, let $k(v)$ be its postphysical low-prefix length. Every physical position i belongs to one h-chain C(i) and has local index $l(i)$. Define its marginal
\[
 \theta_i^t=\sum_v\mathbf1\{l(i)<k(v)\}z^{C(i),t}_v.
 \tag{G1}
\]
Set $\theta_{r,j}^t=\theta_{i_{r,j}}^t$ and require the following **full histogram** equations:
\[
 \begin{aligned}
 p^t_{r,0}&=1-\theta_{r,0}^t,\\
 p^t_{r,j}&=\theta_{r,j-1}^t-\theta_{r,j}^t\quad(1\le j<N_r),\\
 p^t_{r,N_r}&=\theta_{r,N_r-1}^t.
 \end{aligned}
 \tag{G2}
\]
Nonnegativity holds for actual assignments. In the relaxation it follows from the post-q-prefix pair constraints, or it may simply be imposed as $p\ge0$. Equation (G2) normalizes automatically by telescoping.

For actual or mixed true assignments, (G2) is exactly the distribution of height: $\Pr(\ell_r>j)=\theta_{r,j}$. The equations remain a valid linear relaxation when the other marginals lack a global distribution. A global distribution is not asserted or needed for the upper-bound embedding.

The first and second histogram moments telescope to
\[
 \sum_jjp^t_{r,j}=\sum_{j=0}^{N_r-1}\theta_{r,j}^t,
 \qquad
 \sum_jj^2p^t_{r,j}=\sum_{j=0}^{N_r-1}(2j+1)\theta_{r,j}^t.
 \tag{G3}
\]
The first identity already matches the cut-factor-derived height mean. The second need not match the previously derived pair-factor diagonal without an added constraint. Retain
\[
 H^t_{rr}=\sum_{j=0}^{N_r-1}(2j+1)\theta_{r,j}^t.
 \tag{G4}
\]
This is a valid linear consistency equation coupling the pair moments to the full physical-prefix histogram. True point-mass and true-mixture embeddings satisfy it; arbitrary pairwise pseudo-moments may be cut away.

### Exact physical objective identity

Let $a_{t,r}$ be the physical initial-segment q-height. Summation by parts in (G2) gives
\[
 \boxed{
 \sum_jp^t_{r,j}|j-a_{t,r}|
 =\sum_{j<a_{t,r}}(1-\theta_{r,j}^t)
   +\sum_{j\ge a_{t,r}}\theta_{r,j}^t.
 }
 \tag{G5}
\]
The right side is exactly the expected physical binary Hamming cost from the marked-cut marginals. Thus the full histogram removes the free-unary-law mismatch, for **all** q, not just q=h. The next-plus-future theorem remains valid by the unchanged actual point-mass proof. One can eliminate the p variables and use (G3)--(G5) directly, while retaining PSD moments and all valid spectral budgets.

## 2. Geometry and polynomial size

If $h\mid q$, each q-residue chain lies wholly inside one h-chain. Its height is a deterministic integer function $d_{rC}(v)$ of that chain's cut vertex, and (G2) equals the direct pushforward
\[
 p^t_{r,j}=\sum_{v:d_{rC}(v)=j}z^{C,t}_v.
\]
For general q, successive q-chain positions belong to h-residues cycling through $h/\gcd(h,q)$ classes, truncated at $N_r$. A naive height-sum histogram could require a joint law of all those chains. Equation (G2) avoids that convolution by exploiting the *preserved q-prefix property*: each histogram jump is a difference of two unary physical-occupancy marginals. Without the q-prefix premise, (G2) is not a valid count-histogram formula.

The exact condition for a particular finite q-chain to have a single owner is $N_r\le1$ or $h\mid q$. If D>q there is at least one chain with two positions, so single ownership of every q-chain is equivalent to $h\mid q$; if q=D all chains are singletons regardless of h.

For efficient construction, first aggregate each chain's cut marginal by its length k, then define position occupancy by tail sums over k. Per threshold this takes O(V+D) incidence operations, where V is the total number of merge-grid vertices. There are D physical occupancy variables and at most D+q histogram entries per threshold. Across all thresholds the lift adds O(D^2) variables/constraints, and its sparse coefficient construction takes O(D(V+D)) operations. The existing full chain-pair cut factors remain the dominant O(DV^2)=O(D^5) size. No extra factorial or multi-chain convolution is introduced.

## 3. A real D=5 completed-prefix gap after full histogram and nesting

Run gap 4 on a sorted five-token input. The actual state is
\[
 \pi=(0,1,2,3,4),\qquad P=\{0\to4\}.
\]
Next gap is $h=q=2$. Its chains are C=(0,2,4), E=(1,3). C's two prior gap-4 lists are A=(0,4), B=(2), so its following merge orders are both compatible with P:
\[
 C_A=(0,4,2),\qquad C_B=(2,0,4).
\]
Each has insertion reward 1. E has orders $E_A=(1,3)$ of reward 0 and $E_B=(3,1)$ of reward 1. Give each C order marginal probability 1/2 and each E order marginal probability 1/2. Hence the shared base-flow reward is
\[
 R=1+1/2=3/2.
\]
At each threshold put probability 1/2 on each of the two rows below:

| t | C order | E order | (kC,kE) | low token set | postphysical low set | Hamming |
|---:|---|---|---|---|---|---:|
| 1 | CA | EB | (0,1) | {3} | {1} | 2 |
| 1 | CB | EA | (0,1) | {1} | {1} | 2 |
| 2 | CA | EB | (0,2) | {1,3} | {1,3} | 2 |
| 2 | CB | EA | (2,0) | {0,2} | {0,2} | 2 |
| 3 | CA | EB | (1,2) | {0,1,3} | {0,1,3} | 2 |
| 3 | CB | EA | (3,0) | {0,2,4} | {0,2,4} | 2 |
| 4 | CA | EA | (3,1) | {0,1,2,4} | {0,1,2,4} | 2 |
| 4 | CB | EB | (3,1) | {0,2,3,4} | {0,1,2,4} | 2 |

Every low token set is a P-ideal and every physical low set is a prefix on each gap-2 chain. Total cardinality is exactly t in each row. The one-chain order marginals are the same at all thresholds. Importantly the **joint C/E order pairing changes at t=4**, while its unary marginals do not.

The expected token membership vectors, ordered by tokens 0,...,4, are
\[
 \begin{aligned}
 m^1&=(0,1/2,0,1/2,0),\\
 m^2&=(1/2,1/2,1/2,1/2,0),\\
 m^3&=(1,1/2,1/2,1/2,1/2),\\
 m^4&=(1,1/2,1,1/2,1).
 \end{aligned}
\]
They are coordinatewise nondecreasing. Thus all expected-token nesting constraints hold. Mark each listed cut on its corresponding merge path; this yields valid two-layer marked flows with common base path marginals. Since there are only two chains, their threshold pair law is an actual full joint distribution. Each moment matrix is a mixture of rank-one height matrices and is PSD. The full histogram equations (G2)--(G4) hold exactly, with no free unary replacement. The postsemigroup is <4,2>, so no nontrivial cross-residue spectral-height edge has been omitted.

Every threshold Hamming equals 2. The strengthened relaxation therefore has the exact feasible value
\[
 \boxed{R+2\sum_{t=1}^4H_t=3/2+16=35/2.}
 \tag{G6}
\]
This is a rational feasible lower bound on its maximum; no claim that 35/2 is the exact relaxed optimum is needed.

## 4. The true joint optimum is 14

For every actual compatible assignment, the postpass word is gap-2 sorted. It is determined by the three ranks assigned to C. The ten possibilities give footrules 6,4,2,2,0,2,4,2,4,6, in lexicographic order of the three-rank subsets
\[
 012,013,014,023,024,034,123,124,134,234.
\]
Consequently every actual post-footrule is at most 6. Under P, C admits precisely the three merge orders (0,4,2), (0,2,4), (2,0,4), of respective rewards 1,0,1; E reward is at most 1. Hence actual next reward is at most 2, giving the exact rational upper
\[
 R+2\mathcal F_{\rm post}\le2+12=14.
\]
Compatible actual initial ranks (0,4,2,3,1) satisfy rank(token0)<rank(token4), give R=2, and produce postword (0,3,1,4,2) of footrule 6. Thus 14 is attained. All 60 actual assignments compatible with P can also be exhaustively checked without numerical optimization.

Combining with (G6), the fully linked-histogram, expected-nesting continuous merge-flow interface has a genuine finite joint gap of at least
\[
 (35/2)/14=5/4.
\]
It survives even when one shares complete one-chain path marginals, a stronger premise than the general shared-edge-marginal flow. Its source is common-order coupling across thresholds/chains, not the D6 unary moment mismatch. The attaining threshold laws lack a common distribution on globally nested token sets, despite having monotonically nested expected memberships.

## 5. Verification and scope

The witness is checked using exact fractions: its order marginals, membership vectors, physical cut sets, histogram moments and objectives are directly computed. The true upper 14 follows from the ten post-rank allocations and local reward bounds; it is not a Bellman solver claim. A diagnostic SciPy LP with shared whole-path marginals also returns 35/2, but the theorem uses only the rational feasible witness and the exact actual upper.

This does not prove a growing integrality gap or rule out polynomial stronger rank-coupling lifts. It shows that full histograms solve the unary moment issue while expected nesting alone still leaves a separate gap at a real short completed prefix. Possible next constraints include joint nesting of token pairs or threshold-to-threshold cut transport tied to a common path-order law; their polynomial strength and global effect remain unproved.
