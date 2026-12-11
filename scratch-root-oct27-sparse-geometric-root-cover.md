# Positive root covers with omissions and unequal physical costs

2026-10-27. Root continuation. This extends the GC consecutive-root
certificate to any subsequence, including a partial chronological stream.
It is a constructive output certificate, not a new asymptotic fee bound.
Every representative below must already be genuinely held by the actual
word. No acquisition or scan is removed by the analysis.

## SR1. Selected roots and their explicitly paid digit ranges

Let H>=2, p>=2, gcd(p,H)=1 and c_j=(-p)^(-j) modulo H. Suppose H and
positive G_j congruent to c_j are retained. Choose any indices

    j_0<...<j_s.

Set P=p^(j_s-j_0), b_0=ceil(H/P), and
b_l=p^(j_l-j_(l-1)) for 1<=l<=s. Then

    M=sum_(l=0..s) (b_l-1) G_(j_l)                   SR1

is a valid bound on the largest Apéry representative modulo H. In
particular all distances at least max(0,M-H+1) are retained. For ordinary
distinct keys, the usual held-conductor argument gives the corresponding
uniform hard displacement bound; if the conductor is zero, order1 is
already held and the array is sorted.

Proof. Multiply the residue sums by the unit (-p)^j_s. The place for
digit l becomes (-p)^(j_s-j_l), whose absolute magnitude is the product
b_(l+1)...b_s. Starting from the last place1, the signed mixed-radix
sums with 0<=a_l<b_l form an interval of consecutive integers of length
product b_l=b_0 P>=H. At each induction step, translating the existing
interval by a positive OR negative multiple of its length produces
adjacent intervals. Every residue modulo H is therefore represented.
Undoing the unit multiplication, the same nonnegative digits give actual
positive held distances sum a_l G_(j_l), all at most M. Add nonnegative
multiples of the genuinely held H to obtain the conductor statement.

No signed physical gap is executed: negative signs occur only in the
modular proof of coverage. Omitting a root costs a larger radix on the
next selected root, precisely p^(j_l-j_(l-1)); the missing root is not
assumed free or replaced by an unavailable order.

## SR2. Exact finite optimization of this certificate

For fixed final index k, initialize

    D_k(j)=(ceil(H/p^(k-j))-1) G_j.

In increasing j, replace this value by the minimum of itself and

    D_k(i)+(p^(j-i)-1) G_j,  0<=i<j.

The value D_k(k) is exactly the smallest SR1 price over subsequences
ending at k. Minimize over k to obtain the exact best subsequence
certificate in O(m^3) arithmetic for m available roots. Integer sizes
are not hidden; this is an offline schedule/output calculation, not
sorting-time work charged to each numeric input.

The rule includes a singleton root, paying (H-1)G_j, and includes
consecutive or nonconsecutive streams with b_0 possibly1. Once the later
digits already cover H, an unused zero-range first digit may be deleted
without worsening the certificate. There is no assumption that a useful
stream must start at root0 or reach the original prescribed last row.

## SR3. Implication for an actual construction and remaining obligation

At a paid checkpoint of OP, EP, RK, or another true root acquisition,
one may use the actual final Apéry minima as the G_j. These are positive
consequences of executed passes. The certificate and its selected roots
depend only on that fixed word, so stopping when M reaches a prescribed
output target remains input independent. Every earlier helper is still
in the scan/move bill, including those whose root is omitted here.

If some selected roots obey G_j<=H^a/poly(h) and the explicit coefficient
sum in SR1 is sufficiently small, this certifies PST-strength output
even when unselected roots are much larger. This is an implication,
not a claim that the current acquisition supplies such a subsequence
at the required O(h^2/(log h)^epsilon) real-pass budget.

The fresh script `scratch_root_oct27_sparse_geometric_root_cover.py`
checks126 parameter cases. For each it compares the dynamic program
against ALL nonempty subsequences, explicitly enumerates the signed
digit cover modulo H, and independently recomputes the selected-root
Apéry vector by Dijkstra. The all-size proof is SR1's interval induction;
the finite tests validate the implementation rather than its asymptotic
extension. No frozen registration or old audit was rerun; not Lean verified.
