# Dynamic rank-band retree / temporal rebirth: explicit triangular orbit

This independent note supplements §§92, 95, 106, 109, 110. It gives an exact orbit and a rigorous temporal-rebirth counterexample. It does **not** establish a new asymptotic lower bound for optimally chosen Shellsort schedules: the witness schedule has (D-1) passes.

## 1. Exact triangular all-gap orbit

Let (D=2m), (m\ge1), take
\[
 x^{(0)}=(m,m+1,\ldots,2m-1,0,1,\ldots,m-1),
\]
and execute the legal decreasing schedule
\[
 (2m-1,2m-2,\ldots,2,1).
\]
Write (Z_h) for the state immediately **before** the gap-(h) pass. The following closed forms specify the whole orbit.

For (m\le h\le2m-1), set (r=2m-1-h). Then
\[
 (Z_h)_i=
 \begin{cases}
 m-r+2i,&0\le i\le r,\\
 m+i,&r<i<m,\\
 i-m,&m\le i<h,\\
 m-r-1+2(i-h),&h\le i<2m.
 \end{cases}
 \tag{T1}
\]
For (1\le h\le m), set (p=m-h). Then
\[
 (Z_h)_i=
 \begin{cases}
 i,&i<p\text{ or }i\ge m+h,\\
 p+1+2(i-p),&p\le i<m,\\
 p+2(i-m),&m\le i<m+h.
 \end{cases}
 \tag{T2}
\]
At (h=m), (T1) and (T2) agree. The initial (Z_{2m-1}) is (x^{(0)}).

### Theorem T: complete pass and pair counts

For every (1\le h\le2m-1), the complete gap-(h) insertion pass has exactly the swaps
\[
 (i,i+h),\qquad
 \max(0,m-h)\le i\le\min(m-1,2m-h-1),
 \tag{T3}
\]
exchanging ranks
\[
 (a,b)=(2i+h-m+1,\ 2i+h-m).
 \tag{T4}
\]
Thus all actual swaps have rank span (a-b=1), and
\[
 M_h=\min(h,2m-h),\qquad M=\sum_hM_h=m^2.
 \tag{T5}
\]

**Proof.** Define (Z_0) to be the identity permutation. Direct substitution in (T1) and (T2) shows that performing the disjoint transpositions (T3) transforms (Z_h) into (Z_{h-1}); their endpoints have the values (T4). There is no overlap: for (h\ge m) all starts are below (m\le h); for (h\le m) the starts occupy (h) consecutive residues (m-h,\ldots,m-1), and the right endpoints occupy (m,\ldots,m+h-1). Hence at most one prescribed transposition lies in each residue chain.

It remains to verify this is the actual complete chain sort, rather than merely some profitable swaps. The state after the transpositions has the following convenient form. If (h\ge m), let (l=2m-h):
\[
 (Z_{h-1})_i=
 \begin{cases}
 h-m+2i,&0\le i<l,\\
 m+i,&l\le i<m,\\
 i-m,&m\le i<h,\\
 h-m+1+2(i-h),&h\le i<2m.
 \end{cases}
 \tag{T6}
\]
Here every nontrivial (h)-chain has length two, and its values are (h-m+2i<h-m+1+2i). If (h\le m), let (p=m-h):
\[
 (Z_{h-1})_i=
 \begin{cases}
 i,&i<p\text{ or }i\ge m+h,\\
 p+2(i-p),&p\le i<m,\\
 p+1+2(i-m),&m\le i<m+h.
 \end{cases}
 \tag{T7}
\]
For (i=p+j), (0\le j<h), the two central values in its (h)-chain are (p+2j) and (p+1+2j). Any predecessor lies in the identity prefix and has value at most (p-1), while any successor lies in the identity suffix and has value at least (m+h=p+2h). A chain with no central pair lies wholly in the identity exterior. Therefore (T7) is (h)-sorted too.

Reconstruct (Z_h) from the (h)-sorted (Z_{h-1}) by reversing the transpositions (T3). Each transposition exchanges adjacent elements of a chain whose ranks are consecutive integers. It creates exactly one inversion in that chain, since every other rank is either below both or above both. Distinct transpositions affect distinct chains. Thus these are exactly all pre-pass chain inversions. Standard insertion sort performs each once, and produces (Z_{h-1}). Descending induction proves the full orbit, (T3), and (T4); counting the starts proves (T5). ∎

## 2. Linear repeated use of the same adjacent pair

Fix (1\le k\le2m-1), and let
\[
 q_k:=\min(k,2m-k).
\]
By (T4), the rank pair ((k,k-1)) is swapped exactly at gaps
\[
 h=m-q_k+1,\ m-q_k+3,\ldots,m+q_k-1.
 \tag{T8}
\]
Equivalently the gaps run from (|m-k|+1) to (2m-1-|m-k|), with parity (h\equiv k+m-1\pmod2). There are exactly (q_k) episodes, and at each such gap the start position is
\[
 i=(k-h+m-1)/2.
 \tag{T9}
\]
To check (T8) algebraically, substitute (T9) into the four inequalities in (T3): these give precisely (|m-k|+1\le h\le2m-1-|m-k|), together with the parity constraint. No assumption about an optimizer is used.

The central pair ((m,m-1)) therefore swaps (m) times, at odd gaps (2m-1,2m-3,\ldots,1). At these gaps its positions are
\[
 ((2m-1-h)/2,\ (2m-1+h)/2).
\]
The rank interval is always ([m-1,m]), and its fixed rank-tree LCA is unchanged. Thus a proposed per-pair (O(\log D)) rebirth bound fails by a factor of order (D/\log D), even for minimum-rank-span swaps.

For (m=2), the theorem gives exactly
\[
 (2,3,0,1)\xrightarrow{3}(1,3,0,2)
 \xrightarrow{2}(0,2,1,3)\xrightarrow{1}(0,1,2,3),
\]
with moves ((1,2,1)). Its four actual swaps are ((2,1),(1,0),(3,2),(2,1)): three distinct rank pairs and four episodes.

## 3. Exact weighted rectangle check, distinct from swap count

The initial threshold area from §92 is
\[
 A_k(x^{(0)})=m q_k.
 \tag{T10}
\]
Indeed, if (k\le m), all (m) ranks in the first block are above threshold and exactly (k) ranks in the second block are below it. If (k\ge m), exactly (2m-k) ranks in the first block are above threshold and all (m) ranks of the second block are below it. Within-block sequences are increasing, so they contribute no threshold inversions.

All swaps have span one, so threshold (k) is crossed only by pair ((k,k-1)). Its active gaps (T8) form an arithmetic progression centered at (m), whence
\[
 \sum_{\text{episodes of }(k,k-1)}h=m q_k=A_k(x^{(0)}).
 \tag{T11}
\]
Summing gives the exact distinction
\[
 \boxed{\sum_e h_e(a_e-b_e)=m\sum_kq_k=m^3,
 \qquad \sum_e1=\sum_kq_k=m^2.}
 \tag{T12}
\]
For the central pair alone, weighted energy is (1+3+\cdots+(2m-1)=m^2), while its swap count is (m). In the four-element red-team orbit the energy is (3+2+2+1=8), while swaps number (4).

The initial ordinary inversion count is also (m^2), since every rank in the first block exceeds every rank in the second block. Each span-one swap reduces ordinary inversion count by exactly one, so the orbit attains the elementary bound (M\le\operatorname{Inv}(x^{(0)})). This is consistent with the interval-particle transport theorem: new smaller rank-interval particles inherit distinct old particles without copying. The *same endpoint pair* can re-enter using different ancestral particles at different times.

## 4. Dynamic retree implications and precise remaining gap

A strictly shrinking rank-interval lineage does not bound the number of episodes assigned to one static rank pair: the central pair above receives (m) distinct lineages. Nor can the total physical-gap rectangle energy be identified with unweighted moves: the exact values are (m^3) versus (m^2).

The counterexample rules out the following proof shortcuts:

- one retirement event per rank pair or per fixed LCA;
- (O(\log D)) temporal multiplicity of an arbitrary rank pair;
- using only rank span to charge rebirth, because every exchange here has span one;
- interpreting interval-particle nonbranching as one globally unique episode for each endpoint pair.

It does **not** rule out an (O(D\log D)) upper bound for a carefully chosen short schedule. This schedule uses (2m-1=D-1) passes and the witness has (m^2=\Theta(D^2)=\Theta(D\cdot\#\mathrm{passes})) swaps. Its value is that it forces any dynamic retree certificate to retain physical-gap/time information, or a schedule-specific restriction that prevents many distinct ancestral particles from flowing into the same small rank interval.

The outstanding complexity theorem would need to control the count of those *distinct incoming lineages* along a short, correlated schedule. Interval nesting, static LCA uniqueness, and §92's weighted telescope by themselves do not provide that bound. This is a structural obstruction and explicit actual-orbit theorem, not an exact-Bellman rephrasing or a claimed resolution of optimal Shellsort complexity.
