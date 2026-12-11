# Uniform nonconsecutive cubic potential: all k>=2, t>=1

2026-10-11. New scratch proof. The statement is an exact local theorem for arrays both k-sorted and (tk+1)-sorted. It does not settle arbitrary fixed-word Shellsort optimality. This proof is symbolic in both k and t and is not a finite-arity extrapolation. No Lean verification is claimed.

## 1. Statement and rank-count graph

For every integer k>=2, t>=1, and every array x of length N both k-sorted and (tk+1)-sorted,

    Inv(x) = W_1(x) <= floor(N*t*(k^2-1)/6).                 (NC1)

Ties can be stably ranked in increasing physical order, so it suffices to use distinct ranks.

At a rank cut let a_i count assigned ranks in physical residue i modulo k. The second sortedness constraint is exactly

    a_(i+1) <= a_i+t   (0<=i<k-1),
    a_0 <= a_(k-1)+t+1.                                   (NC2)

A legal edge increments one a_r and preserves NC2. Its exact inversion contribution is

    G_r(a)=sum_(i>r)(a_i-a_r)_+ + sum_(i<r)(a_i-a_r-1)_+.

This counts earlier smaller ranks physically to the right of the next position; every inversion is counted once.

Define b_i=k*a_i+i and Z_i=k*b_i-sum_j b_j. Define, with cyclic indices,

    U2=sum_(d=1)^(k-1) d(k-d) sum_i(b_i-b_(i+d))^2,
    U3=sum_(d=1)^(k-1) (k-2d) sum_i(b_i-b_(i+d))^3,
    V3=sum_i Z_i^3.

The new potential is

    Phi_(k,t)=-U2/(2*k^4)
              -U3/[12*k^4*(tk+1)]
              +V3/[6*k^5*(tk-1)].                          (NC3)

For t=1 this is exactly the previously proved consecutive potential. For general t this is not a rescaling claim: its exact edge difference and its nonnegative slack are proved below.

## 2. Exact edge reduction

Spatial translation takes a to (a_(k-1)+1,a_0,...,a_(k-2)), equivalently cyclically rotates b and adds 1 to every b_i. NC2, legal edges, and G are preserved; NC3 is invariant. Thus it suffices to increment color 0.

Subtract a_0 and put n_i=a_i-a_0 for 1<=i<k, n_0=n_k=0. Both ends of this edge satisfy NC2 if and only if

    n_(i+1)<=n_i+t  (0<=i<k).

Equivalently y_i=ti-n_i is nondecreasing with y_0=0 and y_k=tk. In particular 0<=y_1<=...<=y_(k-1)<=tk. Let

    D=k*((tk)^2-1),    S=sum_i n_i,
    A_i=tk^2-(tk-1)i,
    L_i=-2*i^2*k*t^2+2*i^2*t+2*i*k^2*t^2-3*i*k*t-i+k^2*t.

A direct finite difference gives the exact identity

    D[t*(k^2-1)/6+Delta Phi_(k,t)-G_0]
      = D*t*(k^2-1)/6 +(tk+1)S^2
        -sum_i A_i*n_i^2+sum_i L_i*n_i-D*sum_i(n_i)_+.
                                                               (NC4)

The constant difference is zero since the origin and its color-0 successor are related by spatial translation. The quadratic diagonal, quadratic cross, and linear coefficients are independently verified symbolically by scratch-agent-nonconsecutive-verify.py. In particular

    coefficient(n_i^2)
      =1/[k(tk-1)]-1/[2(tk-1)]-(k-2i)/[2k(tk+1)]
      =[(tk+1)-A_i]/D,

    coefficient(n_i*n_j)=2/[k(tk-1)]=2(tk+1)/D,

    coefficient(n_i)
      =2i(k-i)/k^2+(k-2i)^2/[2k^2(tk+1)]
                   +(k-2i)/[2k(tk-1)]=L_i/D.

## 3. Reduction to three-plateau vertices

For all i from 1 to k-1, A_i>0 (its minimum is tk+k-1). At a fixed sum of the y_i, S is fixed. Thus the right side of NC4 is concave: the diagonal quadratic is negative definite, the linear term is affine, and minus the positive-part sum is concave.

The vertices of the monotone fixed-sum polytope are

    y=(0^a, (t*c)^b, (tk)^d),
    a+b+d=k-1, b>=1, 0<=c<=k.

Indeed, two distinct non-boundary levels can be varied in opposite directions, weighted by their block sizes, preserving the sum and monotonicity. Thus a vertex has at most one interior level. Concavity reduces positivity to these vertices.

Write m_i=n_i/t=i-y_i/t. After division of NC4's right side by the positive t, the polynomial to prove nonnegative is

    Q=D*(k^2-1)/6 + t*(tk+1)*(sum_i m_i)^2
      -t*sum_i A_i*m_i^2+sum_i L_i*m_i-D*sum_i(m_i)_+.
                                                               (NC5)

The plateau is now m_i=i, i-c, i-k respectively. The index m in the following formulas is the last index of the middle block <=c, clipped to [a,a+b].

    sum_i m_i = k(k-1)/2-b*c-d*k,
    sum_i(m_i)_+ = a(a+1)/2
      +[(a+b)(a+b+1)-m(m+1)]/2-(a+b-m)c.

The other sums in NC5 follow from Faulhaber formulas through degree three.

## 4. An exact all-parameter nonnegative certificate

Set t=T+1 with T>=0. In each of the following cases all parameters except z are nonnegative, and 0<=z<=1:

* Lower: b=B+1, k=a+B+d+2, c=a*z, m=a.
* Upper: b=B+1, k=a+B+d+2, c=a+B+1+(d+1)z, m=a+B+1.
* Interior: b=ell+h+1, k=a+d+ell+h+2, c=a+ell+z, m=a+ell.

These cases cover 0<=c<=k; the interior case splits at all integer middle-block indices. In each case NC5 is quadratic in z. Its exact Bernstein expansion is

    Q=B0*(1-z)^2+2*B1*z*(1-z)+B2*z^2.

Every coefficient of every monomial of each B_j in the remaining nonnegative parameters is nonnegative. Exact nonzero term counts are

    lower:    0, 75, 81;
    upper:  120,126,  0;
    interior:255,294,294.

The complete 1245 nonzero positive rational coefficients are stored in scratch-agent-nonconsecutive-certificate.json. The generator scratch-agent-nonconsecutive-build.py uses symbolic summation. The independent checker reconstructs NC5 with closed Faulhaber sums, reconstructs the certificate, verifies polynomial equality for each case, and verifies numerator positivity, denominator positivity, and nonnegative powers for every stored monomial. The certificate proves Q>=0 for every allowed parameter value, including every integer k>=2,t>=1. It even proves the real monotone bridge inequality for every real t>=1.

Combining NC4 and this positivity gives the local edge inequality

    G_r(a)<=t*(k^2-1)/6+Delta Phi_(k,t).                    (NC6)

## 5. Endpoint cancellation and conclusion

At the initial cut a=0. At the final cut N=kL+s with 0<=s<k,

    a_i=L+1[i<s].

Its b-vector is obtained from the initial one by s spatial translations and a common shift. NC3 is invariant under these operations, so initial and final potentials agree exactly. Summing NC6 over the N ranks gives NC1. Inside a q-chain this also proves

    W_q<=N*t*(k^2-1)/6,
    C_q<=N*t*(k^2-1)/6+(N-q)_+

under retained kq and (tk+1)q sortedness. Summing the per-chain integer floors can only improve the displayed bound.

The root independently supplied the following exact sharpness construction. Take M>=t(k-1), N=kM, and

    X_(ka+r)=ka-(tk-1)r,    0<=a<M, 0<=r<k.

These values are distinct (their residues modulo k are r). Advancing k increases X by k. Advancing tk+1 increases X by 1 in a nonwrap residue and by tk^2+1 across the wrap, so X is both k-sorted and (tk+1)-sorted. For r<s and d=s-r, an inversion occurs between blocks separated by ell precisely for 0<=ell<=td-1. Thus

    W_1=sum_(d=1)^(k-1)(k-d)*sum_(ell=0)^(td-1)(M-ell)
       =N*t*(k^2-1)/6-k*t*(k^2-1)*(tk-2)/24.              (NC7)

The threshold on M makes every counted block lag available (a lag equal to M would have zero contribution, but none is needed). The leading coefficient in NC1 is therefore sharp for every fixed k,t. This sharpness count is independent of the potential argument.

## 6. Validation and limits

The independent exact audit passes: three all-parameter polynomial identities; 1245 positive monomials; three symbolic edge-coefficient identities; 61059 exhaustive integer bridges; 250 larger random exact edges and spatial symmetries; and 3116 endpoint cancellations. These finite checks supplement the symbolic proof rather than replace it.

No original registered theorem, verifier, or audit was changed. This result proves a sharp-density local theorem for one nonconsecutive two-gap family. It does not prove the optimum for a general coprime residue family, a common efficient prefix, inter-pass potential cancellation, or a Poonen-matching arbitrary fixed word.
