# Two-list merge flows replace factorial atomic orders

Independent transition note, read against §§106,124,125. No main-text edits. This supplies a polynomial-size local routing lift when the next h-chain is the merge of two known increasing lists. It does not prove a near-linear schedule or an efficient exact integer optimization algorithm.

## 1. Setup and exact merge reward

Let $(\pi,P)$ be a reachable completed-prefix state, with next gap $h$ and with every modulo-$2h$ chain already forced increasing by $P$. In particular this holds if a legal completed gap-$2h$ pass occurred earlier. Each physical h-chain is
\[
 A_0,B_0,A_1,B_1,\ldots,
\]
where the A and B token lists are individually increasing for every compatible assignment. If their lengths are $a,b$, then $a=b$ or $a=b+1$.

A compatible local order is a monotone lattice path from $(0,0)$ to $(a,b)$ in the merge grid. A horizontal step at $(i,j)$ selects $A_i$ as the next smallest token; a vertical step selects $B_j$. Put the following arc rewards:
\[
 g_A(i,j)=(\min(b,i)-j)_+,
 \qquad g_B(i,j)=(\min(a,j+1)-i)_+.
 \tag{L1}
\]
The caps may be omitted on the natural alternating-chain domains, but keeping them makes the combinatorial meaning explicit.

**Reward lemma.** The sum of (L1) along the merge path is exactly the inversions of the original h-chain relative to its chosen increasing-key order, hence the actual complete insertion-pass move count.

Indeed, when $A_i$ is selected, its inversions with larger as-yet-unselected B tokens are those $B_l$ originally preceding it, namely $j\le l<\min(b,i)$. When $B_j$ is selected, its inversions with larger as-yet-unselected A tokens are $i\le l<\min(a,j+1)$. Each inversion is charged exactly when its lower-rank endpoint is selected. Same-list inversions are absent. For the two-token chain, A-first has reward zero and B-first reward one, providing an orientation check.

An equivalent second-selected-endpoint convention assigns A reward $(j-i)_+$ and B reward $(i-j-1)_+$; its total is the same. The formulation below uses only (L1).

## 2. Shared path flow and marked cut flow

For each chain C, introduce one nonnegative unit source-sink flow $f^C_e$ on its merge grid. Reward is counted once:
\[
 w(f)=\sum_C\sum_e g^C_e f^C_e.
 \tag{L2}
\]
For every threshold $1\le t<D$, introduce a two-layer copy of the same grid. Its source is $(0,0,\mathrm{before})$ and its sink is $(a,b,\mathrm{after})$. Horizontal/vertical grid arcs stay in their layer; an additional cut arc at every vertex $v=(i,j)$ goes from before to after. Let their flows be $F^{C,t,0}_e,F^{C,t,1}_e,z^{C,t}_v$. Require unit layered flow conservation and
\[
 F^{C,t,0}_e+F^{C,t,1}_e=f^C_e\quad\text{for every base arc }e.
 \tag{L3}
\]
Layer conservation implies $\sum_vz^{C,t}_v=1$. For integral flow, the base is one merge path and the threshold marks one vertex of that **same path**. Merely bounding $z_v$ by the base node-throughput would not supply this path-cut consistency; the two-layer flow is the relevant lift.

For a cut vertex $v=(i,j)$, token low-membership is
\[
 m_{A_l}(v)=\mathbf1_{l<i},\qquad m_{B_l}(v)=\mathbf1_{l<j}.
 \tag{L4}
\]
Its postpass physical low occupancy is instead
\[
 b_{C,l}(v)=\mathbf1_{l<i+j},
 \tag{L5}
\]
where $l$ is the index of the physical position in the h-chain. This separates named-token membership from physical sorted-prefix occupancy.

For each threshold and unordered chain pair, introduce joint cut laws $y^{t}_{CE,vw}$ with marginals $z^{C,t},z^{E,t}$. Delete cut vertices or pair entries violating fixed-history downclosure $u\to v$ through membership (L4). Impose cardinality
\[
 \sum_C\sum_{v=(i,j)}(i+j)z^{C,t}_v=t.
 \tag{L6}
\]
Optional but useful cross-threshold constraints are token nesting
\[
 \sum_v m_u(v)z^{C,t}_v
 \le\sum_v m_u(v)z^{C,t+1}_v
 \quad\text{for every token }u\in C.
 \tag{L7}
\]
Postphysical ideal constraints may be added using (L5), for position differences in $S^+=\langle S,h\rangle$, as in §125. Every listed constraint is satisfied by real assignments.

## 3. Height-moment terminal and transition theorem

Choose $1\le q\le D$ in the postpass semigroup $S^+$. At cut vertex $v$, let
\[
 d_{rC}(v)=\#\{\text{positions in C with residue r modulo q and index }l<i+j\}.
 \tag{L8}
\]
Derive the moments exactly from cut marginals:
\[
 \begin{aligned}
 \mu^t_r&=\sum_{C,v}d_{rC}(v)z^{C,t}_v,\\
 H^t_{rs}&=\sum_{C,v}d_{rC}(v)d_{sC}(v)z^{C,t}_v\\
 &\quad+\sum_{C<E,v,w}[d_{rC}(v)d_{sE}(w)+d_{rE}(w)d_{sC}(v)]y^t_{CE,vw}.
 \end{aligned}
 \tag{L9}
\]
Add the §124--125 PSD moment, fixed total first/second moment, unary height laws, and any valid postpass arithmetic height constraints. In particular
\[
 M^t=\begin{pmatrix}1&(\mu^t)^T\\\mu^t&H^t\end{pmatrix}\succeq0,
 \quad\sum_r\mu^t_r=t,\quad\sum_{r,s}H^t_{rs}=t^2.
\]
Define the relaxation value
\[
 \mathcal U_h^{\rm merge}=\max\left[w(f)+2\sum_{t,r,j}p^t_{r,j}|j-a_{t,r}|\right].
 \tag{L10}
\]

**Theorem L (polynomial merge-flow transition).** For every compatible actual assignment and every future gap suffix,
\[
 M_{\rm next}+M_{\rm suffix}\le\mathcal U_h^{\rm merge}.
 \tag{L11}
\]

**Proof.** The true chain orders are merge paths. Embed each path as integral base flow and, for threshold t, mark its actual low-token prefix using the integral layered flow. Its cut vertex records exactly how many A and B tokens are below t. Joint cut laws are point masses at the true cuts. Their memberships obey P; total cardinality is t; physical occupancies after sorting are exactly (L5). Formula (L9) is the true product expansion of heights, so the moment matrix is rank one and the unary laws are point masses. All valid postpass constraints hold. By the reward lemma, (L2) is the actual next-pass moves. The terminal objective is twice its actual postpass footrule, dominating postpass inversions and all future swaps by §111. Thus the actual reward-plus-suffix is bounded by its feasible objective and by the relaxation maximum. ∎

No global distribution of fractional chain cuts or fractional path choices is asserted. Shared fractional $f$ identifies base **edge marginals** across thresholds; different marked-flow decompositions need not correspond to one common probability law on complete paths. The actual integral embedding suffices for validity. Relaxing path integrality never licenses an exactness claim.

## 4. Exact integer lift: why nesting can replace global cycle consistency

If base and layered flows and pair-cut laws are integral, and all history-downclosure and nesting constraints (L7) are imposed, the feasible projection is exactly the possible local merge orders and rank assignments extending P. To see this, each threshold selects one cut on every chain's fixed merge path. The token low sets are nested by (L7) and have cardinalities 1 through D-1 by (L6). Append the empty and full endpoint sets. Each consecutive difference is therefore one token, defining a unique total rank order. All low sets are P-ideals, so that rank order extends P. On each chain, each low set is a prefix of the selected merge path; hence the constructed rank order restricts to precisely that path. It yields the actual local merge order and chain reward.

Conversely every compatible assignment embeds as described. Point-mass moment equations then force the unary height variance to zero, so the terminal objective is exactly twice postpass footrule. Thus this polynomial-size mixed-integer lift maximizes exact next reward plus twice poststate footrule. It is not an efficient continuous exact formulation: its integer optimization can remain difficult. Dropping integrality gives the valid continuous transition relaxation (L11).

Cycle cuts can still strengthen the relaxed system, but are not required for its upper-bound correctness. For cross-list tokens A_i,B_j, the path-order marginal A_i before B_j is the sum of A_i-selection arc flows from states $(i,l)$ with $l\le j$. Explicit bounded cycle cuts may therefore be linked to base flows when desired. Their fixed/variable arc accounting must follow §106; no unproved complete cycle compression is claimed.

## 5. Polynomial size, and what remains unresolved

Each grid has $(a+1)(b+1)$ vertices and polynomially many arcs, rather than $\binom{a+b}{a}$ explicit merge orders. Let $V=\sum_C(a_C+1)(b_C+1)=O(D^2)$. Across all thresholds, base and marked flows require $O(DV)$ variables; full cut-pair factors require $O(DV^2)=O(D^5)$ variables. Height unaries and moment matrices have polynomial size since $q\le D$. All history, nesting and postphysical relations can be explicitly enumerated with polynomially many local-state tests. The formulation is polynomial in D even when the two lists are long.

This replaces the factorial local order bottleneck specifically for two known increasing lists. It does not prove that the continuous relaxation has a small integrality gap, that its objective decreases per pass, that spectral constraints appear cheaply, or that an entire useful schedule repeatedly has this two-list geometry. A general h-chain with many known lists would require a higher-dimensional grid whose size can again grow quickly with the list count.

The gain is a strict finite transition interface preserving the complete unweighted rank-pair reward once, all thresholds tied to a shared route flow, and actual postheight moments. It neither independently maximizes binary costs per threshold nor claims an exact Bellman complexity breakthrough.
