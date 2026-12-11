# Scale hardness of cofinite suffix minimax, with a uniform paid-suffix ceiling

2026-10-15. Root alone. A bridge from431's fixed-image exact variational
problem back to the unrestricted Shellsort goal. Uses classic direct
sums and Pratt's2/3 closure; lower baselines are the already audited
164 Poonen comparison theorem and187 actual move entropy theorem.
No new literature lower or priority claim. Not Lean-verified.

## Every retained image with minimum q still contains arbitrary q-inputs

Let A be ANY positive retained set with min A=q>=2, including gcd>1
sets. For any k>=1 and ordinary permutations x_0,...,x_(k-1) of q keys,
form their direct sum X: block j has q consecutive physical positions
and rank interval[jq,(j+1)q), arranged according to x_j.

Every gap>=q is held, so X holds ALL A. On ANY complete insertion pass
g, no successful exchange crosses the block boundaries: all earlier
block keys are smaller. Its subsequence inside each block is exactly
the standalone g-chain insertion subsequence on that q-input. Thus
on every prefix of ANY fixed word Q, blocks remain separated, and

    W_Q(X)=sum_j W_Q(x_j).                         (1)

Actual comparisons also have an exact boundary correction. For g<q,
EVERY local chain prefix-MIN record in every block after the first
adds a comparison with a smaller key in an earlier block, including
roots and nonroot insertions exhausting their local predecessors.
Let R_(g,j) be that block's actual local chain record count at that
stage. For g>=q the global array is g-sorted. Consequently

    C_Q(X)=sum_j C_Q(x_j)
            +sum_(g in Q,g<q)sum_(j=1)^(k-1)R_(g,j)
            +sum_(g in Q,g>=q)(kq-g)_+.            (2)

Occurrences, repetitions and gaps above the whole array length are
counted literally. For g<q every R_(g,j)>=g; the exact correction
generally depends on the actual local records. Equations(1)
and(2) concern the SAME original blocks through the SAME whole word;
there is no separate-stage maximizing source.

## A lower for all conditional words transfers the original difficulty

Write T_W(q),T_C(q) for the original unrestricted minima over all legal
sorting words on q keys of their respective worst-input costs.
For a fixed Q, delete gaps>=q to obtain Q_<q. If Q sorts every A-sorted
input of length kq, then Q_<q must sort every q-input, by the direct-sum
embedding. Choosing all blocks equal to a maximizing q-input gives

    max_(Fix A,kq) W_Q >= k*max_(S_q) W_(Q_<q) >= k*T_W(q),
    max_(Fix A,kq) C_Q >= k*max_(S_q) C_(Q_<q) >= k*T_C(q). (3)

Each objective chooses its own actual common block input; it is not
assumed to have the same witness for moves and comparisons. Minimizing
over Q preserves these bounds EVEN if Q depends on kq. Appending a
largest increasing tail gives the weaker floor(N/q) multiples for
every N. These finite lower bounds do not need cofiniteS or430 limits.

For fixed cofinite S with min q, let mu_S and nu_S be431's optimal
move and comparison leading coefficients. Then

    mu_S >= T_W(q)/q,
    nu_S >= T_C(q)/q.                              (4)

More precisely, for every fixed canonical Q with rho_Q from430,

    rho_Q >= max_(S_q)W_(Q_<q)/q,
    rho_Q+|Q| >= [max_(S_q)C_(Q_<q)+sum_(g<q)g]/q
                              +#{g in Q:g>=q}.     (5)

The second bound follows by taking k to infinity in the EXACT record
boundary(2); a large unused gap has a real comparison price on these
witnesses even if it makes no moves there. Its possible savings on
other inputs must still be proved. This does not prohibit the6/3/1
move improvement431.

Applying the previously audited lower baselines (not newly proving
them here), uniformly as q grows,

    mu_S = Omega(log q),
    nu_S = Omega((log q/log log q)^2).              (6)

Thus a cofinite conditional graph is not a constant-price problem
uniformly in its smallest retained gap. In particular an O(log q)
comparison leading coefficient is already ruled out by the original
Poonen comparison obstruction inherited in its q-blocks. Fixedq linear
inN statements430/431 do not bypass this growing-scale obstruction.

## A uniform all-N upper from actual retained order and truncated Pratt

Now assume gcd A=1, so S is cofinite. Let c be its conductor: every
integer>=c lies in S. Define the fixed deterministic suffix P_c to be
all distinct gaps2^a3^b<c in descending numeric order. For an actual
length N discard those gaps>=N. This is a legal all-N suffix ending1,
and obtaining A remains separately payable.

When gap g is processed, both2g and3g orders are already held: a
multiple<c was processed earlier, and a multiple>=c is inS at entry.
All such orders persist. In each g-chain, stride2 and stride3 order
imply every stride>=2 order, since every integer>=2 is a positive
combination of2 and3. Therefore its only possible inversions are
adjacent and pairwise disjoint. For every actual input/history,

    W_g <= sum_(g chains) floor(chainLength/2) <= N/2,
    C_g <= W_g+(N-g)_+ <= 3N/2.                   (7)

This is a SAME-input per-pass guarantee based on orders actually
established by this suffix, not an independently attained stage sum.
If p(c)=#{2^a3^b<c}, then the complete suffix has the UNIFORM bounds

    W_(P_c) <= N*p(c)/2,
    C_(P_c) <= 3N*p(c)/2,
    p(c) <= (1+floor(log_2(c-1)))(1+floor(log_3(c-1))). (8)

Take p(1)=0 for the already sorted case. The product bound deliberately
overcounts the triangular2/3 lattice and suffices. Bit sizes and gap
generation are separate from the key-comparison measure. This is the
classical Pratt argument restricted by an ACTUAL retained conductor,
not a newly improved global Shellsort algorithm.

For S=<q,q+1>, the Apéry representative in residue r is r(q+1),
so c=q(q-1), and(8) yields

    mu_(q,q+1), nu_(q,q+1) = O(log^2 q).           (9)

Combined with(6), the conditional scale problem has the rigorous window

    Omega(log q) <= mu_(q,q+1) <= O(log^2 q),
    Omega((log q/log log q)^2) <= nu_(q,q+1) <= O(log^2 q). (10)

This is a transferred calibration, not a strengthened global lower or
matching result. It locates a faithful version of the original gap
inside the exact spectral minimax interface431. An eventual positive
result needs uniform estimates on these conditional prices PLUS the
actual prefix acquisition and same-source compatibility across scales;
a negative result must still exclude ALL original schedules.

The direct-sum block witnesses also have distributional uses only under
their explicitly constrained input law. Their cardinality(q!)^k does
not by itself give a uniform-random-INPUT average lower in the original
N-key problem. The secondary TOTAL target remains separate and OPEN.

## Independent checks and a caught record boundary error

The initial unregistered draft counted only g local roots per later
block in(2). Direct insertion immediately rejected that formula: every
nonroot local record that reaches its chain boundary also gains a failed
comparison. It was corrected BEFORE registration to the full R_(g,j)
formula above. No frozen result was modified and no failed run is being
counted as verification of the erroneous formula. For example, two
q=2 reverse blocks with Q=(1) have local total C=2 but global C=4;
the extra record count is2, not the root count1.

The new standalone audit uses no earlier algorithm or frozen verifier.
It checks12006 complete repeated-block whole-word identities,1000
different-block actual histories,120 same-witness worst-block lower
attainers,4492 real Pratt stages with BOTH old orders and move/comparison
bounds,832 all-length complete conditional histories and1703 exhaustive
small retained-entry upper checks. Asymptotic lower results164/187 are
reused as proved baselines, not inferred from these finite tests.
