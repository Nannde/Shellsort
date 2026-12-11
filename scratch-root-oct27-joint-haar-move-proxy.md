# Joint Haar endpoint energy is the safe replacement for canonical atom charges

The schedule-independent lower tradeoff obtained by combining this proxy
with Poonen's comparison theorem is recorded in
`scratch-root-oct27-endpoint-scan-move-tradeoff.md`.

2026-10-27. Solo continuation, unregistered and not Lean verified. This
note deliberately abandons the failed canonical positive/signed partition
as a cost proxy and reuses the exact joint endpoint identity.

For one actual complete gap-g pass x->y, let p_t,p'_t be the physical
positions of original numeric rank t and define

    E_g(x)=sum_t |p'_t-p_t|/g.

All displacement lengths are multiples of g, so E_g is also the exact
Parseval square sum over every rank Haar coordinate and every fixed phase
of the physical g-grid cuts. The actual chain footrule/Kendall inequalities
give

    W_g(x) <= E_g(x) <= 2 W_g(x).                 JH1

This identity remains valid for arbitrary complete insertion chains; it
does not require matching. It also keeps the actual intermediate checkpoint
for every pass, unlike an initial/final net endpoint field.

For a fixed word Q=(g_1,...,g_m) on the same input orbit, put

    E_Q=sum_j E_(g_j)(x_(j-1)),
    B_Q=sum_j (N-g_j)_+.

Then

    W_Q <= E_Q <= 2W_Q,
    C_Q <= E_Q+B_Q,
    scans_Q=B_Q.                              JH2

The comparison inequality is the ordinary complete-insertion fact that
each successful shift pays one comparison and each nonroot insertion has
at most one extra failed comparison. It is a safe proxy, not an equality
of records.

The all-word pointwise move compiler reduces every legal fixed word to a
parent-ready matching representative with no larger W on every input. JH1
therefore implies that the unrestricted move optimum is within a factor two
of the minimum common-history endpoint-energy optimum over those matching
representatives. This reduction does not transfer B_Q or comparisons.

The remaining global target can now be stated without canonical interval
selection:

    construct one input-independent Q_N with
    max_x E_QN(x)=O(N log N)

for moves, and separately control B_QN and actual records for comparisons.
Any proposed schedule must keep all E_(g_j) on the SAME actual orbit; summing
per-pass or per-atom maxima from different inputs is invalid. The half-
rotation fast/slow example in the joint-Haar note proves that final endpoint
fields alone cannot replace this temporal sum.

This proxy is compatible with all divisor atoms and rank-residue fields only
when they are summed jointly before taking absolute values. It avoids the
linear Mobius variation barrier, but it does not provide the missing uniform
O(N log N) history budget. Goal remains active.
