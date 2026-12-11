# Universal additive rank-pair potentials: exact payment criterion and no-go

Independent red-team note for §§111 and 116. Shared main text is unchanged.

## 1. The §116 maximum-compatible-inversion potential is valid

Let $P$ be the transitive comparison history of an actual checkpoint and $\pi$ its physical token word. Set
\[
 K(\pi,P)=\max_{\rho\in\operatorname{Lin}(P)}\operatorname{Inv}_{\rho}(\pi).
\]
For one actual comparison, first record its observed strict order and take closure, obtaining $Q$. Its compatible orders form a subset of those of $P$, so
\[
 K(\pi,Q)\le K(\pi,P).
\]
If there is a swap, every $\rho\in\operatorname{Lin}(Q)$ declares the physically earlier token greater. §111 applied under this assignment gives
\[
 \operatorname{Inv}_{\rho}(\pi^{\rm swap})
 =\operatorname{Inv}_{\rho}(\pi)-1-2N_{\rho},\qquad N_{\rho}\ge0.
\]
Thus, over the **same restricted set** of extensions,
\[
 K(\pi^{\rm swap},Q)
 \le K(\pi,Q)-1\le K(\pi,P)-1.
 \tag{A1}
\]
No-swap comparisons only restrict extensions and hence cannot increase $K$. There is no invalid interchange of maxima: the pointwise inequality is valid for every extension in the new history before either maximum is taken.

For a reachable checkpoint, each extension reproduces its observed comparison trace and token routing. Consequently $K$ is the exact maximum final-gap-1 cost among compatible alternate inputs. For an arbitrary formal acyclic state it still has the algebraic monotonicity (A1), but calling every extension reachable would require the recorded trace premise. The wording of §116 is justified by its actual completed-prefix checkpoints.

All future swaps are at most entry $K$, even if final gap 1 is not appended. Optimizing over extensions may be expensive; this is a monotonicity theorem, not an algorithm for obtaining the near-linear upper bound.

## 2. Scope: every fixed rank-only additive pair potential

Fix $D\ge2$. Allow arbitrary real coefficients $w_{ab}$, one for each $a>b$, and define the identity-normalized potential
\[
 \Phi_w(x)=\sum_{\substack{i<j\\x_i>x_j}}w_{x_i,x_j}.
 \tag{A2}
\]
There is initially **no** assumption that $w\ge0$, depends only on rank span, or is monotone under interval inclusion.

More generally, any potential that assigns a fixed score $f_{ab}^{\rm inv}$ or $f_{ab}^{\rm correct}$ to the orientation of each unordered rank pair has, after subtracting its constant identity value, the form (A2), with $w_{ab}=f_{ab}^{\rm inv}-f_{ab}^{\rm correct}$. Therefore (A2) covers every affine, orientation-separable, rank-only pair potential.

Require a universal payment rule:
\[
 \Phi_w(x)-\Phi_w(x^{\rm swap})\ge1
 \tag{A3}
\]
for every permutation $x$ and every physically inverted elementary compare-exchange at any gap. This requirement is equivalent to demanding payment for every possible actual elementary swap in standard Shellsort over all inputs and all legal complete schedules: every adversarial exchange used below can be the first insertion comparison of a schedule $(h,1)$, or of $(1)$ when $h=1$.

### Theorem A: exact necessary and sufficient coefficient criterion

Condition (A3) holds if and only if, for every $a>b$,
\[
 \boxed{
 w_{ab}
 -\sum_{c<b}(w_{bc}-w_{ac})_+
 -\sum_{c>a}(w_{ca}-w_{cb})_+
 \ge1.
 }
 \tag{A4}
\]
In particular, universal payment forces $w_{ab}\ge1$ for **every rank pair**, and consequently
\[
 \boxed{\Phi_w(x)\ge\operatorname{Inv}(x)\quad\text{for every }x.}
 \tag{A5}
\]
The constant coefficients $w_{ab}=1$ satisfy (A4), so ordinary inversion count is the pointwise smallest universally paying potential in this entire additive class.

**Proof.** Place any chosen ranks $a>b$ at adjacent physical positions 0 and 1. A gap-1 swap changes their relative order and no other rank pair orientation. Therefore its potential drop is exactly $w_{ab}$, forcing $w_{ab}\ge1$. This uses arbitrary rank span $a-b$: adjacency is physical, not rank adjacency.

For a general swap with $a>b$ at positions $i<j$, only middle ranks $c$ change other inversion pairs. §111's transport table gives the exact drop
\[
 \Delta\Phi_w=w_{ab}
 +\sum_{\substack{i<k<j\\x_k<b}}(w_{a,x_k}-w_{b,x_k})
 +\sum_{\substack{i<k<j\\b<x_k<a}}(w_{a,x_k}+w_{x_k,b})
 +\sum_{\substack{i<k<j\\x_k>a}}(w_{x_k,b}-w_{x_k,a}).
 \tag{A6}
\]
Because every coefficient is already at least one, inside-rank terms are positive. The minimum of (A6) over all possible middle-rank subsets is obtained by excluding every inside-rank $c$, including precisely the outside-rank $c$'s whose displayed contribution is negative, and excluding all other ranks. Its value is exactly the left side of (A4).

Every such minimizing subset $C$ is realizable: put $a$ at physical position 0, the ranks of $C$ at positions $1,\ldots,|C|$, and $b$ at position $h=|C|+1\le D-1$. Put all remaining ranks after $h$. The first inserted key of a gap-$h$ pass compares positions 0 and $h$ and swaps them. Thus even restricting (A3) to actual standard Shellsort exchanges forces (A4). Conversely, (A4) forces $w_{ab}\ge1$, and every subset sum in (A6) is bounded below by its minimizing value, proving (A3). Pointwise comparison (A5) and its sharpness now follow directly. ∎

### Interval monotonicity is sufficient, but unnecessary

If $w\ge1$ and weights are nondecreasing under interval containment, both negative-part sums in (A4) vanish, recovering the §111 sufficient condition. The exact criterion is strictly broader. For $D=3$, let
\[
 w_{10}=w_{21}=2,\qquad w_{20}=1.
\]
These weights violate interval monotonicity: the large interval has less weight than either adjacent rank interval. Nevertheless the (A4) values for pairs $(1,0),(2,1),(2,0)$ are $1,1,1$, so all inversion swaps are paid. Potential surplus on some pairs can pay decreases on others, but (A5) still prevents the resulting entry inventory from falling below ordinary inversions.

## 3. Finite Haar layers and ancestor-tail combinations

For a rank rectangle inventory $T_{u,v}(x)$ from §111, its coefficient on pair $(a,b)$ is $\mathbf1\{b\le u<v\le a\}$. Any **fixed finite linear combination**, with positive or signed coefficients, of such inventories has the form (A2). The same is true of any fixed finite collection of Haar layers or rank-tree modes whose expansion is affine in the inversion indicators and whose coefficients depend only on ranks. If their combined potential pays every possible actual elementary swap, Theorem A applies even when individual summands do not pay swaps and even when the final weights are nonmonotone. They cannot produce a smaller identity-normalized entry inventory than ordinary inversion count.

For any actual checkpoint $(\pi,P)$, uniform maximization of such a universal fixed additive inventory gives
\[
 \max_{\rho\in\operatorname{Lin}(P)}\Phi_w(x_{\rho})\ge K(\pi,P).
\]
Choosing $w=1$ attains equality. Thus a finer positive or signed additive rank-tail decomposition cannot, on its own, improve the exact maximum-compatible-inversion terminal. Its value can be structural representation or computational certification, rather than a lower entry inventory in this universal class.

The theorem excludes neither weights chosen from the current history nor position-dependent weights; nonlinear Haar squares introduce interactions and are outside the additive class. It also excludes neither physical-gap-dependent payment, interval lineages with ancestry labels, signed *state-dependent* cancellation, nor a potential required to pay only the restricted swaps reachable after one particular prefix. Such a restricted state set may omit the adversarial adjacent physical arrangements that force (A5).

No claim is made that every spectral or arithmetic upper for $K$ must itself be a universally decreasing additive potential. A composable certificate can dominate $K$ at a checkpoint and be used as a terminal factor without satisfying (A3) for every possible earlier exchange. The short-prefix logarithmic $\Psi/K$ separation remains fully compatible with this theorem.

## 4. Independent finite audit

An inline Python enumeration checked the equivalence of (A4) and payment for every permutation/every inverted physical swap for all weight tables with entries in $\{1,2,3\}$, for $D=2,3,4$. It checked 759 coefficient tables and 52,734 inverted exchanges, with no mismatch. No shared verifier script was modified. The theorem itself is proved by the explicit minimizing-subset construction, not by these finite checks.
