# A uniform cubic potential gives the sharp consecutive-gap inversion density for every arity

2026-10-11. Root independent symbolic theorem. No Lean or literature-priority claim. Unlike the earlier finite k=2,...,7 certificates, the parameter k remains arbitrary throughout this proof. The result is a sharp local insertion bound on Fix(k) intersect Fix(k+1), not the final all-schedule Shellsort optimum.

## 1. Actual rank-count state and spatial symmetry

A k-sorted permutation is read in increasing rank. At a cut let a_i count assigned ranks in physical residue i. Requiring(k+1)-sortedness is precisely

    a_(i+1)<=a_i+1 for0<=i<k-1,  a_0<=a_(k-1)+2.

A legal next rank increments one a_r while maintaining these inequalities. Its exact ordinary-insertion move contribution is

    G_r(a)=sum_(i>r)(a_i-a_r)_+ +sum_(i<r)(a_i-a_r-1)_+.

This assigns each original inversion once to its larger rank. No rank-distance weight is used.

Put b_i=k*a_i+i and Z_i=k*b_i-sum_j b_j. Spatial translation by one changes a to(a_(k-1)+1,a_0,...,a_(k-2)); equivalently b is cyclically rotated and increased by1. The admissible graph and gross action are preserved. Therefore a potential invariant under cyclic rotation and common translation of b needs to be checked only on increments of color0.

## 2. The same cubic formula for every k>=2

All residue indices below are cyclic modulo k. Define

    U2=sum_(d=1)^(k-1) d(k-d) sum_i(b_i-b_(i+d))^2,
    U3=sum_(d=1)^(k-1) (k-2d) sum_i(b_i-b_(i+d))^3,
    V3=sum_i Z_i^3.

The potential is

    Phi_k(a)=-U2/(2k^4)-U3/[12k^4(k+1)]+V3/[6(k-1)k^5].    (UC1)

It is cubic, invariant under the stated spatial symmetry, and needs no coefficient fitting for each k. Its values need not be nonnegative: the invariant finite state is bounded for each k, and exact endpoint cancellation will be used.

The local theorem is

    G_r(a)<= (k^2-1)/6 + Phi_k(a+e_r)-Phi_k(a).             (UC2)

Both states may be normalized by a common shift without affecting the formula. The whole proof of UC2 follows below; finite enumeration is only an independent check.

## 3. Reduce every edge to a monotone real sequence inequality

By spatial symmetry take r=0 and subtract a_0, writing n_i=a_i-a_0 for i=1,...,k-1, with n_0=n_k=0. Before and after incrementing a_0, admissibility is equivalent to

    n_(i+1)<=n_i+1, 0<=i<k.

Equivalently y_i=i-n_i is nondecreasing, with y_0=0 and y_k=k. Thus0<=y_1<=...<=y_(k-1)<=k. The actual move cost is sum_i(n_i)_+.

Set D=k(k^2-1), S=sum_i n_i, and

    A_i=k^2-(k-1)i,
    L_i=k^2+(2k^2-3k-1)i-2(k-1)i^2.

Direct differences of the three cubic moments in UC1 give the exact identity

    D[(k^2-1)/6+Delta Phi_k-G_0]
      =D(k^2-1)/6+(k+1)S^2
       -sum_i A_i n_i^2+sum_i L_i n_i-D sum_i(n_i)_+.
                                                               (UC3)

Call the right-hand side Q_k(y). The derivation uses only finite sums of powers; the accompanying symbolic checker verifies its constant, linear, diagonal-quadratic and cross coefficients with k symbolic. It remains to prove Q_k(y)>=0 on the monotone polytope. In fact this holds for real y, not only the integer states required by sorting.

## 4. Fixed-sum concavity reduces the problem to three plateaus

Fix sum_i y_i. Then S is fixed. Each A_i is strictly positive for1<=i<=k-1. The remaining terms in Q are a negative definite diagonal quadratic, a linear term, and minus the convex function D sum(i-y_i)_+. Consequently Q is concave on this fixed-sum slice.

Every vertex of the polytope0<=y_1<=...<=y_(k-1)<=k with fixed sum has the form

    y=(0 repeated a times, c repeated b times, k repeated d times),
    a+b+d=k-1, b>=1, 0<=c<=k.                             (UC4)

Indeed if two distinct levels strictly between0 andk occur, shift their entire blocks in opposite directions, weighted by block lengths, preserving the sum and order for a sufficiently small perturbation. Such a point is not a vertex. Conversely only the asserted form needs checking. Concavity then bounds every Q below by a convex combination of its values on these vertices.

For UC4 let m be the last middle-block index i<=c, clipped to[a,a+b]. Then

    sum(n_i)_+=a(a+1)/2
      +[(a+b)(a+b+1)-m(m+1)]/2-(a+b-m)c.

Together with n_i=i in the first block, i-c in the middle, and i-k in the last, this gives a polynomial Q(k,a,b,c,m) by elementary finite power sums.

## 5. Exact nonnegative-coefficient certificate on every plateau

There are three exhaustive parameter regimes. All free variables other than t are nonnegative, and0<=t<=1.

* Lower: b=B+1, k=a+B+d+2, c=a*t, m=a.
* Upper: b=B+1, k=a+B+d+2, c=a+B+1+(d+1)t, m=a+B+1.
* Interior: b=ell+h+1, k=a+d+ell+h+2, c=a+ell+t, m=a+ell.

The interior case splits at the integer indices of the middle block. The formula remains correct at shared endpoints. In each case Q is a quadratic in t. Express it in the Bernstein basis

    Q=B0(1-t)^2+2B1*t(1-t)+B2*t^2.                        (UC5)

The exact symbolic expansion gives the following numbers of nonzero monomials in B0,B1,B2:

    lower: 0,25,27;
    upper: 40,42,0;
    interior:85,98,98.

Every coefficient is a nonnegative rational number. The complete monomial lists are saved in scratch-root-uniform-cubic-symbolic-certificate.json. The checker independently reconstructs the plateau polynomial using closed Faulhaber sums and verifies equality of UC5 as a polynomial identity; it checks numerator nonnegativity and denominator positivity for every coefficient. Since every monomial variable and every Bernstein factor is nonnegative, UC5 proves Q>=0 uniformly for all nonnegative parameters, and hence all integer k>=2. This is a symbolic all-parameter certificate, not a finite list of k values.

Combining sections3--5 proves UC2.

## 6. Endpoint cancellation and sharpness

At the initial cut a=0. At the final cut of any length N, a_i=L+1[i<s], where N=kL+s. The corresponding b-vector is obtained from the initial one by s spatial translations and a common additive shift. UC1 is invariant under both, so its final value equals its initial value exactly. Summing UC2 over the increasing rank clock yields

    W_1(x)<=floor(N(k^2-1)/6),
    x in Fix(k) intersect Fix(k+1), every N and k>=2.      (UC6)

Section285's explicit finite affine source has

    W_1=N(k^2-1)/6-k(k^2-1)(k-2)/24

when N is a sufficiently long multiple of k. It attains UC6's coefficient asymptotically for every fixed k, with the stated uniform additive error for growing k. Thus the sharp density(k^2-1)/6 is now proved for all k, not only2,...,7.

Applied independently inside actual q-chains, retained kq/(k+1)q sortedness gives

    W_q<=N(k^2-1)/6,
    C_q<=N(k^2-1)/6+(N-q)_+.

This still has a genuine quadratic arity factor; the cubic potential makes its sharp size explicit, and does not magically remove it. It is a local same-state result. Across a different next gap or a different arity, a new coordinate potential may be regenerated; a global telescoping or packing theorem is still required for optimal Shellsort. No Poonen-matching word or universal all-schedule optimum is claimed here.
