# A same-word obstruction to naive mobile displacement payment

This note addresses extending the §215 atom pairing proof to arbitrary inputs on the same quasiuniform jitter word Q. It proves an exact actual rank-traffic lemma and a local obstruction: ordinary home-cut misplacement, footrule, and logarithmic per-rank displacement cannot provide the atom proof's positive two-paid-step payment. It does **not** disprove a worst-input (O(B)) bound for Q, and the examples do not give a large worst-input lower.

## 1. Exact near-half transposition trajectory

For any (N>D\ge3), start from identity except exchange ranks 0 and D, at positions 0 and D. Denote this actual permutation (T_D). Take any descending distinct paid gaps

\[
D=q_0>q_1>\cdots>q_k>D/2,
\qquad \delta_j=q_{j-1}-q_j.
\tag{M1}
\]

Every gap (>D) is an actual no-op. After the complete passes (q_1,\ldots,q_k), the exact permutation is identity except

\[
\begin{aligned}
x_0&=q_k,& x_D&=D-q_k,\\
x_{q_j}&=q_{j-1},& x_{D-q_j}&=D-q_{j-1}\quad(1\le j\le k).
\end{aligned}
\tag{M2}
\]

These exceptional positions are distinct: the (q_j)'s are in the upper half, the (D-q_j)'s are in the lower half, and all gaps are distinct.

**Proof of the complete-pass interface.** Induct on j. Because (q_j>D/2), every nontrivial q_j-chain in the autonomous support ([0,D]) has at most two positions. The comparison at right endpoint (q_j) swaps ranks (q_{j-1}>q_j) at positions (0,q_j); its right endpoint has not been modified by earlier passes. The comparison at right endpoint D swaps ranks (D-q_j>D-q_{j-1}) at positions (D-q_j,D). For any other comparison within this support, the left position i lies in (0<i<D-q_j<D/2), so its rank is at most i: earlier lower-half modifications only decrease ranks. Its right position (i+q_j<D) has rank at least (i+q_j): earlier upper-half modifications only increase ranks. Hence it is ordered. The two swaps affect separate length-two chains. Padding outside ([0,D]) is an ordered larger rank interval, hence remains inert. Thus each complete pass makes exactly these two actual standard insertion moves and gives (M2).

The two swapped rank intervals have width \(\delta_j\). In the first swap, no physical middle token has rank strictly between (q_j,q_{j-1}): those ranks' home positions exceed the right endpoint (q_j), while earlier lower-half modifications only decrease ranks. In the second swap, all intermediate ranks exceed (D-q_j); earlier upper-half modifications only increase them. Each swap therefore reduces ordinary inversion count by exactly one. Consequently

\[
 W_j=2,\qquad
 \operatorname{Inv}(x^{(j)})=2D-1-2j.
\tag{M3}
\]

This is an exact sparse rank-traffic trajectory, not a closed-atom fragmentation or an arbitrary transposition path.

## 2. Footrule stalls and log inventory births persist through every paid pass

Let

\[
F(x)=\sum_i|x_i-i|,
\qquad E(x)=\sum_i\ln(1+|x_i-i|).
\]

In (M2), the two endpoint displacements are (q_k), and the two copies of each interior displacement are \(\delta_j\). Hence

\[
\boxed{F(x^{(j)})=2q_j+2\sum_{t\le j}\delta_t=2D,}
\tag{M4}
\]

while

\[
 E(x^{(j)})=2\ln(q_j+1)+2\sum_{t\le j}\ln(\delta_t+1).
\tag{M5}
\]

In particular every complete paid pass has

\[
 E(x^{(j-1)})-E(x^{(j)})
 =2\ln\frac{q_{j-1}+1}{(q_j+1)(\delta_j+1)}<0,
\tag{M6}
\]

since ((q_j+1)(\delta_j+1)=q_{j-1}+1+q_j\delta_j>q_{j-1}+1). Thus pairing any number of these paid events cannot create a positive payment from F or E. Every home-cut misplacement (C_m=\#\{i<m:x_i\ge m\}) is also unchanged: each such cut is monotone under successful inversion swaps, and (F=2\sum_m C_m) has zero drop.

For any fixed scale s, the normalized ordinary-inversion inventory (\operatorname{Inv}/s) pays only (1/s) per move on this trajectory, by (M3). Thus an asserted local coefficient exceeding (1/s), such as the atom pair coefficient (\ln(r/4)/(4r)) when (s\gg r/\ln r), fails for this inventory. This claim concerns fixed normalization over the paid segment; varying the normalization by pass is a different potential and needs its own ledger.

There is also a precise functional diagnosis. For any per-rank displacement inventory (P_f(x)=\sum_i f(|x_i-i|)), with (f(0)=0), this trajectory gives

\[
 P_f(x^{(j-1)})-P_f(x^{(j)})
 =2\bigl[f(q_{j-1})-f(q_j)-f(\delta_j)\bigr].
\tag{M7}
\]

Its local monotonicity requires superadditivity at these actual splitting scales. The linear function has zero payment; the logarithmic function has negative payment. This does not exclude other nonlinear displacement functions, history-dependent corrections, or nonlocal rank-flow potentials. It isolates the additional birth terms such methods must account for.

## 3. Embedding in the actual quasiuniform jitter word

Choose a scheduled gap q whose predecessor integer q+1 is absent from Q, and set (D=q+1). Every actual earlier gap is at least q+2>D, so it is a no-op on (T_D). All subsequent scheduled gaps exceeding D/2 follow (M1), regardless of dyadic anchors or phase records. The prefix therefore contains all the prescribed larger gaps; none is omitted to manufacture the example.

For the saved exact-r jitter word at (N=1024), the first suitable q is 1018. Its earlier scheduled gaps are 1023 and 1020; both are inert. The next paid regular gap is 1014. On (T_{1019}), these two complete passes make four moves, have zero footrule drop and strictly negative log-inventory drop. After the pair the exceptional positions/ranks are

\[
(0:1014),\ (1:0),\ (5:1),\ (1014:1018),\ (1018:1019),\ (1019:5).
\]

The full same-word near-half segment makes 260 actual moves while footrule stays 2038 and E rises from 13.8551 to 416.4993. The same construction works on the saved jitter words at N=4096 and 16384. These are finite directly verified embeddings, not an asymptotic claim that every admissible quasiuniform phase choice omits a particular integer. The parameterized lemma applies whenever such a hole exists.

## 4. Verification and scope

Run `C:\Python313\python.exe verify_agent_quasiuniform_mobile_displacement_obstruction_61.py`.

- 315 actual parameterized trajectories, including complete and arbitrary sparse near-half schedules for D=3,...,80, plus the three same-Q trajectories.
- 4,437 actual paid-pass state, cost, footrule, and log-birth checks; ordinary inversions are checked independently using an exact Fenwick counter on all small cases and the N<=4096 embeddings.
- Three full same-Q numerical insertion orbits, including final identity, independently reproduced by the existing C++ runner with its per-pass inversion/root-crossing checks.

| N | D | near-half moves | full-word moves | initial E | E after near-half segment |
|---:|---:|---:|---:|---:|---:|
| 1,024 | 1,019 | 260 | 877 | 13.8551 | 416.4993 |
| 4,096 | 4,085 | 264 | 1,513 | 16.6306 | 739.7058 |
| 16,384 | 16,342 | 262 | 2,385 | 19.4031 | 1,087.1365 |

The atom proof uses persistent ordered rank intervals and a positive partition-entropy drop. This mobile transposition instead splits each long displacement into additional shorter displacements while preserving the total transport length. Therefore a universal extension needs an actual ledger for these births or a different rank-traffic interface. The present result blocks the naive local displacement/inversion substitution; it leaves the arbitrary-input (O(B)) problem open.
