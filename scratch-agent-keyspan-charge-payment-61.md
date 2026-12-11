# Finite charge payment for a retained p/h pass

This is a finite-array theorem for arbitrary p/h-sorted numerical inputs.
It requires neither initial d-sortedness nor an affine model. Its additive
key-mass term is explicit and is not a sharp all-input insertion-cost bound.

Let d,q,p,h be positive integers with p >= q,

    p == q == 1 (mod d),  h == 3 (mod d).

Put a = 3q-h > 0 and delta = p-q >= 0. Let A be a finite numerical array
sorted at gaps p and h, and let B be its complete q-sort. As in the
companion monotonicity note, let

    S_g(A) = sum_{k>=1} sum_i max(A_i-A_{i+kg},0).

Define T(A,B) = sum_i max(A_i-B_i,0) = ||A-B||_1/2. Then

    S_q(A) <= (2+6 delta/a) T(A,B)
              + (3d/a) (S_d(A)-S_d(B)).                (T)

In particular, the fine condition a >= 2 delta gives the simpler constant
5 in place of 2+6 delta/a. The potential drop is universally nonnegative
by the companion theorem.

## Exact binary charge identity

Fix a threshold, giving bits b on [0,N), padded by zero to the left and
one to the right. Let b' be the q-sorted bits. For each d residue r, set

    c_r = sum_{i=r mod d} (b_i - 1{i>=0})
        = -number of finite zero bits in that d-chain.

Let c'_r denote the output charge, and let j(i)=floor(i/d). The elementary
binary inversion formula on each d-chain gives

    Delta S_d = sum_{0<=i<N} j(i)(b'_i-b_i)
                + (1/2) sum_r (c'_r^2-c_r^2).         (1)

For clarity, if that chain has m_r finite entries and z_r ones, its
inversion count is

    sum_{ones i} (m_r-1-j(i)) - z_r(z_r-1)/2.

Subtract the output formula, use c_r=z_r-m_r, and use conservation of
the total one-count to obtain (1). This handles unequal chain lengths
and all finite endpoints exactly.

For any retained sorted gap s and residue r, write r'=(r+s) mod d and
kappa=(r+s-r')/d. Padding preserves b_i <= b_{i+s}. Summing the finite
nonnegative discrepancies along that d-chain gives

    c_r-c_{r'} <= kappa.                              (2)

This is a charge inequality for the actual finite input, not an assumed
periodic profile. It holds at p,h and every nonnegative semigroup sum
of p,h, because those positive sorted paths stay within the finite array
whenever their endpoint does, and the ordered padding covers the rest.

## Transport pairing and its lower bound

On each q-chain, pair the positions u that change 1 to 0 with positions
v that change 0 to 1. There are equally many of both. Every source is
before the sorted binary transition, and every sink after it, so u<v.
Each pair has v-u=tq with integer t>=1. Any bijective pairing works. Let
K be the number of pairs. The total rightward binary displacement is

    sum_pairs t = I_q(b) = S_q(b),                     (3)

since an adjacent 10 swap increases the one-position sum by one in its
q-chain and removes one binary inversion; the final chains have none.

The moment term in (1) is the sum of j(v)-j(u) over these pairs. Convexity
of the square gives the more precise identity

    Delta S_d = sum_pairs [j(v)-j(u)+c_{v mod d}-c_{u mod d}]
                + (1/2) sum_r (c'_r-c_r)^2.          (4)

For a pair with t=3k+j, 0<=j<=2, take s=kh+jp. This retained semigroup
gap has s == tq (mod d). Apply (2) between the residues of u and v to
its charge difference. The pair's bracket in (4) is at least

    alpha(t) = (tq-kh-jp)/d
             = [k a-j delta]/d
             = a t/(3d) - j(a/3+delta)/d.            (5)

Formula (5) also covers t=1,2; their bound may be negative. Sum (5),
discard the nonnegative square in (4), and use sum_pairs j<=2K and (3):

    Delta S_d >= a I_q/(3d) - (2a/3+2delta)K/d.

Rearranging yields the binary theorem

    I_q(b) <= (2+6delta/a)K + (3d/a)Delta S_d.         (6)

Since K<=floor(N/2), the fine condition also gives the crude bound
I_q(b)<=5floor(N/2)+(3d/a)Delta S_d. For binary insertion costs this is
a genuine drop payment with an O(N) additive term per pass.

## Numerical layer-cake lift and limitation

For each threshold theta, thresholding commutes with q-sort. Integrating
(6), the inversion count becomes S_q(A) and the potential drop becomes
S_d(A)-S_d(B). Moreover

    integral K(theta) dtheta
      = sum_i max(A_i-B_i,0) = T(A,B).

This proves (T). T is the value change at array positions, not the
number of insertion shifts. With keys ranging across a large numerical
interval, T can be large even for one short inversion. Thus (T) does
not establish Delta S_d >= c S_{q,long}, and it does not eliminate the
initial O(N^3/d) key-span budget. Those remain distinct tasks.

The verifier checks the exact charge identity, retained-gap charge
inequality, paired transport identity, gradient lower bound, and fine
constant-5 theorem for 187,709 exhaustive retained binary inputs. It
also checks the numerical theorem on 900 random distinct-rank linear
extensions of the p/h order, including three binary threshold checks
per input. See the separate JSON audit for the completed results.
