# Exact affine coset band energy and a finite numerical band lower

Independent anchor_61 note, 2026-10-11. This is a single-band theorem for every sufficiently fine decreasing coset mesh. It uses the same actual numerical input for every pass. It does not assert an aggregate lower over distinct bands, identify the lexicographically first word, or disprove a full-word budget bound.

## Parameters and source

Let m be dyadic, d>=16 a power of two dividing m/4, r>=128, d<=r/8, and m>=r. Take exactly r decreasing regular gaps q_1>...>q_r in [m/2,m), all 1 modulo d, whose adjacent spacing and upper/lower endpoint holes are at most m/r. Central-window sampling in the frozen coset existence lemma has this property (its maximum spacing is 2b=m/r). Put p_0=m+1. Thus every decrement Delta_j=p_{j-1}-q_j is at most 2m/r, where p_{j-1}=q_{j-1} for j>1.

For residues a=0,...,d-1, set h_a=min(a,d-1-a). Let pi_a be the rank of a in the ordering (-h_a,a), and set

    v_a=m h_a+pi_a-a-(m/d) sum_b h_b,
    X_i=i+v_(i mod d),  i in Z.

The mean of v is zero. Since the centering term and mh_a are multiples of d, the residues of X_i are pi_a; hence X is a bijection of Z and X_(i+d)=X_i+d. Its comparison order is exactly that of the finite triangular keys (floor(i/d)+(m/d)h_(i mod d), i): at tied scores, physical positions are ordered by (-h_a,a). Rank-compressing any finite restriction therefore gives the same complete sorting trajectory.

Write V=max|v_a|. Since sum h=d(d-2)/4, we have V<=m(d-2)/4+d-1<=md/4. The source is sorted at every gap g>=m-1 whose residue modulo d is 0,1,or -1. For residue 1, the worst triangular slope is -1 and floor(g/d)>=m/d-1; at g=m+1 the increment is nonnegative. For residue -1, the carry in a+g supplies the missing one on each increasing slope; g=m-1 suffices. Ties follow the numerical key order. Gaps of residue 0 increase the key strictly. In particular the complete older coset/anchor prefix is an actual no-op. The source is also d-sorted, so gaps divisible by d remain inert throughout.

## Exact periodic recurrence

At a q=1 mod d pass, define finite sums

    A_a=sum_(k>=1) 1[v_a-v_(a+k)>kq],
    B_a=sum_(k>=1) 1[v_(a-k)-v_a>kq],
    t_a=A_a-B_a, L=sum_a A_a.

Only kq<2V can contribute. Sorting the chain moves the token originally at i to i+qt_a. The map a -> a'=(a+t_a) mod d is a permutation; its output vector is

    v'_(a')=v_a-qt_a.                                    (1)

This follows directly from the finite chain rank formula: a token moves right past each smaller later token and left past each larger earlier token. All inversion partners lie in a bounded interval, so the same formula defines the periodic output, or can be obtained by restricting to an interval and taking an interior limit.

Define

    E(v)=sum_a v_a^2,
    S(v,q)=sum_(a,k>=1) (v_a-v_(a+k)-kq)_+.

Then the exact identity is

    E(v)-E(v')=2q S(v,q).                                (2)

Here is a proof by ordinary finite sorting. Restrict X to T entire d-periods and perform the finite q-pass on its raw numerical keys. At each adjacent chain exchange of inverted keys A>B, the sum of squared raw home errors drops by exactly 2q(A-B). Every original inverted key pair crosses once. Thus the finite energy drop is exactly 2q times its input inverted-key span sum. Both quantities have an interior density: the input span sum is T S+O(1), since every inverted partner is within 2V of its root; the final energy is T E(v')+O(1), since the one-pass radius4V lemma proved below gives agreement with (1) except in a bounded boundary strip. Here O(1) depends on the fixed m,d,q, not on T; the uniform raw-error bound <=V controls all boundary summands. Divide the finite identity by T and let T grow to obtain (2). The recurrence and locality proofs do not use (2), so this argument is not circular. It requires no monotonicity of the costs of different gap words.

Gap sorting preserves all previously attained gap-sortedness. This familiar order lemma also follows by comparing shifted q-chain order statistics; in the periodic setting all ranks are well defined by the finite inversion formula. The old m-1 sortedness and d-sortedness consequently hold after every pass. The maximum absolute raw error V cannot increase: after exchanging inverted keys A>B at i<j, both new errors B-i and A-j lie between the old errors B-j and A-i.

## Energy payment across the band

Before each pass the input is p-sorted with p=1 mod d, including the virtual p_0=m+1. Therefore v_a-v_(a+k)<=kp. If k>=d, write k_0=k mod d. The same difference is <=k_0 p<dq<=kq, since

    (d-1)(p-q)<=2dm/r<=m/4<q.

Thus each q-inversion has k<d and positive key span at most k(p-q). It follows that

    S<=d Delta L,
    E_before-E_after<=4m^2 d L/r.                        (3)

The triangular height variance is

    sum_a (h_a-mean h)^2=d(d^2-4)/48.

Since ||pi-a||_2<=d sqrt(d), m>=4d, and d>=16, the triangle inequality gives

    E_initial>=m^2 d^3/64.                               (4)

For clarity, the constant 1/8 in the norm lower follows from
sqrt(1/48-1/(12d^2))-1/m >= sqrt(21)/32-1/64 >=1/8.

At the last regular gap, q<=m/2+m/r<=65m/128. Old m-1 sortedness and new q-sortedness give the cyclic increments

    -q <=v_(a+1)-v_a<=m-1.

Here is the required sharp variance estimate, including the discrete correction. For a cyclic piecewise-linear function f of length d, slopes in [-B,A], and mean zero,

    integral f^2 <= d^3/[12(1/A+1/B)^2].                 (5)

At every regular height between the minimum and maximum, one ascending and one descending crossing give occupation density at least P=1/A+1/B. If the range is R, PR<=d. Bounding the remaining occupation mass by its squared distance to the range midpoint gives

    integral(f-mid)^2<=dR^2/4-PR^3/6<=d^3/(12P^2).

The last expression is increasing for 0<=R<=d/P. Variance about the mean is no larger. Interpolation has mean equal to the mean of the vertices, and exactly

    sum_a v_a^2=integral f^2+(1/6)sum_a(v_(a+1)-v_a)^2.

Consequently

    E_final<=m^2 d^3[(65/193)^2/12+1/(6d^2)]
           <=m^2 d^3/96.                                (6)

The last rational inequality holds already at d=16. Equations (3)--(6) prove

    sum_(j=1)^r L_j >= r d^2/768.                       (7)

The mandatory anchors m-1,3m/4,m/2 do not affect this calculation: the first is initially inert, and the others are multiples of d and remain inert. The theorem uses arbitrary r subject to its hypotheses. To apply it to the registered family, set r=r_m exactly, then use the frozen existence lemma to select its r central-window coset points. No finite experiment substitutes an arbitrary 128-point phase for an asymptotic r_m.

## Protected finite interval and actual numerical cost

Restrict X to positions 0,...,n-1, where n is a multiple of d and n>=64(r+1)V. A complete q-pass on raw keys has one-pass locality radius 4V. Indeed an output key at p has raw value in [p-V,p+V]; its original position t lies within 2V of p. Every original inverted partner of this token lies within 2V of t. Thus input agreement on [p-4V,p+4V] determines its complete chain inversion counts A,B and its output position. This uses the chain rank formula, not a claim that a pass only inspects a bounded number of positions. Both finite and periodic raw-error bounds remain <=V.

Induction over the r passes gives exact agreement with (1) wherever distance from the finite endpoints exceeds 4rV. Choose inversion roots in the fixed interval [4(r+1)V,n-4(r+1)V). All their periodic inversion partners are within 2V, and are present in the finite interval at the corresponding stage. This interval contains at least n/(4d) entire d-periods. Counting its actual input chain inversions proves

    W_band >= (n/(4d)) sum_j L_j >= n r d/3072.           (8)

Each complete gap insertion sort performs exactly its input chain inversion count in exchanges. Rank compression preserves all comparisons, so (8) is an actual finite numerical trajectory. Rank compression changes home errors by at most another V: counting keys below X_i shows |rank(X_i)-X_i|<=V, hence F_initial<=2nV<=nmd/2.

The finite verifier below checks the recurrence against actual finite rank arrays, the energy identity, old sortedness, and numerical band inversion counts. Its modest exact-r_m examples verify the observed protected interior directly; they are not asserted to meet the conservative n>=64(r+1)V theorem threshold. Separate small mesh examples do meet that threshold and check the radius argument. Analytic statement (8), not finite extrapolation, supplies the asymptotic lower.

## Consequence for a mean-only band interface

Follow the hard rank interval [0,n) by ordered identity padding [n,N), with dyadic N and N/n within constant factors of max(1,d/sqrt(r)). Every chain has the hard values before the padding values, so no exchange crosses their boundary. The hard trajectory and (8) persist. The global normalized mean is

    psi=F/(Nm)<=nd/(2N).

It follows that

    W_band/[N(r+psi^2)] >= c min(d,sqrt(r))              (9)

for an absolute c>0. In particular d about r/8 gives a growing sqrt(r) obstruction; slowly growing d with d^2=o(r) needs no padding and gives a growing d obstruction. The higher bands may be selected from the same coset so their prefix is inert, using r_(higher)>=r_m. Exact dyadic rounding changes only constants.

Equation (9) rules out a universal mean-only N(r+psi^2) bound on this coset-mesh family. The separate retree_61 constrained-spectral existence theorem may supply a slowly growing d compatible with the registered weighted conditions; that compatibility is an additional theorem, not an assumption of this note. A full-word lower would still require control of the same affine orbit through further bands. No such persistence claim is made here.

There is also a deterministic uniform threshold-profile consequence, independently audited by retree_61. For a numerical rank cut a, let ell^a_s count ranks <=a in the old-m residue chain s. Set

    Psi_profile=sup_a (1/m) sum_s |ell^a_s-mean(ell^a)|.

The maximum numerical home error G is <=2V, including identity padding. Thus the low set contains every position below a-G+1 and is contained in the prefix below a+G+1, with endpoints clipped to [0,N]. Each ell lies between the corresponding two prefix residue counts. These counts differ, across all residues and both endpoints, by at most 2G/m+2. Therefore

    range(ell^a)<=4V/m+2<=d+2,  Psi_profile<=d+2.

The same bound holds for the supremum normalized root-mean-square profile. The array is m-sorted at entry, so these counts are its actual low-set heights. With d^2=o(r), take N within constant factors of n: (8) divided by N(r+Psi_profile^2) grows at least as a constant times d. This is a distinct obstruction to a proposed uniform-threshold profile interface. The profile interface is a conjecture under investigation, not a registered theorem that this note assumes.
