# Actual home-transport births: exact ledger, universal near payment, far-traffic target

This note develops a birth-aware arbitrary-input interface on actual complete Shellsort passes. The exact ledger alone is a reexpression, not a solution. Its additional theorem is a **universal near-birth payment by the mandatory comparison budget**, valid for any word and any input. With the separately proved spectral checkpoints, the unresolved \(O(B)\) question is localized precisely to positive far wrong-way net traffic.

## 1. Exact complete-pass transport identity

Consider a complete gap q-pass on N distinct ranks \(0,\ldots,N-1\). Let \(p_a,p'_a\) be the actual positions of rank a before and after the pass, and

\[
F=\sum_a|p_a-a|,\quad F'=\sum_a|p'_a-a|,\quad
D=\sum_a|p'_a-p_a|.
\]

Define the positive home-transport birth length

\[
\beta_q=\frac12\sum_a
\bigl(|p'_a-a|+|p'_a-p_a|-|p_a-a|\bigr)\ge0.
\tag{BT1}
\]

This is computed from actual rank positions and homes, without using the move count W. For a rank that moves away from home, it counts the away segment; for a rank crossing its home, it counts the overshoot on the new side. Motion toward home without overshoot contributes zero. Direct expansion gives

\[
D=F-F'+2\beta_q.
\tag{BT2}
\]

Each q-chain is sorted within its original physical support. In chain coordinates, W is its Kendall inversion count, while \(D/q\) is the sum of its Spearman footrule. The classical inequalities \(\operatorname{Inv}\le\operatorname{Footrule}\le2\operatorname{Inv}\), applied chain by chain, imply

\[
T_q=D/q-W,\qquad 0\le T_q\le W.
\tag{BT3}
\]

Thus the exact actual-pass ledger is

\[
\boxed{W=\frac{F-F'}q+\frac{2\beta_q}q-T_q.}
\tag{BT4}
\]

Ordinary home footrule is monotone under each successful inversion swap, so \(F-F'\ge0\). Consequently

\[
0\le\beta_q/q\le W,\qquad
W\le(F-F')/q+2\beta_q/q\le2W.
\tag{BT5}
\]

For a whole actual execution, put \(\mathcal D=\sum_j(F_{j-1}-F_j)/q_j\), \(\mathcal P=\sum_j\beta_j/q_j\). Then

\[
W_{\rm total}=\mathcal D+2\mathcal P-\sum_jT_j,
\qquad W_{\rm total}=\Theta(\mathcal D+\mathcal P).
\tag{BT6}
\]

The latter constants can be taken from \(W/2\le\mathcal D+\mathcal P\le2W\). These statements identify a positive birth quantity that may be bounded independently; they do not themselves bound it.

## 2. Rank-cut interpretation and a universal budget payment

For a physical unit cut c, between positions \(c-1,c\), a rank-a net movement contributes birth if it crosses in the wrong direction relative to its home:

- moving left across c with \(c\le a\): a high rank enters the left side;
- moving right across c with \(c>a\): a low rank enters the right side.

Summing these **net** wrong-way cut crossings over a,c is exactly \(\beta_q\). This is not the number of all elementary swap crossings; each rank has only one net interval in a complete pass. The turning credit \(T_q\) accounts for the difference between the chain inversion reward and the endpoint transport inventory.

Call such a birth crossing near when its far endpoint is within q of the home: for left motion use endpoint \(c-1\), so \(a-(c-1)\le q\); for right motion use endpoint c, so \(c-a\le q\). Otherwise call it far. Let

\[
\beta_q=\beta_q^{\rm near}+\beta_q^{\rm far}.
\]

Each moving rank contributes at most q near crossings, because its net motion has one direction. Only tokens in nontrivial q-chains can move. If these chains have lengths \(\ell\ge2\), their total token count is at most

\[
\sum_{\ell\ge2}\ell\le2\sum_{\ell\ge2}(\ell-1)=2(N-q).
\]

It is also at most N. Therefore, for every actual complete pass \(1\le q<N\),

\[
\boxed{\beta_q^{\rm near}/q\le\min(N,2(N-q))\le2(N-q).}
\tag{BT7}
\]

For inert gaps \(q\ge N\), births vanish. For **any** prescribed word, including repeats or arbitrary order,

\[
\boxed{\sum_j\beta_{q_j}^{\rm near}/q_j\le2B_N(Q),
\qquad B_N(Q)=\sum_j(N-q_j)_+.}
\tag{BT8}
\]

This bound does not need quasiuniformity, AL3, an insertion-length cap, a particular source, or a budget asymptotic. It is a genuine compression of near fragment births through net rank transport and the exact number of nontrivial-chain tokens.

For the previous endpoint-transposition trajectory \(T_D\), every near-half paid pass has \(D_{\rm net}=4q\), \(\Delta F=0\), \(\beta_q/q=2=W\), and \(T_q=2\). All of its birth crossings are near. Thus (BT8) actually pays that obstruction's transport fragments, instead of requiring a false local entropy decrease.

## 3. Conditional reduction on spectral refinements of the quasiuniform word

Call a band controlled only when the selected word has every old band required by its separate spectral checkpoint theorem. Suppose that, at entry to each such dyadic band \([m/2,m)\), every actual prefix output has

\[
F_{\rm entry}\le C N m\psi(m).
\tag{BT9}
\]

The factor \(\psi\) is a proved property of the selected word; it is not inferred from AL3 or quasiuniformity alone. Since q is at least m/2 and F is monotone,

\[
\sum_{j\text{ in band}}\frac{F_{j-1}-F_j}{q_j}
\le\frac2m F_{\rm entry}
\le2CN\psi(m).
\tag{BT10}
\]

Summing (BT10) over controlled bands gives \(O(N\ln N\,\psi(N))\). The uncontrolled portions must be paid separately; a spectral bound is not assumed at every band.

For the single-band construction, the top band contributes \(O(N)\) by \(F_0\le N^2\) and \(q\ge N/2\). Its finitely many uncontrolled lower bands contribute \(O(N)\): the fixed earlier coprime gaps H and H-1 give the separately established \(W_{\rm low}=O(N)\), and (BT5) gives \(\mathcal D_{\rm low}\le2W_{\rm low}\).

For the weighted construction, put \(t_N=2\sqrt{\ln\ln N}\) and \(b_N=\lfloor t_N/(4\ln2)\rfloor\). If an old window at \(m=N/2^u\) is missing, then \(u\le b_N\), so its current stages satisfy \(q\ge N/2^{b_N+1}\). Across all missing top windows, including the top band, monotonicity gives the single depletion payment

\[
\mathcal D_{\rm missing}\le
\frac{2^{b_N+1}}N\sum_{j\rm\ missing}(F_{j-1}-F_j)
\le2^{b_N+1}N
=O(Ne^{t_N/4}).
\tag{BT10a}
\]

No stage count or stage-wise spectral estimate is used in this payment. The fixed uncontrolled small stages again contribute \(O(N)\) by \(\mathcal D_{\rm low}\le2W_{\rm low}\). Thus the respective total bounds are

\[
\begin{aligned}
\mathcal D_{\rm single}&=O(N+N\ln N\,\psi(N)),\\
\mathcal D_{\rm weighted}&=O(N+Ne^{t_N/4}+N\ln N\,\psi(N)).
\end{aligned}
\]

In both selected constructions this simplifies to

\[
\mathcal D=O(N\ln N\,\psi(N)).
\tag{BT11}
\]

For the separately proved single-scale choice \(\psi(N)=O((\ln N)^{1/7})\), this is \(O(N(\ln N)^{8/7})=o(B)\). The stronger weighted spectral refinement with \(\psi(N)=O(e^{2\sqrt{\ln\ln N}})\) likewise gives \(\mathcal D=o(B)\), since

\[
\frac{\ln\ln N\,e^{2\sqrt{\ln\ln N}}}{\ln N}\longrightarrow0,
\quad B=\Theta(N\ln^2N/\ln\ln N).
\]

Combining (BT6) and (BT8), on either such selected family the arbitrary-input upper is equivalent to the remaining positive traffic bound:

\[
\boxed{
W_Q(x)=O(B)\text{ uniformly in x}
\quad\Longleftrightarrow\quad
\sum_j\beta_{q_j}^{\rm far}(x)/q_j=O(B)\text{ uniformly in x}.
}
\tag{BT12}
\]

The forward implication follows from \(\beta_j^{\rm far}/q_j\le W_j\); the reverse follows from (BT4), the depletion bound and the universal near payment. No uniform far-traffic bound is proved here.

## 4. Dyadic LCA classification: a paid part and the remaining interface

Pad the position/home line to a power-of-two interval. Assign a wrong-way birth crossing to the smallest dyadic interval containing rank a and its far endpoint t (t=c-1 for left motion, t=c for right motion). For one rank, all crossings whose assigned interval length is at most \(2q\) lie inside the single ancestor interval of maximum allowed length; their number is at most \(2q\). By the same nontrivial-chain count, their normalized sum is at most \(4(N-q)\) per pass and at most \(4B\) globally.

This gives a rigorous LCA payment for small ancestral blocks. It does not make large LCA size synonymous with large home distance: a cut beside a dyadic boundary may have a large LCA despite being near home. For this reason the distance-based partition in section 2 is the sharper obstruction-free reduction.

For each remaining large interval I, a single rank has at most \(|I|/2\) assigned birth cuts, all in the child opposite its home. This supplies an exact local capacity, but does not cap repeated net wrong-way motion across different passes. Bounding that repetition, using the actual prefix rank constraints or the coupled threshold ideals, remains the substantive open step. A fixed cut's aggregate home misplacement is monotone, yet opposite favorable transport can replenish the wrong-way traffic while preserving that aggregate; monotonicity alone does not pay these births.

## 5. Actual audit and its limits

Run `C:\Python313\python.exe verify_agent_actual_birth_traffic_ledger_61.py`.

- 3,618 exact complete-pass ledgers, checked with integer positions, exact rational normalization and actual standard insertion moves.
- 744 independent large-gap checks for N=3,...,80, explicitly enumerating physical unit cuts rather than using the near-birth closed formula, and checking the \(2(N-q)\) nontrivial-token count.
- Seven full actual orbits on the saved N=1024 jitter word, independently agreeing with the existing C++ numerical sorter.
- Three additional arbitrary `(2,1)` words on reversed-high/ascending-low parity sources verify positive far birth traffic; far traffic is not universally zero.

The seven same-Q test sources happen to have zero far birth traffic. This is a finite observation at the dense max-128 regime, not a theorem for the asymptotic family. In particular the separately constructed constrained-coset phases admit growing actual insertion lengths, so no constant key cap is assumed here.

The audit records each pass's footrule depletion, positive birth length, near/far split and turning credit. The new proven payment is (BT8); the general-input \(O(B)\) objective still requires (BT12)'s far-traffic bound.
