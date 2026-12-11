# A linear first-moment lower bound for the summed positive-phase budget

2026-10-11. Independent Root refinement of the restricted weighted budget lemma. The older frozen note remains unchanged. This concerns an executed regular window and a sum of canonical phase widths. It is not an actual changed-set or sorting-cost theorem, and has not been Lean verified.

Use the exact registered profile t=2 sqrt(ln ln S), delta=exp(-t), b=floor(t/(4 ln 2)), Z=sum(k=0..b) 2^(-k)/(k+1)^2, w_k=2^(-k)/((k+1)^2 Z). The nonempty lists G_k lie in [2^k S,2^(k+1) S), with sizes r_k and r_*=min r_k. The entire window is actually executed before the target, is above the registered cutoff, and fits: 2^(b+1) S<=P<=N. Let R=N/S, S>=g, 1<=lambda<g, and C=S mod g. For each executed gap v, a_v=lambda v mod g in {0,...,g-1}. Let

\[
H=\sum_{v\text{ in the executed prefix}} a_v(\lceil N/v\rceil-1).
\]

All window gaps are strictly less than N. The same conclusion holds if an externally supplied H dominates this nonnegative sum. No small-boundary invariance assumption is used.

The integer character u=lambda floor(S/g) satisfies 1<=u<S and

\[
uv/S=\text{integer}+a_v/g-(\lambda C/g)(v/S).
\]

Define H_k=sum(v in G_k) a_v(ceil(N/v)-1) and A_k=sum(v in G_k) a_v. Since ceil(N/v)-1>=N/(2v), we have A_k<=2^(k+2) H_k/R. Crucially, canonical phases are capped: a_v^2<=g a_v. Thus

\[
E_k(u)\le20\left[\frac{A_k}{r_k g}+\left(\frac{\lambda C}{g}\right)^2 2^{2k+2}\right].
\]

Here sin^2(pi z)<=pi^2 z^2, pi^2<10 and (x-y)^2<=2x^2+2y^2 supply the constant 20. Weighting and using Z>=1 gives

\[
\sum_k w_k E_k(u)
\le\frac{80}{r_* Rg}\sum_k\frac{H_k}{(k+1)^2 Z}
+160\,2^b(\lambda C/g)^2
\le\frac{80H}{r_* Rg}+160\,2^b(\lambda C/g)^2.
\]

The last residual constant follows from sum w_k 2^(2k+2)<8*2^b. Every displayed bound is uniform over arbitrary choices inside each band; chronological order does not enter this necessary certificate inequality. The bands are disjoint, so their H_k sum is at most the actual prefix H.

If the actual tested certificate min(1<=u<S) sum w_k E_k(u)>=delta holds and the independently checked rounding residual is at most delta/2, then

\[
\boxed{H/g\ge r_*R\delta/160.}
\]

Using the registered r_*>=64 exp(t^2/4)/t^2 and fitting R>=2^(b+1)>exp(t/4), this yields

\[
\boxed{H/g>\frac25\frac{\exp(t^2/4-3t/4)}{t^2}>1\quad(t\ge64).}
\]

The logarithmic derivative is t/2-3/4-2/t>0 on that domain. This is stronger than the preceding quadratic-budget profile lower bound; its conservative right-hand side is twice the square of the earlier exp(t^2/8-3t/8)/(sqrt(5)t) expression. The refinement uses the phase cap, rather than replacing the square sum by the square of the whole budget.

For the fixed clearing family lambda,C0, the previously proved arithmetic condition 640 lambda^2 C0^2 m^3<=2^m, together with m>=32, g=2^m-C0, C0<=2^(m-1), mC0<g, lambda<g, and an actually tested fitting S=2^jM window with N<mM and m^2<=log2 M<m^2+g, controls the residual. This note does not establish that such tested old windows exist. It makes no assertion for untested near-top windows, below-cutoff windows, nonexecuted windows, S<g, or an uncontrolled frequency residual.

A large sum H can count the same locations repeatedly. Neither a large actual changed set, a lower bound on actual prefix work, nor a cost upper bound for the target follows from this lemma. The link from the certificate to actual ordered support remains open.

The companion independent verifier checks exact rational first and second moment inequalities on deterministic seeded finite lists, exact character identities and ceiling factors, and high precision registered profiles. Small lists verify the algebra only and are not claimed above the cutoff. No enormous input array is allocated.
