# Quantitative Pratt run entropy and matching static inventory

2026-10-10. Independent analytic scratch; shared manuscript unchanged.
Uses the exact affine-band and run-martingale constructions in
`scratch-agent-pratt-primitive-affine-bands-61.md` and
`scratch-agent-pratt-run-entropy-divergence-61.md`.

## Results and scope

The exact full-Pratt static eligible inventory has the matching rate

\[
 \boxed{E_B=\Theta\bigl(B\log B\log\log(B+2)\bigr).} \tag{1}
\]

This counts all pairs v<u<B with a Pratt difference q=u-v and
equal birth gap H(u)=H(v)<q. It is the eligible moves/postbirth
interface; it does not assert that one rank assignment realizes
these pairs as inversions, or provide a lower on actual moves.
It does not alter the comparison overhead of the full Pratt word.

The new quantitative ingredient is the complete pure-power run bound.
For p in {2,3}, let ell be the other prime, h_a=p^a, r_a the least
ell-power greater than h_a, and L_{a,c} its complete birth-band
chain lengths modulo r_a, including empty chains. Then

\[
 \boxed{\frac1{h_a}\sum_c L_{a,c}\log L_{a,c}
       =\Theta(\log(a+2)).}                         \tag{2}
\]

Consequently the opposite-prime complete-band edge counts satisfy

\[
 \boxed{K_2(a)=\Theta(2^a\log(a+2)),\qquad
        K_3(a)=\Theta(3^a\log(a+2)).}               \tag{3}
\]

The estimates hold as a tends to infinity; constants are independent
of a. All logarithms without subscripts are natural.

## The bounded martingale and active jumps

Use the explicit uniform-residue coupling from the preceding note.
At a transition, m_a=r_a/r_{a-1} is 1 or 3 for p=2, and 2 or 4
for p=3. An old run L splits into m_a floor/ceiling phase lengths
L_j, and the chosen new run is pL_j. With

\[
 \mu_a=h_a/r_a\in[1/\ell,1),\qquad Z_a=L_a/\mu_a,
\]

Z_a is a nonnegative martingale, E Z_a=1, and Z_0 is ell with
probability 1/ell and zero otherwise. Thus E Z_0^2=ell<=3.
For every transition,

\[
 \Delta Z_a=\frac{p}{\mu_a}
         \left(L_j-\frac{L_{a-1}}{m_a}\right),
 \qquad |\Delta Z_a|<p\ell=6.                       \tag{4}
\]

At a plateau or a genuine jump with m_a dividing L_{a-1}, the
increment is zero. Otherwise call the step active. Activity is
measurable before choosing the phase J_a. Every possible active
increment has magnitude at least 2/3 for p=2 or 3/4 for p=3,
so its conditional variance satisfies the common bound

\[
 \mathbb E[(\Delta Z_a)^2\mid\mathcal F_{a-1}]
       \ge\frac49\,\mathbf1_{\{a\text{ active}\}}.  \tag{5}
\]

Zero is absorbing. The process may be viewed without first invoking
almost sure absorption; the stopped estimates below establish the
quantitative exit-time bound directly.

## Stopped quadratic energy bounds the number of active steps

For a real threshold M>=3 let

\[
 \tau_M=\inf\{a>=0:Z_a=0\text{ or }Z_a>=M\}.
\]

For every deterministic horizon N, the stopped value obeys
0<=Z_{tau_M wedge N}<=M+6, by (4), and has expectation 1 by
the fixed-horizon martingale identity. Therefore

\[
 \mathbb E Z_{\tau_M\wedge N}^2
       \le(M+6)\mathbb E Z_{\tau_M\wedge N}=M+6.
\]

Let A_N count active steps up to tau_M wedge N. The stopped
martingale square identity and (5) imply

\[
 \boxed{\mathbb E A_N\le\frac94(M+6).}              \tag{6}
\]

This is O(M), rather than O(M^2), because nonnegativity and the
preserved first moment bound the stopped second moment by M+6.
The stopped process is bounded, so no integrability or optional
stopping at an unbounded time is being assumed here.

## Calendar time between active steps

Before exit, a positive run has integer length L_a=mu_a Z_a<M.
At an inactive genuine jump, L_a=pL_{a-1}/m_a and its ell-adic
valuation decreases by at least one. At plateaus L is multiplied
by p, so that valuation does not change. Thus a consecutive block
of nonactive steps with positive length has at most floor(log_2 M)
genuine jumps.

For p=3 every transition is a genuine jump. For p=2 there cannot
be two consecutive plateaus: unchanged r through two doublings
would require r>4h before those doublings, but the least 3-power
above that h is at most 3h. Consequently between genuine jumps
there is at most one plateau. Accounting for the initial and final
nonactive blocks and active steps gives the pathwise safe bound

\[
 \tau_M\wedge N
       \le2(\log_2 M+3)(A_N+1).                    \tag{7}
\]

The possible terminal step is included. If exit occurs at zero,
that terminal step is active; a plateau or inactive jump cannot
turn a positive length to zero or change Z to the upper threshold.
If Z_0=0 or Z_0>=M, tau_M=0 and (7) is immediate.

Combining (6) and (7), uniformly in N, yields

\[
 \mathbb E(\tau_M\wedge N)
 \le2(\log_2 M+3)\left(\frac94(M+6)+1\right).
\]

Monotone convergence now proves finiteness and the explicit estimate

\[
 \boxed{\mathbb E\tau_M
 \le2(\log_2 M+3)\left(\frac94(M+6)+1\right)
       =O(M\log(M+2)).}                            \tag{8}
\]

This also establishes almost sure exit; no assumption of finite
tau_M entered its proof.

## Survival and entropy

Nonnegative martingale maximal inequality gives
P(sup_a Z_a>=M)<=1/M. If Z_n>0, either the upper threshold has
been hit at some time, or tau_M>n. By (8) and Markov's inequality,

\[
 \mathbb P(Z_n>0)
 \le\frac1M+\frac{2(\log_2 M+3)}n
                    \left(\frac94(M+6)+1\right).   \tag{9}
\]

For all sufficiently large n choose M=sqrt(n/log(n+2)), which is
at least 3. This gives a universal finite constant C_0 such that

\[
 \boxed{\mathbb P(Z_n>0)
       \le C_0\sqrt{\frac{\log(n+2)}n}.}            \tag{10}
\]

One may enlarge C_0 for the finitely many smaller n. Let s_n denote
this survival probability. Conditional Jensen, using E Z_n=1,
gives E[Z_n log Z_n]>=log(1/s_n). Hence

\[
 \mathbb E[Z_n\log Z_n]
 \ge\tfrac12\log n-\tfrac12\log\log(n+2)-\log C_0.
                                                               \tag{11}
\]

For the matching upper, (4) and the martingale square identity give
E Z_n^2<=3+36n. Tilt the probability measure by density Z_n;
it has total mass one. Jensen for log then implies

\[
 \mathbb E[Z_n\log Z_n]
       \le\log\mathbb E Z_n^2\le\log(3+36n).        \tag{12}
\]

At a fixed level Z_n is finite-valued, so both Jensen steps are
ordinary finite integrals; zeros have zero mass in the tilted law.
Equations (11)--(12) prove entropy Theta(log(n+2)) asymptotically.
The exact identity

\[
 \frac1{h_n}\sum_cL_{n,c}\log L_{n,c}
       =\mathbb E[Z_n\log Z_n]+\log\mu_n
\]

changes entropy by at most log ell and proves (2).

The exact cross-prime run payment F_ell(L)=sum_{k>=0}(L-ell^k)_+
satisfies F_ell(L)=L log_ell L+O(L), with uniform constants.
Since the total run mass is h_n, (2) proves (3).

## Matching lower for the truncated static inventory

Write h=2^A3^D. The exact complete-band potential is

\[
 \frac{G(h)}h
       =\sum_{a=1}^{A}\frac{K_2(a)}{2^a}
        +\sum_{d=1}^{D}\frac{K_3(d)}{3^d}.           \tag{13}
\]

By (3), there are absolute c>0 and n_0 such that the summands
are at least c log(a+2), respectively c log(d+2), beyond n_0.
For S=A+D sufficiently large, max(A,D)>=S/2; summing the last
half of that longer exponent range gives

\[
 \boxed{G(2^A3^D)/2^A3^D\ge c_1 S\log(S+2)}       \tag{14}
\]

for an absolute c_1>0, uniformly over A,D. This loses no exponent
sector when one birth exponent is small or zero.

Use the complete-band shell selection from the preceding note:
t=log_2 B, X=B/[2(1+4t)], and

\[
 h_A=2^A3^{\lfloor\log_3(X/2^A)\rfloor},
 \qquad 0<=A<=\lfloor\log_2X\rfloor.
\]

There are Theta(log B) distinct h_A, all in (X/3,X]. The complete
band maximum is at most h[1+4(A+D)], so every selected band and
every eligible difference in it lies below B/2. Moreover each
A+D>=log_3h_A=Theta(log B). Their bands are disjoint, so (14) gives

\[
 E_B\ge\sum_A G(h_A)
       \ge c_2 X(\log B)^2\log\log B
       \ge c_3 B\log B\log\log B.                 \tag{15}
\]

Constants are absolute; statements apply for B sufficiently large.
The previously proved locality upper E_B=O(B log B loglog(B+2))
supplies the reverse inequality, proving (1).

All pairs counted by this lower have endpoints below B/2. Their
Pratt gaps are below B, and the infinite birth gaps equal the
finite-word births at these endpoints. Thus no truncated boundary
or illegal earlier gap enters the argument.

## Verification

The companion verifier checks exact residue transitions, conditional
means and variances, the universal increment bound, and the pathwise
calendar inequality on every branch of several finite coupled trees.
It checks stopped square accounting and exit-time bounds at fixed
finite horizons, with no random sampling or rate fit. The asymptotic
rate follows from the analytic estimates (4)--(15).

Verification passed 18 exact finite stopped trees and 21,496 branch
audits. The note has 21 balanced display-math delimiter pairs. No
random sampling, comparison benchmark, or numerical rate fit is used.
