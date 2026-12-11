# Quasiuniform AL3 phases can preserve growing actual insertion lengths

This independent note investigates an arbitrary-input route beyond the closed-atom theorem. It proves that **AL3 plus quasiuniform spacing alone does not imply a constant insertion-length cap**, even on an actual prefix-inert input. It also shows that these two assumptions alone do not force a constant residue-walk spectral gap. It does not disprove an amortized worst-input (O(B)) bound: the growing insertion is a local witness, not an asymptotic total-cost lower. Any uniform upper based on these assumptions needs genuine amortization or an additional selection property.

## 1. Constrained quasiuniform phases retaining AL3

Let (M\) be dyadic, (J=M/2\),

\[
r=r_M=\left\lceil\max\left(128,16\ln M/\ln\ln M\right)\right\rceil,
\qquad b=J/r.
\]

Fix a power of two (d\ge4\) with (8d\le r\). Partition ([J,M)\) into the usual r integer cells, with (a_j=J+\lfloor jJ/r\rfloor\), (w_j=a_{j+1}-a_j\). Independently choose one integer from each central window

\[
 a_j+\lceil w_j/4\rceil\le g_j\le a_j+\lfloor3w_j/4\rfloor,
 \qquad g_j\equiv1\pmod d.
\tag{C1}
\]

Exactly r distinct points are chosen. Their geometry has minimum adjacent spacing at least (b/4\), maximum spacing and endpoint holes at most (2b\), as in the unconstrained central-jitter construction.

**Existence lemma.** For every dyadic (M\ge M_0=2^{32768}\) and every such d, there is a tuple (C1) satisfying the original AL3:

\[
\sum_j\operatorname{dist}(g_j,u\mathbb Z)>u/4
\qquad(2\le u\le J).
\tag{C2}
\]

The huge cutoff is a conservative existence threshold. It makes no prediction about finite costs. Write (L=\ln M\). Then (\ln L>10\), (r\le4L\), (b\ge128\), and every physical central-window length \(\ell\ge b/2-2\) contains at least \(\ell/d-1\ge rd\) coset points. These inequalities follow, for example, from (e^L\ge L^6/720\), (d\le r/8\le L/2\), and (r\le4L\).

For moduli (u\mid d\), each distance in (C2) is 1, so its sum r exceeds (u/4\) deterministically.

For (u\le rd\), (u\nmid d\), the residue cycle of the coset (1+d\mathbb Z\) has (v=u/\gcd(d,u)\ge2\) equally spaced points. At least a quarter of its points have distance (>u/4\). To check the only short-cycle cases: for (v=3\), at least one point suffices; for (v=2\), (u=2a\), (a=\gcd(d,u)\), and (u\nmid d\) forces (a=d\ge4\), so the point (a+1\) has distance (a-1>a/2\). For (v\ge4\), an open half-circle contains at least (v/2-1\ge v/4\) points. Each draw window contains a complete residue cycle, and full cycles occupy at least half its points. Hence at least (1/8\) of each draw population is individually sufficient to make (C2) hold. Independence bounds failure for all these moduli by

\[
rd(7/8)^r\le r^2(7/8)^r<1/4.
\tag{C3}
\]

For (rd<u\le8b+12\), call a draw small if its distance is at most (u/(2r)\). In a physical interval of u consecutive integers, the small residue arc has total span at most (u/r\) and at most two components; thus it contains at most (u/(rd)+2\) members of (1+d\mathbb Z\). Split a physical window into full u-periods and one remainder. Its small-draw probability is at most

\[
p_j\le\frac{2d}{\ell_j}(\ell_j/u+1)(u/(rd)+2)
=2(1/r+2d/u)(1+u/\ell_j)<120/r,
\tag{C4}
\]

using \(u>rd\), \(\ell_j\ge b/2-2\), and \((8b+12)/(b/2-2)<17\). A failure of (C2) requires at least \(\lceil r/2\rceil\) small draws, so its probability is at most

\[
2^r(120/r)^{r/2}=\exp[-f(r)],
\qquad f(v)=\tfrac12v\ln(v/480).
\]

At (r_0=16L/\ln L\), monotonicity gives

\[
f(r)\ge f(r_0)
=8L\left(1-\frac{\ln\ln L}{\ln L}-\frac{\ln30}{\ln L}\right)>2L.
\tag{C5}
\]

Indeed \(\ln\ln L/\ln L\le1/e<3/8\), \(\ln30<7/2\), and \(\ln L>10\) leave a bracket greater than (11/40\). A union over at most M moduli costs less than (M^{-1}\).

For (u>8b+12\), failure is deterministically impossible: a full residue cycle within ([J,M)\) contains a linear run of individually bad values with physical span greater than (2b\), and the covering mesh must hit it. Thus the total failure probability is below one, proving the lemma. All r draws lie in one congruence class, but remain independently chosen and geometrically separated; no uniform distribution over the whole band is presumed.

## 2. Earlier semigroup holes force a genuine long insertion

Choose a sufficiently large base band M, a power of two d with

\[
r_M/16<d\le r_M/8,
\qquad K=d/4.
\]

Choose a dyadic array length N satisfying

\[
(K+1)M\le N<2(K+1)M.
\]

For every band from M up through N, choose valid constrained phases from section 1, all with this same d. This is permitted since (r_{M'}\ge r_M\) for these large bands. For (M_0\le M'<M\), use the same existence lemma with d=4, retaining quasiuniformity in all sufficiently large bands; in the finitely many bands below (M_0\), use any original valid AL3 phases. Include all original anchors (T_{M'}=\{M'/2,3M'/4,M'-1\}\) and baseline (1,\ldots,255\). The resulting complete word has exactly the old phase sizes, quasiuniformity above a fixed cutoff, the same budget order, and the original all-local drift obstruction.

Take any regular target gap q in the base phase. It has (q\equiv1\pmod d\), (q<M\), and (Kq<N\). Every earlier gap exceeds q and is congruent to (0,1\), or (-1\) modulo d: the anchors are divisible by d, middle anchors likewise, and (M'-1\equiv-1\).

Let S be the positive additive semigroup of earlier gaps. If (kq\in S\) for (1\le k\le K\), its representation uses at most (k-1\) generators, since every earlier gap is strictly larger than q. Its residue is therefore represented by an integer t with

\[
-(k-1)\le t\le k-1.
\]

But (kq\equiv k\pmod d\), and (1\le k-t\le2k-1<d\). This is impossible. Thus

\[
\boxed{q,2q,\ldots,Kq\notin S.}
\tag{C6}
\]

The positions (0,q,\ldots,Kq\) form an antichain in the **actual** completed-prefix order poset. Impose the reverse rank order

\[
x_0>x_q>\cdots>x_{Kq}.
\]

Adding these chain arcs to the old position-order arcs remains acyclic: a cycle would require an old forward path between two of these antichain positions. Assign distinct numerical ranks by a topological ordering. Every earlier complete gap pass is an actual no-op on this fixed input. At the target q-pass, the insertion whose original endpoint is Kq moves past all K earlier values of that q-chain, making exactly K exchanges. The target pass costs at least (K(K+1)/2\) on this chain.

Since \(\ln N=\ln M+O(\ln r_M)\), this gives an infinite valid family with

\[
\text{an actual key insertion of length }K
=\Omega(\ln N/\ln\ln N).
\tag{C7}
\]

Consequently AL3 and quasiuniform spacing do not imply a universal constant key-insertion cap. This is stronger than merely detecting absent 2q: the whole growing target chain is feasible under one numerical input and all prescribed earlier complete passes.

## 3. Why spectral selection adds a substantive assumption

At an old dyadic anchor m divisible by d, every earlier constrained regular gap has residue 1 modulo d; anchors have residue 0 and the remaining mandatory records residue -1. In the normalized residue-walk Laplacian convention

\[
\mathcal E(k)=\frac1s\sum_g|e^{2\pi i kg/m}-1|^2,
\]

the nonzero mode (k=m/d\) has

\[
\mathcal E(m/d)\le4\sin^2(\pi/d)=O(d^{-2}).
\tag{C8}
\]

This applies at, for example, anchor (m=M/2\) after the base and all larger phases have completed. Hence the spectral gap can tend to zero despite AL3 and quasiuniform geometry. A phase selection with an additional proved spectral lower bound is stronger than the AL3-only choice; it must not be silently attributed to every §215 phase.

This does not establish a matching lower on total moves for the slowly mixing phases, nor exclude a different amortized (O(B)\) argument. The existing endpoint-transposition fragment births and this growing insertion are separate constraints on such an argument: it must both account for births and permit more than constant work per insertion.

## 4. Concrete actual audit

Run `C:\Python313\python.exe verify_agent_coset_quasiuniform_long_insertion_61.py`.

- Four exact-r central-coset phases at (M=65536,131072,262144,524288\), with d=16, each checked against every AL3 modulus and actual min/max spacing: 491,516 modulus checks.
- 129 large-parameter checks at dyadic exponents 32768 through 65536, supplementing the analytic existence proof.
- A full C++ topological rank construction at (N=524288\), target (q=65393\), (K=7\). It assigns one fixed distinct-rank input, executes all 394 prescribed earlier complete passes, and verifies zero prefix moves. The actual target pass makes 28 moves; the insertion at endpoint (7q\) makes exactly seven exchanges.
- The C++ rank assignment hash is `129366749557270667` under the recorded FNV-style recurrence, making the deterministic numerical witness reproducible without storing half a million ranks in the audit JSON.

The verifier uses the full actual prefix; lower-band phase choices may be any valid original phases because their gaps are smaller than q and therefore occur later. No numerical finite-case result is extrapolated to obtain (C7); its growth follows from the analytic construction and residue argument.
