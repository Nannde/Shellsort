# Record-envelope supplement for the pure-3 integer-fold action

2026-10-11. This is a formatting and proof supplement to the frozen integer-fold variational note. It does not modify that note, the root fold proof, or any manuscript file.

For a nonnegative fee sequence A(1),...,A(m), write

    V(j) = sum_{e=1}^j A(e) + (m-j) A(j).

Suppose i is the first index at which the prefix maximum K=max_{e≤j}A(e) is attained. Then A(i)=K and

    V(i)-V(j)
      = sum_{e=i+1}^j (K-A(e)) + (m-j)(K-A(j)) ≥ 0.

The endpoint term is intentionally included in both displayed summands. Equivalently, use the disjoint form

    V(i)-V(j)
      = sum_{e=i+1}^{j-1}(K-A(e)) + (m-j+1)(K-A(j)).

Therefore the maximum in the exact fold functional is attained at a first-record index of the fee curve.

For the descending powers-of-three word, the edge fee H satisfies

    H(3u)=H(u), H(3u+1)=H(u)+1, H(3u+2)=H(u+1)+1,

with H(0)=0. Induction on u shows that the first index at which H reaches level k is

    j_k=(3^(k-1)+1)/2.

Indeed j_1=1. The recurrence maps the interval before j_k into levels below k; the first new level-k point is the 3u+2 branch with u=j_k-1, giving j_{k+1}=3j_k-1=(3^k+1)/2. Thus the record reduction is exact:

    V_3(m)=max_{k: j_k≤m} [k m - D_k],

where

    D_k = ((k+2) 3^(k-2)-k)/2.

The successive record differences are

    D_(k+1)-D_k = ((2k+7) 3^(k-2)-1)/2.

Since V_3(k+1)-V_3(k)=m-(D_(k+1)-D_k), an interior maximizing k satisfies

    D_k-D_(k-1) <= m <= D_(k+1)-D_k,

with the obvious endpoint convention at k=1; equality gives two adjacent maximizers. Since the increment is Θ(k 3^k),

    k = log_3(m) - log_3 log(m) + O(1).

At this k, D_k=O(m), while k m gives the leading term. Consequently the pure-3 family has the sharper asymptotic

    V_3(m)=m [log_3(m)-log_3 log(m)] + O(m).

This is a theorem about the fixed pure-3 merger word. It is not a universal lower over all decreasing odd subsets: the finite integer-fold optimization still needs a fee-curve argument that applies to every common word.

The recurrence was checked for all m≤80 in the frozen variational audit. A future independent proof/audit should separately certify the closed D_k formula and the record-envelope identity; this supplement is explanatory only and does not claim that the frozen audit checked those two symbolic steps.
