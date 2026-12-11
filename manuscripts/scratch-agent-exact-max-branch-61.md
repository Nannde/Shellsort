# Exact max-branch rank potentials: two lists and round-robin many-list tails

Independent continuation of the §135 rank-revelation grid. No main-text edits. These are potentials on the auxiliary process that reveals ranks from low to high, not on actual swap time. The formulas give more than an exponential Bellman restatement: explicit two-branch quadratics, a block-optimality theorem, and an O(k^2) exact many-list reward oracle for round-robin geometry.

## 1. Remaining pairs are the correct conditional objective

At state (i,j), all selected tokens have smaller ranks than all unselected tokens. Every inversion between a selected and unselected token was already charged when its selected low endpoint was revealed. Future arc rewards therefore count exactly inversions between the remaining tokens A_i,...,A_(a-1), B_j,...,B_(b-1). Same-list inversions are impossible. No selected pair is charged again.

For natural physical alternation A0,B0,A1,B1,..., with a=b or a=b+1, define the two endpoint completion rewards
\[
 E_A(i,j)=\sum_{u=i}^{a-1}\min\{b-j,(u-j)_+\},
 \qquad
 E_B(i,j)=\sum_{v=j}^{b-1}\min\{a-i,(v+1-i)_+\}.
 \tag{M1}
\]
They are the reward of selecting all remaining A first, or all remaining B first, respectively. The exact conditional reward is
\[
 \boxed{V(i,j)=\max\{E_A(i,j),E_B(i,j)\}.}
 \tag{M2}
\]
The proof below applies even to arbitrary physical two-list interleavings.

## 2. Arbitrary physical two-list proof

In the remaining physical word, let nA,nB be the two lengths. For each remaining A_u, let p_u count remaining B tokens physically before it. The vector p_u is nondecreasing. In any increasing-key merge, let x_u count B tokens ranked below A_u; x_u is also nondecreasing, with values in [0,nB]. Its cross-inversion reward is
\[
 M=\sum_u|x_u-p_u|.
 \tag{M3}
\]
A lower B produces an inversion precisely when physically after A, and a higher B precisely when physically before A, giving the two positive parts.

Every nondecreasing x in [0,nB]^nA is a convex mixture of 0/nB step vectors. For a step at K, its reward is
\[
 f(K)=\sum_{u<K}p_u+\sum_{u\ge K}(nB-p_u).
\]
The differences f(K+1)-f(K)=2p_K-nB are nondecreasing, so f is discrete convex and its maximum is at K=0 or K=nA. Convexity of (M3) then bounds every merge by those two endpoints. Both endpoints are realizable list orders, proving (M2). Empty remaining lists give zero and are handled separately.

Thus the result is valid for any two known increasing physical subsequences, not only equal lengths or alternation. It assumes no extra cross-list order constraints restricting future merges; with such constraints it remains a valid upper, but need not be exact.

## 3. Positive-part triangles and exactly two quadratics

For integer z define T(z)=z_+(z_++1)/2. Natural alternation with a=b or a=b+1 gives
\[
 E_A=T(a-1-j)-T(i-1-j),
 \qquad E_B=T(b-i)-T(j-i).
 \tag{M4}
\]
The caps in (M1) never exceed the natural endpoint sizes; these formulas hold on all states including empty tails.

More strongly, set
\[
 Q_A(i,j)=\frac{(a-i)(a+i-2j-1)}2,
 \qquad
 Q_B(i,j)=\frac{(b-j)(b+j-2i+1)}2.
 \tag{M5}
\]
Then on the entire natural grid
\[
 \boxed{V(i,j)=\max\{Q_A(i,j),Q_B(i,j)\}.}
 \tag{M6}
\]
An individual quadratic can be negative or differ from its named endpoint reward outside its active region; only their maximum is asserted globally. Writing epsilon=a-b in {0,1}, direct algebra gives
\[
 Q_A-Q_B
 =\frac{(i-j+\epsilon-1)[(a-i)+(b-j)]}{2}.
 \tag{M7}
\]
If epsilon=0, A is active for i-j>=1 and B for i-j<=1. If epsilon=1, A is active for i-j>=0 and B for i-j<=0. In the active regions each polynomial equals the corresponding exact endpoint reward from (M4). This proves (M6).

The exact conditional value satisfies the genuine Bellman equality
\[
 V(i,j)=\max\{g_A(i,j)+V(i+1,j),\ g_B(i,j)+V(i,j+1)\},
 \tag{M8}
\]
with exhausted-list edges omitted. This follows from first-edge decomposition of remaining merge completions together with the independently proved closed form, rather than being taken as the definition of V.

For a=b=m, V(0,0)=m(m+1)/2 and V(m,m)=0. Hence max of just two quadratics achieves the exact oracle and removes the asymptotic factor-two loss of every single quadratic from the preceding note. For a=b+1, both source endpoints equal b(b+1)/2. The formulas are compact even when lists are long.

## 4. General many-list block optimality

Let k disjoint lists be internally increasing in both physical occurrence and rank order. Suppose no other cross-list constraints apply. There is always a maximum-inversion increasing-key merge in which every whole remaining list is a contiguous block. This is true for arbitrary physical interleavings.

**Run-merging proof.** If one list A has two consecutive A-runs X,Y separated by a nonempty word W containing no A, all physical positions of X precede those of Y because their internal order is fixed. There are two valid moves: X W Y -> W X Y, or X W Y -> X Y W. Neither changes internal order on any list. Their inversion gains are
\[
 \Delta_X=\sum_{x\in X,w\in W}\operatorname{sgn}(p_w-p_x),
 \qquad
 \Delta_Y=\sum_{y\in Y,w\in W}\operatorname{sgn}(p_y-p_w).
\]
For every w and every x,y, p_x<p_y implies sgn(p_w-p_x)>=sgn(p_w-p_y). Averaging therefore gives
\[
 \Delta_X/|X|+\Delta_Y/|Y|\ge0.
\]
At least one move does not decrease inversions. It merges the two A-runs and does not split any other run; at new outer boundaries other-color runs can only merge. Total run count strictly decreases. Iterate until every list has one run. Starting from an optimum yields a block-order optimum. ∎

For arbitrary physical words this reduces the conditional maximum to the best of k! block permutations, with pair weights given by physical cross-pair counts. It does not by itself give a polynomial-time oracle when k grows, nor claim that pairwise preferred block directions are always jointly consistent.

## 5. Round-robin tails: all pair optima are simultaneously realizable

Now specialize to one Shellsort h-chain that was sorted at gap kh. Its k known lists have local physical positions
\[
 p_{r,u}=ku+r,\qquad r=0,...,k-1,
\]
with original lengths n_r that are nonincreasing in r and differ by at most one. The state contains selected prefixes i_r. For r<s, the physical two-list projection is natural alternation with a=n_r,b=n_s and epsilon in {0,1}. Its exact remaining pair reward is V_rs from (M6).

For nonempty tails, the strict preference between the two actual endpoint block orders has the sign of
\[
 i_r-i_s+(n_r-n_s)-1.
 \tag{M9}
\]
This follows directly from (M4): when the earlier-list endpoint is favored, its reward difference is its positive remaining length times the displayed integer; when the later-list endpoint is favored, it is the other remaining length times that integer. A zero value is a tie. Empty-list pair costs are zero.

Define twice the physical midpoint of remaining list r,
\[
 S_r=k(i_r+n_r-1)+2r.
 \tag{M10}
\]
Every strict endpoint preference agrees with decreasing S_r order. Indeed if A_r-first is strictly preferred, i_r-i_s+(n_r-n_s)>=2, so S_r-S_s>=2k-2(s-r)>0. If A_s-first is strictly preferred, that integer is at most0, so S_r-S_s<=-2(s-r)<0. In the tie case either block order achieves the pair maximum.

Consequently sorting all nonempty remaining lists by decreasing physical midpoint realizes **every pair maximum at once**. Thus
\[
 \boxed{W(i_0,...,i_{k-1})=\sum_{r<s}V_{rs}(i_r,i_s)}
 \tag{M11}
\]
is the exact remaining inversion reward on the unrestricted round-robin merge grid, evaluable by O(k^2) arithmetic without enumerating k! orders. Each term is the maximum of two explicit quadratics. Selecting a token from the currently highest-midpoint list increases that list's midpoint, so the greedy optimum completes that whole list block before proceeding to the next.

At the source, reversing the physical list order also attains all pair maxima, yielding
\[
 W(0)=\sum_{s=1}^{k-1}s\,n_s(n_s+1)/2.
 \tag{M12}
\]
This includes the two-band §95 and three-band §122 inversion maxima. A completed single gap-kh prefix produces precisely this known-list geometry; with no other history constraints, its next gap-h reward oracle therefore has an exact compact conditional description.

## 6. Cross-history constraints and joint terminal

Extra cross-list arcs can make the preferred block completions illegal. For a real example, D4 sorted input completed prefix (3,2) has known A=(0,2), B=(1,3) and P={0->2,1->3,0->3}. Next gap1's unrestricted two-list value is3. All-B-first violates 0->3; all-A-first is legal with reward1. Yet legal nonblock merge (1,0,3,2) has reward2, the true maximum. Thus merely retaining legal endpoint blocks is not an exact oracle for an arbitrary richer history, and the unrestricted formula is an upper only there.

Nevertheless W remains a valid remaining-reward supersolution on a restricted legal grid, since its unconstrained Bellman inequalities cover every allowed edge. For the §135 joint objective, suppose B_t bounds postphysical threshold Hamming on every legal node. Then
\[
 V_{\rm joint}(\eta)=\sum_{\text{physical h-chains C}}W_C(\eta_C)
                         +2\sum_{s>t}B_s
\]
pays g+2H at every auxiliary rank edge. It replaces the earlier local product budget by the exact unrestricted many-list reward, while retaining the same valid spectral layer envelope. This is a positive compact max-branch interface; paying the actual early prefix and exploiting stronger reward/terminal correlation remain unresolved.

## 7. Exact verification

The standalone standard-library verifier verify_agent_exact_max_branch_61.py checks all states for a=b and a=b+1 through b64, every physical two-list word of total length at most9 and every tail state, small arbitrary three-list physical words against the best whole-list block order, and all small round-robin tail states against their O(k^2) midpoint construction and grid DP. It also audits the actual D4 cross-history counterexample. No optimizer is used; finite checks are diagnostics for the symbolic proofs above.
