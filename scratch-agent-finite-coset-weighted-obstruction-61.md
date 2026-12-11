# Fixed finite coset repairs fail every tested fitting weighted window

Independent agent 61 proof, 2026-10-11. This addresses only the weighted selection certificate. The registered actual-history cost/drop statements are unchanged. No temporal packing estimate or all-input cost theorem is inferred.

## 1. Window and support hypotheses

Let g>=3 be odd and let S>g be a dyadic integer. Write S=Ag+a with A=floor(S/g) and 1<=a<g. In a finite window, each nonempty regular list G_k lies in [2^k S,2^(k+1) S), for k=0,...,b. Define

    Z_b = sum_{k=0}^b 2^(-k)/(k+1)^2,
    w_k = 2^(-k)/((k+1)^2 Z_b),
    E_k(u) = average_{v in G_k} sin^2(pi*u*v/S),
    F(u) = sum_{k=0}^b w_k E_k(u).

Thus Z_b>=1, sum w_k=1, and the registered requirement is

    lambda_w(S)=2 min_{1<=u<S} F(u) >= 2 exp(-t(S)),
    t(S)=2 sqrt(ln ln S), b=floor(t(S)/(4 ln 2)).             (WS)

Suppose the union of the supports across this entire window lies in the zero coset together with at most L nonzero cosets modulo g, where L>=1. Denote their residues by r_1,...,r_L, padding with zeros if fewer are used. The residues may depend arbitrarily on m and on the window. Only the number L is restricted. No uniform sampling or distribution inside a coset is assumed.

The same collection of residues must cover all bands. If each band separately uses L unrelated cosets, this proof applies with the size of their union (at most L(b+1)); it does not give the fixed-dimension conclusion with L unchanged. Including the zero coset costs no additional approximation dimension.

## 2. Exact finite pigeonhole lemma and admissible character

For every integer Q>=1 with Q^L<g, there exists an integer z with

    1<=z<=Q^L, ||z r_j/g||<1/Q for all j.                    (1)

To see this, place the Q^L+1 points ({h r_1/g},...,{h r_L/g}), h=0,...,Q^L, in the Q^L half-open boxes of side 1/Q in [0,1)^L. Two points occupy one box. Their positive index difference z satisfies (1). In each coordinate the ordinary difference of the fractional parts is less than 1/Q, and hence so is the distance to an integer. This proof works for arbitrary residues, repeated residues, and g with composite factors.

Take u=zA. Then u>=1, and

    u=z(S-a)/g <= (g-1)(S-a)/g < S.                        (2)

This is an actual nonzero character among those tested in WS; no reduction of u modulo S or unproved coprimality is used.

## 3. Band energy and weighted energy: constants

If v belongs to residue r_j, then

    uv/S = z v/g - z a v/(gS).

The first term is within 1/Q of an integer. Since v<2^(k+1)S, the second term has absolute value less than z a 2^(k+1)/g. Applying sin^2(pi x)<=pi^2 dist(x,Z)^2, pi^2<10, and (x+y)^2<=2x^2+2y^2 gives

    E_k(u) <= 20/Q^2 + 80 a^2 z^2 4^k/g^2.                (3)

In particular, the factor 160 below is for the weighted sum, not a band-independent estimate of E_k. Since Z_b>=1,

    sum_k w_k 4^k = (1/Z_b) sum_k 2^k/(k+1)^2
                   <= sum_k 2^k < 2^(b+1).

Consequently

    F(u) <= 20/Q^2 + 160 a^2 Q^(2L) 2^b/g^2.              (4)

All physical regular gaps in a coset have the same first phase, so the estimate holds for arbitrary choices and multiplicities in each band.

## 4. Optimizing the integer approximation scale

Put x=a^2 2^b/g^2>0 and T=x^(-1/(2L+2)). If T>=2, choose Q=floor(T). Then Q>=T/2 and

    Q^L <= T^L <= g^(L/(L+1)) < g,

because a^2 2^b>=1. Formula (4) yields

    F(u) <= 80/T^2 + 160 x T^(2L)
          = 240 x^(1/(L+1)).                              (5)

If T<2, the same final bound holds trivially: every F(u)<=1, whereas 240 x^(1/(L+1))=240/T^2>60. One may choose u=A in this branch. Thus for every L>=1 and every supported window as above,

    min_{1<=u<S} F(u) <= 240 (a^2 2^b/g^2)^(1/(L+1)),
    lambda_w(S) <= 480 (a^2 2^b/g^2)^(1/(L+1)).           (6)

Integer rounding is included. No asymptotic choice of a nonintegral Q is hidden in the constant 240.

## 5. Application to the section260 scales

Use g=2^m-5, R=m, M=2^n with m^2<=n<m^2+g and M=5 mod g. Let S=2^j M, j>=0, be a window entirely in the completed older regular prefix. Impose the actual fitting requirement

    2^(b(S)+1) S <= P=2^floor(log2 N), N=qR<MR.            (7)

It follows that 2^(b+j+1)<m. For m>=16 this implies

    a=S mod g=5*2^j <=5m, 2^b<=m,
    x=a^2 2^b/g^2 <=25m^3/g^2.                            (8)

The conservative bound in (8) is sufficient; the sharper fitting relation is not needed. Also j<=ceil(log2 m) and

    n+j < m^2+g+ceil(log2 m) < 2^(m+1),
    t(S)=2 sqrt(ln((n+j)ln 2)) <=2 sqrt(m+1).              (9)

The last polynomial/exponential inequality holds for m>=16. Hence

    min F <= 240 (25m^3/(2^m-5)^2)^(1/(L+1)),
    exp(-t(S)) >= exp(-2 sqrt(m+1)).                      (10)

For every fixed L, the logarithm of the first expression is

    -2 ln(2) m/(L+1) + O_L(ln m),

while the logarithm of the second expression is at least -2 sqrt(m+1). Therefore the first is strictly smaller for all sufficiently large m. Every tested, fitting older-prefix window supported on the zero coset plus any fixed finite number of additional cosets fails WS, uniformly in all residue values and all within-coset gap choices.

This conclusion is conditional on the window actually being tested: the registered spectral cutoff and fitting condition (7) must both hold. If no such window fits near the top, this argument does not reject that absent test. It does not address lower windows containing later gaps outside the hypothesized support.

## 6. Necessary number of nonzero cosets

A passing tested window under these support hypotheses must satisfy

    L+1 >= [2 ln g - ln 25 -3 ln m]/[ln 240 + t(S)]
         >= [2 ln g - ln 25 -3 ln m]/[ln 240+2 sqrt(m+1)]  (11)

whenever the numerator is positive. Indeed WS requires every character to have F(u)>=exp(-t); combine this with (6) and (8), then take logarithms. The conservative replacement of a and b only weakens the necessary condition.

The right-hand side is (ln 2 +o(1)) sqrt(m). Thus any coset repair which passes these tested fitting windows needs Omega(sqrt(m)) nonzero residue classes in the entire window. This is a necessary support-count condition, not a sufficient construction. It supplies no temporal packing law, retained-fine cost upper bound, or statement about worst-case sorting complexity.

## 7. Independent exact verification

The accompanying verifier checks the pigeonhole witnesses by integer bucket arithmetic over exhaustive small nonzero-coset sets, checks phase identities and rational quadratic energy bounds at actual dyadic-band endpoints, and tests the rounded optimizer using integer roots. It also proves finite large-m rejection certificates by exact integer comparisons

    240^(L+1) *25 m^3 *3^(k(L+1)) < (2^m-5)^2,
    k=ceil(2 sqrt(m+1)).                                  (12)

Since exp(2 sqrt(m+1))<3^k, (12) is stronger than the strict comparison required in (10). These are analytic certificates; no astronomical regular lists or input permutations are allocated or sorted. The proof of eventual rejection is the analytic argument in section5, not an extrapolation of finite checks.

The definitions are read from scratch-agent-full-prefix-g-grid-certificate-audit-61.md. That registered source is not modified. The verifier records its SHA-256 as a dependency and generates only its own new audit JSON.

The completed exact audit reports 6,092 pigeonhole witnesses, 7,157 endpoint phase/energy checks, 4,464 rounded optimizer checks, and 37,830 fitting-scale arithmetic checks. Conservative exact rejection certificates are included for L=1,2,3,4,8,16,32,64. The first passing dyadic m checks in that finite audit are respectively 64,64,128,128,512,1024,4096,16384; they certify the conditional inequalities, without asserting that an old window exists for every family parameter choice.

A concrete fitting scale is (m,n,j,b)=(24,15124,0,2). Here Q=1295, and the uniform Q-based bound for one additional nonzero coset is

    F(u) <= 10125620357754084/94408058292024636005
          < 1/6561 < exp(-t(S)).

The audit constructs the pigeonhole witness for residue1, while the same bound applies to every choice of one nonzero residue by section2. The value b=2 and the threshold comparison also have elementary rational certificates. The geometric-series integral for ln2 gives 2/3<ln2<25/36<7/10. Then n ln2>10000>3^8>exp(8), so t>2 sqrt8>8 ln2. Since n<2^14, t<2 sqrt14<8<12 ln2. Thus b=2 and exp(-t)>exp(-8)>3^(-8). Actual fitting is checked with the frozen row's selected q and P. The finite scale is not asserted to exceed the unspecified fixed spectral cutoff.
