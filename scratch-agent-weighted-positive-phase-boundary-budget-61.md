# A tested weighted window forces a large positive-phase boundary budget under a controlled rounding residual

2026-10-11. Independent restricted analytic note. No shared manuscript or frozen audit is edited. This uses the weighted certificate, elementary character arithmetic, and the definition of a positive-phase boundary budget. It does not use the denominator-cleared source's sparse-boundary invariance proof, Lean sources, or the high-school guide.

## Scope and notation

Let S be a dyadic spectral base, N the physical length, P=2^floor(log2 N), and R=N/S. R is the physical ratio at this particular window; it is not automatically the clearing family's parameter m. Use exactly the registered profile

    t=2 sqrt(ln ln S), delta=exp(-t),
    b=floor(t/(4 ln 2)),
    Z_b=sum_{k=0}^b 2^(-k)/(k+1)^2,
    w_k=2^(-k)/((k+1)^2 Z_b), 1<=Z_b<=2.

The regular list G_k lies in [2^k S,2^(k+1) S), has cardinality r_k, and

    E_k(u)=(1/r_k) sum_{v in G_k} sin^2(pi u v/S).

Assume this entire window is genuinely tested and executed in the target's prefix:

    2^(b+1) S <= P <= N,
    lambda_w=2 min_{1<=u<S} sum_k w_k E_k(u) >= 2 delta.       (B1)

The fitting condition gives R>=2^(b+1), and all regular v are strictly less than N. If a target q<S is used, descending execution makes these passes earlier than q. The lemma assumes execution explicitly, so it does not silently apply to an incomplete prefix. Above the registered cutoff,

    t>=64, r_*:=min_k r_k >=16 ln S/ln ln S
                              =64 exp(t^2/4)/t^2.              (B2)

Consider a source color sigma_i=lambda i mod g, where g is odd, 1<=lambda<g, and S>=g. For each executed pass v let a_v be the canonical phase lambda v mod g in {0,...,g-1}. Define the positive-phase boundary budget

    H=sum_{v in the executed prefix} a_v (ceil(N/v)-1).        (B3)

Equivalently, an externally supplied H may dominate this sum. Zero phases contribute zero. H is a sum of boundary widths with multiplicities. It is not the cardinality of the actual changed set, nor a lower bound on actual sorting cost. A large H does not produce an actual cost upper bound or a changed-set lower bound.

## Restricted budget lemma and its proof

Put C=S mod g and

    u=lambda floor(S/g)=lambda(S-C)/g.

S>=g and 1<=lambda<g imply 1<=u<S, so this is a nontrivial character covered by (B1). Writing lambda v=g ell_v+a_v gives the exact identity

    u v/S = ell_v+a_v/g-(lambda C/g)(v/S).                    (B4)

The last term is a rounding residual; it cannot be discarded merely because the source is g-sorted or because some anchor has positive phase. Since sin^2(pi x)<=pi^2 x^2 and (x-y)^2<=2x^2+2y^2,

    E_k(u)<=2 pi^2 [ (1/r_k) sum_v(a_v/g)^2
                     +(lambda C/g)^2 (1/r_k) sum_v(v/S)^2 ].

Let H_k=sum_{v in G_k} a_v(ceil(N/v)-1) and A_k=sum_{v in G_k}a_v. For every real x=N/v>1,

    ceil(x)-1 >= x/2.

Indeed, if n=ceil(x)-1>=1 then x<=n+1<=2n, including integral x. Therefore, using v<2^(k+1)S,

    A_k <= 2^(k+2) H_k/R,
    (1/r_k) sum_v a_v^2 <= A_k^2/r_k.

The latter estimate uses canonical nonnegative phases, not circular distances. Bands are disjoint, so sum_k H_k<=H and sum_k H_k^2<=H^2. The exact weights, Z_b>=1, and pi^2<10 now give

    sum_k w_k E_k(u)
       <= [320*2^b/(r_* R^2)] (H/g)^2
          +160*2^b (lambda C/g)^2.                           (B5)

For the first term, 2*pi^2*16 times the weighted 2^(2k) factor is at most 320*2^b. For the second,

    sum_k w_k 2^(2k+2)
       =(4/Z_b) sum_k 2^k/(k+1)^2
       <=4 sum_k 2^k <=8*2^b,

which gives 16*pi^2*2^b<160*2^b. These constants are deliberately coarse; retaining (k+1)^(-2) can improve them.

If the independently verified residual hypothesis

    160*2^b (lambda C/g)^2 <= delta/2                       (B6)

holds, (B1) and (B5) imply

    H/g >= R sqrt(r_* delta/(640*2^b)).                       (B7)

The floor in b is essential:

    exp(t/4)/2 < 2^b <= exp(t/4).

In particular 2^b is of order exp(t/4), not exp(t). Combining (B2), fitting, and the lower floor bound yields

    H/g >= exp(t^2/8-3t/8)/(sqrt(5)*t).                       (B8)

This lower bound exceeds one for every t>=64 and increases there: the derivative of its logarithm is t/4-3/8-1/t>0. Consequently a tested fitting registered window satisfying (B6) rules out H=o(g), and actually imposes a much stronger lower bound. No corresponding assertion is made for untested windows near the top, windows below the fixed cutoff, nonexecuted windows, S<g, or uncontrolled frequency/rounding residuals.

## What exact negative-anchor linkage establishes

Suppose the fixed offset-one anchor v_0=S-1 is actually executed before the target, C>=2, and lambda C<g. Its canonical phase is exactly

    a_(S-1)=lambda(C-1)>=lambda C/2.

It fits because N>=2^(b+1)S. Its contribution therefore gives

    H>=lambda C R/4,
    lambda C/g <=4H/(gR).                                    (B9)

This applies to a current negative anchor if q<S-1 and to executed older negative anchors. It needs both the no-wrap condition and the fixed offset one. Positivity of a mixer phase lambda(C-B) alone does not give a uniform constant-factor link to lambda C if B grows and C-B stays small. C=0, C=1, and wrapped lambda C are separate cases; (B9) is not asserted for them.

Substitution of (B9) into (B5) gives only

    delta <= (2^b/R^2)(320/r_*+2560)(H/g)^2.                  (B10)

The residual term has no factor 1/r_*. At the minimum fitting ratio R=2^(b+1), the resulting lower bound is of order exp(-3t/8); it tends to zero. Thus this coarse anchor-linked argument alone does not prove H=Omega(g). This is a limitation of the displayed argument, not a constructed counterexample to a stronger general theorem.

## A uniform arithmetic residual check for fixed clearing data

This paragraph uses only arithmetic scale hypotheses, not sparse-boundary invariance. Fix positive integers lambda and odd C_0. For m sufficiently large let

    g=2^m-C_0, M=2^n,
    m^2<=n<m^2+g, M=C_0 mod g,
    N<mM, S=2^j M, j>=0.

Assume S participates in a full tested fitting window as in (B1). Its physical ratio is R=N/(2^j M), generally much less than m. Fitting implies

    2^j<m, 2^b<m/2.

If m C_0<g, then C=S mod g=2^j C_0<m C_0 with no reduction wrap. Also, for m>=16,

    n+j<m^2+2^m+log2 m<2^(m+1),
    t(S)<2 sqrt(m+1),
    delta(S)>exp(-2 sqrt(m+1))>=2^(-m) for m>=32.

The last inequality follows from ln 2>=1/2 and m/2>=2 sqrt(m+1) for m>=32. If C_0<=2^(m-1), g>=2^(m-1), and the explicit sufficient integer inequality

    640 lambda^2 C_0^2 m^3 <= 2^m                            (B11)

holds, then uniformly for every such fitting window

    160*2^b (lambda C/g)^2
       <=80 lambda^2 C_0^2 m^3/g^2
       <=320 lambda^2 C_0^2 m^3/4^m
       <=2^(-m)/2 <=delta(S)/2.

Hence (B6) holds. For fixed lambda,C_0, all of m>=32, m C_0<g, C_0<=2^(m-1), lambda<g, and (B11) hold eventually. Thus (B7)-(B8) apply to every actually tested fitting old window in this arithmetic regime. There may be no eligible fitting old windows for some parameter rows; the statement is conditional on their existence and makes no assertion of nonvacuity or fixed-cutoff eligibility. Growing dictionaries, frequencies, or offsets require checking (B6) anew.

## Verification boundaries

The companion verifier checks exact character identities, canonical phases, floor/ceil factors, exact rational weights and both moment bounds on deterministic finite cases; checks negative-anchor linkage only in its stated domain; and checks the integer arithmetic sufficient condition for several fixed clearing pairs. It also evaluates the registered t>=64 lower-bound logarithm using high precision decimal arithmetic. Small concrete windows validate algebra only and are not claimed to exceed the registered cutoff. No randomized spectral existence, actual sorted-array support, or sorting-cost conclusion is tested or inferred.
