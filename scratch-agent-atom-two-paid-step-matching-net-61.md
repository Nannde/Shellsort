# Actual two-paid-step entropy and a matching quasiuniform drift-killer family

This note strengthens the actual-source conclusion of §212 for a **new quasiuniform refinement**. It does not assert the upper bound for every net-augmented or random-plus-net word in §212. Write (W) for successful insertion moves. There exists an exact-(r_M), all-local drift-killer family for which the same source (A_{N/2}) has

\[
 W=\Theta\!\left(\frac{N\ln^2N}{(\ln\ln N)^2}\right).
\tag{P0}
\]

The upper also holds for every ordered direct sum of closed atoms and singletons on that family. This is a source-class result, not an arbitrary-input upper. Full comparison count includes the prescribed pass baseline: (C=B+W-R\ge B), and remains (\Theta(B)=\Theta(N\ln^2N/\ln\ln N)). Neither proof transfers cost between different words or assumes gap insertion is cost-monotone.

## 1. Exact local interface on actual rank intervals

Use the established closed atom

\[
A_h=(1,3,\ldots,2h-1,0,2,\ldots,2h-2),\qquad
\Phi(A_h)=2h\ln(2h),\quad\Phi(\text{singleton})=0.
\]

For (h=q+\eta<2q), the actual complete (q)-pass costs (q) and leaves, in their actual ordered rank intervals,

\[
A_\eta\oplus 1\oplus A_{q-\eta-1}\oplus1\oplus A_\eta.
\tag{P1}
\]

Empty atoms are omitted. Let the big child next pay at (q'=q-\Delta), with quotient one, and suppose the two first side atoms remain inactive through this pass. There may be any intervening records inert on this lineage. Put

\[
\eta'=q-\eta-1-q'=\Delta-\eta-1\ge0.
\]

The actual resulting ordered intervals are

\[
A_\eta\oplus1\oplus A_{\eta'}\oplus1\oplus
A_{h-2\Delta}\oplus1\oplus A_{\eta'}\oplus1\oplus A_\eta.
\tag{P2}
\]

Thus (\eta+\eta'=\Delta-1), (W_{\rm pair}=q+q'=2q-\Delta). The four side atoms and four singletons have total physical mass (4\Delta), and each has physical size at most (2\Delta). Partition entropy gives

\[
\boxed{\Delta\Phi_{\rm pair}\ge4\Delta\ln(h/\Delta).}
\tag{P3}
\]

Indeed each small piece contributes its mass times (\ln(2h/s)\ge\ln(h/\Delta)); the big piece contributes a nonnegative amount. This includes (\eta=0) and (\eta'=0). If (q'=q-b), (q\ge4b), and (0\le\eta<b), then

\[
\eta'=b-\eta-1,\quad h''=h-2b,\quad W_{\rm pair}=2q-b,
\qquad
\frac{\Delta\Phi_{\rm pair}}{W_{\rm pair}}
\ge2\frac bq\ln(q/b).
\tag{P4}
\]

These are identities and inequalities for two actual paid steps, not a surrogate certificate.

## 2. Matching upper on quasiuniform bands

Let (J=M/2), (r=r_M\ge128), (b=J/r). Assume each sufficiently large band ([J,M)) has exactly (r) regular gaps, with consecutive regular spacing at least (b/4), all consecutive spacings and endpoint holes at most (2b). Add the three exceptional records

\[
T_M=\{J,3M/4,M-1\}.
\]

The full word is strictly descending. Dyadic anchors imply that every actual active atom has (h<2q), hence quotient one. Exact fragmentation after the preceding full record gives the integer bound (h\le q_{\rm prev}-1). Since (q_{\rm prev}-q\le2b), a paid regular record has (\eta=h-q\le2b-1<2b). Its two side atoms are (<2b<J), so cannot reactivate in this band.

Cut regular records at every exceptional record, assigning an overlap with (T_M) to the exceptional set. There are at most four regular runs. Each atom entering a run has a single big-child paid lineage; pair consecutive **paid** events on that lineage, skipping inert regular records. For such a pair, the next paid record is the largest later regular record at most the first big child's half-size. If it exists in that run, let (p) be its immediately preceding full regular record; if it is adjacent to the first paid record, take (p=q). The big child's integer half-size is at most (p-1), so (\eta'\le p-q'-1\le2b-1). Hence (\Delta=\eta+\eta'+1\le4b-1<4b), even when (b=J/r) is nonintegral. Therefore

\[
 b/4\le\Delta=\eta+\eta'+1<4b,
 \qquad h\ge J,\qquad q+q'\le2M=4J.
\]

Equation (P3) yields the uniform payment

\[
\boxed{\Delta\Phi_{\rm pair}\ge
 \frac{\ln(r/4)}{4r}\,W_{\rm pair}.}
\tag{P5}
\]

At most one paid event is left over per entering lineage. Its gap is no larger than that lineage's entering half-size, so all leftovers in a run cost at most the entering half-mass, itself at most initial half-mass (H_0\le N/2). Each exceptional pass also costs at most (H_0). Thus leftovers plus exceptions cost at most (7H_0) per band. Finite uncontrolled lower bands cost (O(H_0)), with a constant depending only on their fixed cutoff.

All pair drops are actual disjoint drops of the global potential; there is no double charge when a side atom activates in a later band. Hence

\[
 W_{\rm paired}\le
 \left(\max_{M\le N}\frac{4r_M}{\ln(r_M/4)}\right)\Phi_{\rm initial}.
\tag{P6}
\]

Since (\Phi_{\rm initial}\le N\ln N) and

\[
r_M=\left\lceil\max\left(128,\frac{16\ln M}{\ln\ln M}\right)\right\rceil,
\quad
\max_{M\le N}\frac{r_M}{\ln(r_M/4)}
=O\!\left(\frac{\ln N}{(\ln\ln N)^2}\right),
\]

we obtain (W=O(N\ln^2N/(\ln\ln N)^2)+O(N\ln N)) for this actual atom source class.

## 3. An exact-r quasiuniform family retaining every local drift obstruction

Here is a positive-probability construction, used only to establish existence. For sufficiently large dyadic (M), partition ([J,M)) into (r=r_M) consecutive integer cells

\[
a_j=J+\lfloor jJ/r\rfloor,\qquad
w_j=a_{j+1}-a_j.
\]

Independently draw one integer (g_j=a_j+t_j) from each central window

\[
\lceil w_j/4\rceil\le t_j\le\lfloor3w_j/4\rfloor.
\tag{P7}
\]

The points are distinct and number exactly (r). For (b\ge3), their spacing is between (b/4) and (2b), with endpoint holes at most (2b). Every window contains at least (b/2-2) integers.

We prove that a tuple can simultaneously satisfy

\[
\sum_{j=0}^{r-1}\operatorname{dist}(g_j,d\mathbb Z)>d/4
\quad(2\le d\le J),
\tag{P8}
\]

the original phase drift property AL3. One conservative cutoff is (M_0=2^{512}). For (M\ge M_0), write (L=\ln M). Then (\ln L>5), (r\le4L), (b\ge128), and each window length (\ell_j\ge r). For example (b\ge e^L/(8L)), and (e^L\ge L^4/24) proves these last two inequalities throughout this range.

For (d<r), every draw window has length at least (d). In any such integer interval, at least (1/8) of the entries have distance (>d/4): a complete residue period has at least (d/4) such entries, and complete periods occupy at least half the interval. Therefore the probability that (P8) fails for some (d<r) is at most (r(7/8)^r<1/4).

For (d>8b+12), failure is deterministically impossible. The interval ([J,M)) contains a full residue cycle because (d\le J). Its residues of distance (>d/4) form a circular arc; after splitting at the interval boundary, one integer run has physical span at least (d/4-3>2b). The covering mesh must hit this run, producing an individually sufficient witness.

For (r\le d\le8b+12), call a draw small if its distance is at most (d/(2r)). In a window of \(\ell\) consecutive integers, counting the repeated residue arc gives

\[
 p_j\le(1/r+1/d)(1+d/\ell_j)
 =1/r+1/d+d/(r\ell_j)+1/\ell_j.
\]

This bound follows by splitting the window, starting at its first entry, into complete periods and one remainder of fewer than (d) entries. Each part contains at most (d/r+1) small residues, and there are at most \(\ell_j/d+1\) parts. Since \(\ell_j\ge r\) and

\[
\frac d{\ell_j}\le\frac{8b+12}{b/2-2}
=16+\frac{88}{b-4}<17,
\]

we have (p_j\le20/r). A failure of (P8) requires at least \(\lceil r/2\rceil\) small draws: otherwise more than half contribute (>d/(2r)). Independence and a union over subsets bound its probability by

\[
 2^r(20/r)^{r/2}
 =\exp[-f(r)],\qquad f(v)=\tfrac12v\ln(v/80).
\]

For (r_0=16L/\ln L), monotonicity of (f) in this range gives

\[
 f(r)\ge f(r_0)
 =8L\left(1-\frac{\ln\ln L}{\ln L}-\frac{\ln5}{\ln L}\right)
 >7L/3.
\]

Here \(\ln\ln L/\ln L\le1/e<3/8\) and \(\ln5/\ln L<1/3\). Union over at most (M) moduli costs less than (M^{-4/3}). The total failure probability is below one, proving existence of an exact-r central-jitter tuple satisfying AL3. Choose, for example, the lexicographically first valid tuple. For the finitely many bands below (M_0), use any original valid phase set.

Together with (T_M) and the baseline gaps (1,\ldots,255), this retains the previously established all-local drift obstruction. The phase size is unchanged, so the budget remains (B=\Theta(N\ln^2N/\ln\ln N)). The enormous cutoff is only a conservative existence threshold, not a numerical performance prediction.

## 4. Matching lower on exactly the same word and input

Apply the already established actual relative-record entropy theorem (§189 / §212), not a new entropy mechanism. Take a dyadic (L\asymp\sqrt N\), so that (L\ge M_0) for sufficiently large (N). From the quasiuniform spacing and anchors, the actual records from (H+1), (H=N/2), down to (L) have relative decrement

\[
\epsilon=O(\ln\ln N/\ln N),\qquad L\epsilon\ge1.
\]

The finite theorem on the same (A_H) gives

\[
W_{\ge L}\ge
\frac{2H\ln(H/L)}{7\epsilon\ln(4e/(3\epsilon))}
=\Omega\!\left(\frac{N\ln^2N}{(\ln\ln N)^2}\right).
\]

Combining this with (P6) proves (P0) for one actual family and one actual source. Extra records inside a band's covering mesh are included in the actual analysis; no upper or lower is copied from a different word.

## 5. Reproducible independent audit

Run `C:\Python313\python.exe verify_agent_atom_two_paid_step_matching_net_61.py`. New verifier and audit files are independent of the frozen §212 artifacts.

- 5,530 actual numerical local two-pass cases, including zero-remainder cases.
- 703 actual pairs separated by inert intermediate records.
- 1,537 large-parameter checks, at dyadic exponents 512 through 2048; these supplement the analytic existence proof and do not replace it.
- Seven finite exact-r central-jitter phase sets, for (M=256,\ldots,16384), checked against every AL3 modulus and their actual min/max spacing. At (M=256) the full band is used; these finite directly checked tuples need not use the asymptotic cutoff.
- Twelve complete source trajectories at (N=1024,4096,16384), on both validated jitter words and a separately labelled pure-grid control, with 2,484 actual paid pairs and exact accounting of all moves.
- Twelve independent C++ numerical complete orbits agree exactly with the fragmentation model, including final identity and every pass's inversion/root-crossing identity. Pure-grid controls are not claimed to satisfy AL3.

| N | jitter budget B | jitter W on A_(N/2) | pure-grid W on A_(N/2) |
|---:|---:|---:|---:|
| 1,024 | 345,352 | 82,432 | 82,560 |
| 4,096 | 2,400,062 | 335,950 | 383,104 |
| 16,384 | 13,838,283 | 1,451,412 | 1,645,184 |

The finite rows verify concrete trajectories only. The asymptotic matching claim comes from the analytic same-word bounds above.
