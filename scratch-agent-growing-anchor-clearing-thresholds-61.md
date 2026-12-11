# Quantitative regimes for growing rational dictionaries and weighted-window escape

2026-10-11. Independent extension of the frozen denominator-clearing, weighted positive-phase budget and finite-coset notes. No frozen files or manuscript index are edited; no Lean source is read and no Lean verification is claimed.

## Conditional rows, not a universal growing-dictionary theorem

For each m, externally prescribe a finite rational dictionary D_m. Let s_m be its cardinality, B_m the maximum absolute offset, and A_m>=0 satisfy beta_max,m<=2^A_m. Set

\[
 lambda_m=2^{A_m}\operatorname{lcm}_{beta\in D_m}\operatorname{den}(beta).
\]

Fix dyadic d>=8. Include actual anchors (1,1) and (1,d-3). Choose rowwise odd C_m by CRT, with

\[
 C_m>=2B_m+4,\quad C_m=d-3\pmod d,
 \quad p\mid C_m\text{ for every odd prime }p\mid lambda_m.
\]

Writing rad_o(lambda) for the product of its distinct odd primes, a constructive choice obeys

\[
 2B_m+4<=C_m<2B_m+4+d\,rad_o(lambda_m).
\]

Then g_m=2^m-C_m is odd and gcd(lambda_m d,g_m)=1 whenever g_m>0. There is no shared fixed C across rows. If lambda_m and B_m are polynomial in m, this rowwise CRT C_m is also polynomial. The dictionary must be fixed before computing this C_m and the associated fitting exponent n_m. A policy specifying D as a function of the resulting M,N or g needs a separate consistency/fixed-point argument; the rowwise CRT construction does not solve that self-reference.
CRT existence alone also does not imply C_m<2^m. If lambda_m contains an odd prime p>=2^m, every positive CRT C_m is at least p and g_m cannot be positive. A large pure power-of-two frequency can instead keep C small while violating lambda<g. These are separate failure channels.

Assume g_m>2lambda_m m, C_m<=2^(m-1), and lambda_m<g_m. Define M=2^n=C_m mod g_m by n=m+k ord_g(2), the first such exponent at least m^2. Thus m^2<=n<m^2+g_m. Choose the first current q=Kg_m-2 exactly as in the clearing note, with K=1 mod d, q/M tending to 1, R=m and N=qm. Choose older regulars from the g-multiple residue-1 grid, avoiding anchor collisions. The globally descending/deduplicated word convention of the clearing note remains part of the hypotheses.

## A growing near-one anchor requires a larger CRT margin

The fixed-dictionary argument that every q-prefix gamma=beta 2^j satisfies gamma>=1 is not uniform for growing dictionaries. Gamma may approach one from below faster than M-q decreases. Consequently C>=B+2 alone does not uniformly ensure a positive raw phase: at gamma=1-epsilon and b=C-2, the unrounded expression is lambda(2-epsilon C), which can be negative. This is an arithmetic failure mode of the old inference, not an asserted infinite fitted counterexample for every such row.

The strengthened choice C>=2B+4 fixes this issue. Require q>=3M/4 and B<=M/4. Every nonvacuous prefix anchor v=floor(gamma M)-b>q then has gamma>1/2. Indices below -A_m cannot precede q, because gamma<=1/2 there. For relevant j>=-A_m the gamma denominator divides lambda_m. Its ordinary transformed phase is

\[
 e_v=(lambda_m gamma)C_m-(lambda_m/D)rho-lambda_m b,
 \quad rho=(A M\bmod D),\quad gamma=A/D.
\]

Since gamma>1/2 and C>=2B+4, this is strictly positive. Also

\[
 e_v<=lambda_m(C_m+2B_m)gamma.
\]

Only nonvacuous anchors v<N need a small-phase certificate; they have gamma<(N+B+1)/M<m+o(1). It is sufficient to impose

\[
 2lambda_m(C_m+2B_m)m<g_m.                         (P)
\]

Under (P) these positive ordinary integers are the actual canonical phases. Virtual anchors at gaps>=N have zero sorting action and zero boundary contribution; their raw phase need not satisfy (P).

Each prefix anchor contributes at most 2lambda_m(C_m+2B_m)m to boundary width. There are at most s_m(J+A_m+1) prefix events, J<=ceil(log2 m). Hence use the explicit budget

\[
 H_{bar,m}=2s_m lambda_m(C_m+2B_m)m(J+A_m+1).       (H)
\]

The boundary-support proof gives A<=2H_bar ceil(N/g). All gridfit, floor remainders, actual mixer/negative execution, retained regular or nearest residue-1 gap, and collision avoidance must still hold in the row. Since lambda<g implies A_m<m, relevant lower-band scales M/2^A_m remain well above the fixed registered cutoff. Polynomial s_m,lambda_m,B_m make grid collision avoidance uniform: M>=2^(m^2), while the grid and number of forbidden anchors are subexponential on that scale.

## Generic-transfer sufficient thresholds, not tight escape boundaries

The exact source formula is

\[
 W_q(x)=qm(m-1)/2-(lambda_m K/3)m(m^2-1).
\]

Let H denote a proved actual positive-phase budget, or H_bar from (H). Physical-pair comparisons give

\[
 W_q(y)/N>=(m-1)/2-O(lambda_m m^2/g_m+Hm/g_m),
\]

\[
 \frac d{aN}|I_d(y)-I_d(Q_qy)|
 =O(lambda_m m^2/g_m+Hm^2/g_m)+\text{ceil errors},
 \quad a=3q-h>=M.
\]

Ceil errors are bounded by the same rational indicator formula from the clearing note and vanish under the stated polynomial or subexponential row conditions, since M>=2^(m^2).

The following are sufficient conditions, not necessary thresholds for every possible counterfamily:

- Strong zero-scaled-drop regime: Hm^2/g_m ->0 and lambda_m m^2/g_m ->0. Then W_q/N tends to infinity and scaled absolute drop/N tends to zero.
- Fixed-constant gate-failure regime: Hm/g_m ->0 and lambda_m m/g_m ->0, with the source lower bound still (m/2)(1-o(1)). Then scaled absolute drop/N=o(m), while W_q/N is asymptotic to m/2, so every fixed C_gate,c_gate fails. The scaled drop/N itself may grow.

For H_bar, write T_m=J+A_m+1. A convenient pair of conditions is respectively

\[
 s_m lambda_m(C_m+2B_m)m^3 T_m/g_m ->0,             (G0)
\]

\[
 s_m lambda_m(C_m+2B_m)m^2 T_m/g_m ->0.             (G1)
\]

These conditions also supply the small-phase margin (P) eventually. Failure of G0 or G1 means this displayed certificate is inconclusive; it does not prove the gate valid or show the actual changed support is large.

## The newer ordered q-hull gives a wider ordinary regime

The frozen ordered-q-hull theorem is available independently of the generic propagation bound. Put B_q=2lambda_m(m-1). Because the entry error is boundary supported, the entire q-chain hull lies in E_(H+B_q). Its transfer bound is

\[
 |Delta I_d(y)|<=U_src+2(2H+B_q)ceil(N/g)ceil(N/d).
\]

Combining the explicit source bound with this yields

\[
 \frac d{aN}|Delta I_d(y)|
 =O((H+B_q)m/g)+\text{ceil errors}.
\]

Thus the stronger currently available sufficient conditions are:

- Hull zero-scaled-drop regime: (H+B_q)m/g->0.
- Hull fixed-constant gate-failure regime: (H+B_q)/g->0. Then cost/N=(m/2)(1-o(1)) and scaled drop/N=o(m).

For H_bar these become, respectively, G1 and

\[
 s_m lambda_m(C_m+2B_m)mT_m/g_m->0.               (G2)
\]

The earlier G0/G1 generic-transfer statements remain correct but are not the widest known conditions. The hull improvement uses boundary geometry, not a general claim that a complete sort spreads each arbitrary edited site to few output sites. Full-circle caps and integer widths remain those of the frozen hull theorem.

## Fitting strengthens the WS rounding-residual test

Now consider an actually tested, fully executed, fitting weighted window at S=2^jM with j>=0. Use the exact registered profile

\[
 t=2\sqrt{\ln\ln S},\quad b=\lfloor t/(4\ln2)\rfloor,
 \quad delta=e^{-t},\quad 2^{b+1}S<=P_N<=N<mM.
\]

Thus 2^(b+j+1)<m. The floor gives delta>2^(-4(b+1)); it is unnecessary here to use the much weaker exp(-O(sqrt(m))) estimate. If mC_m<g_m, then C_S=S mod g_m=2^jC_m. Consequently

\[
 2\,[160\,2^b(lambda_m C_S/g_m)^2]/delta
 <5120\,2^{5b+2j}(lambda_m C_m/g_m)^2
 <160\,m^5\,2^{-3j}(lambda_m C_m/g_m)^2.
\]

The simple exact integer condition

\[
 160lambda_m^2 C_m^2 m^5<=g_m^2                    (W)
\]

therefore guarantees the frozen residual hypothesis B6 uniformly over every such old fitting window. This is a sufficient condition; violation is not a WS construction. The exact per-window residual may remain small even when this uniform bound fails.

If the window is above the registered cutoff t>=64 and WS actually holds, the frozen positive-phase budget theorem then forces H/g_m>1. Hence H=o(g_m) is incompatible with WS in every such genuinely tested fitting window satisfying (W). There may be no eligible window for some fitting exponents; no absent test is rejected.

The H in this WS application is the total canonical phase budget of all executed passes, including every tested regular list. The anchor-only H_bar from (H) dominates it for the chosen zero-phase older regulars. A repaired regular list outside the zero coset requires a new total H; neither dictionary cardinality nor the old anchor-only H_bar bounds those additional contributions.

The older generic zero-scaled-drop condition has a further implication using an actual nonwrapped offset-one anchor. For C>=2 and lambda C<g, its phase is lambda(C-1)>=lambda C/2, and q>=3M/4 gives

\[
 H>=3lambda C m/16.
\]

Thus the older generic condition Hm^2/g->0 implies lambda C/g=o(m^-3), making (W), mC<g and lambda<g automatic eventually. A genuinely tested fitting WS window is then impossible. This implication assumes the no-wrap anchor linkage; it is not asserted when lambda C wraps or the offset-one anchor is absent.

The weaker G1 regime, which is also the newer hull zero-scaled-drop regime, does not alone imply (W): the linkage only gives lambda C/g=o(m^-2). The hull gate regime gives even less. A gate no-go and a residual-controlled WS exclusion are therefore distinct near the boundary. One separate sufficient condition expressed through H is 40960 H^2 m^3<=9g^2, obtained by substituting the anchor linkage into W; it is not a necessary condition.

## Polynomial data, near-critical data, and escape limits

If lambda_m<=m^a, B_m<=m^b and s_m<=m^c for fixed exponents, choose C_m by the rowwise CRT above. Then C_m is polynomial, A_m=O(log m), H_bar is polynomial times log m, and G0, G1, P and W all hold eventually. This conditional polynomial-clearing regime yields the strong ordinary-drop counterfamily and excludes every actually tested fitting WS window. It does not show that every polynomial-cardinality dictionary has polynomial clearing data.

A useful near-critical family is lambda_m/g_m asymptotic to a fixed small constant times m^(-K), with fixed C,B,s and A=0. This can be instantiated by dyadic denominators and a power-of-two lambda, so rowwise CRT may retain a fixed C. The displayed budget is H_bar=O(lambda_m m log m). For the newer hull certificate:

- K>5/2 gives hull zero-scaled-drop and the uniform source-frequency residual W.
- 2<K<=5/2 gives hull zero-scaled-drop, but W need not hold uniformly.
- 1<K<=2 gives hull fixed-constant gate failure; zero-scaled-drop is not certified and W is not automatic.
- K<=1 does not satisfy the displayed hull gate certificate and can violate the small-phase/source conditions.

For comparison, generic transfer needed K>3 for zero-scaled-drop and K>2 for gate failure. Boundary equalities require the logarithmic factors and constants. These are certificate regimes, not proofs that the gate becomes true or that WS is constructible in their complements. A strict exponential margin, log(s lambda C)<=(ln2-epsilon)m with mild remaining factors, satisfies all ordinary and residual conditions.

Residual W refers specifically to the source-frequency character lambda floor(S/g). Its failure must not be confused with WS passing. If selected regulars remain in the zero g-coset and C is polynomial, the finite-coset obstruction still rejects WS using a different character, independently of the size of lambda. For a repaired regular support with a sufficiently large coset union and uncontrolled source-frequency residual, both displayed obstructions can become inconclusive; no successful repair is constructed.

A huge denominator attached only to anchors that never reach the q-prefix may overstate the necessary clearing frequency. The regimes above concern the declared clearing data. An effective-prefix denominator analysis may improve them, but cannot be assumed without checking which anchors are active.

## Stronger necessary coset count under actual fitting

Suppose all regular supports across one entire tested window lie in the zero coset plus L nonzero cosets modulo g, using one common union across all bands. The frozen finite-coset theorem gives

\[
 \min F<=240(C_S^2 2^b/g^2)^{1/(L+1)}.
\]

Fitting implies the sharper arithmetic bound

\[
 C_S^2 2^b=C_m^2 2^{2j+b}
 <C_m^2 m^2/2^{b+2}<=C_m^2 m^2/4,
 \qquad t<4\ln m.
\]

Therefore a passing window must satisfy

\[
 L+1>=\frac{2\ln g-2\ln C_m-2\ln m+\ln4}
                  {\ln240+4\ln m}.                       (L)
\]

For g=2^m-C_m with polynomial C_m, the lower bound is (ln2/2+o(1))m/ln m. In particular L=o(m/ln m) fails every actually tested fitting window uniformly in the chosen residues. L reaching that order is not a sufficient construction. The old fixed-coset Omega(sqrt(m)) statement remains correct; this independent note uses fitting more sharply.

The exact integer rejection test is

\[
 (240m^4)^{L+1}C_m^2m^2<4g^2.
\]

Dictionary cardinality s_m is not automatically the regular coset union count L. A dictionary may add anchors without changing the regular support at all. If one separately bounds L by s_m T_m, use that bound; if regulars remain g-multiples, the zero-coset case is already obstructed. A polynomial coset count with exponent >=1 is not excluded by (L) alone, although it can still be excluded by a small positive-phase budget and W.

## Why polynomial descriptions do not imply polynomial clearing

The dictionary beta_k=1/k, 1<=k<=2m, together with the mandatory anchors, has O(m) entries and every denominator is O(m). Nevertheless

\[
 lambda_m>=\operatorname{lcm}(1,...,2m)>=2^{2m-1}>2^m>g_m.
\]

The lcm inequality has a short self-contained proof. For each prime p,

\[
 v_p(m\binom{m-1}{k})=\sum_{e>=1}
 [\lfloor m/p^e\rfloor-\lfloor k/p^e\rfloor
                 -\lfloor(m-1-k)/p^e\rfloor].
\]

Each bracket is 0 or 1, because m=k+(m-1-k)+1, and terms with p^e>m vanish. Thus the valuation is at most floor(log_p m), the p-valuation of lcm(1,...,m). Every m binom(m-1,k) divides that lcm. The maximum binomial is at least 2^(m-1)/m, proving lcm(1,...,m)>=2^(m-1). Hence this clearing construction cannot satisfy lambda<g or g>2lambda m for that family, regardless of the positive CRT C. This is a failure of the construction, not a proof of a gate upper bound or WS existence. Even a one-entry dictionary with a huge power-of-two denominator has polynomial encoding length but can violate the same conditions.

There is also an active-prefix obstruction, so this issue is not solely caused by irrelevant anchors. Use beta_k=1/k for 1<=k<=m. Registered r_M grows at least on the order of m^2/log m, so eventually m q/M>m-1 and the integer top multiplier 2^J is at least m. Every top-band gamma_k=2^J/k is at least one. For k>=2 its anchor lies at or above M, before q, and is nonvacuous because 2^J M/2<N. The k=1 gap is at or above N and is vacuous, but its denominator is one and can be ignored. Each relevant reduced denominator is the odd part of k, because 2^J clears every power of two in k. Thus even a frequency clearing only these active effective denominators obeys

\[
 lambda>=oddpart(lcm(1,...,m))>=2^{m-1}/m,
 \qquad2lambda m>=2^m>g.
\]

The exact descending-color cost hypothesis g>2lambda m is impossible for this literal clearing construction. Distinct top anchors do not collapse under integer rounding when M/m^2 tends to infinity. Again this diagnoses a construction failure, not a valid gate or a WS-passing word.

Finally, polynomial in m is not uniformly identical to polynomial in log N: the chosen exponent ranges from m^2 to O(2^m). A policy stated only as polylog(N)-sized or with polylog(N) denominators may have exponentially large clearing data as a function of m. It needs an explicit conversion and row consistency check before the polynomial-clearing conclusion applies.

## Verification scope

The new verifier checks rowwise CRT and gcd conditions, near-one phase failures of the unstrengthened margin as arithmetic examples, the strengthened positive-phase margin, exact fitting residual inequalities, polynomial-row gate/zero/residual ratios, near-critical certificate trends, the sharper finite-coset integer thresholds, and the lcm obstruction. It does not construct a WS-passing repair, assert the existence of a fitting above-cutoff old window, or simulate astronomical arrays. Frozen dependencies are hashed before and after the audit.
