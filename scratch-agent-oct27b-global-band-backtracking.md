# The exact physical backtracking gate for a complete direct band

2026-10-27. Same-input accounting for one actual fixed word whose gaps
all lie in [h,2h). This is not a new upper bound: it identifies the
physical quantity that would turn a sparse-band endpoint guarantee into
a smaller paid whole-block fee. No frozen/shared state is changed.

For every original named key k, let R_k and L_k be the total physical
lengths of all its actual rightward and leftward successful exchanges
through the block. Include every event from each literal complete
insertion pass. Every gap g event contributes g to one R and g to one L,
so exactly

    sum_k(R_k+L_k)=2 sum_t g_t W_t.                    (BB1)

Write B_k=min(R_k,L_k), and let p_k,p'_k be its physical entry/exit
positions. Then R_k-L_k=p'_k-p_k and

    R_k+L_k=|p'_k-p_k|+2B_k.                          (BB2)

Since g_t>=h, these identities give the true block estimate

    W_block <= [sum_k|p'_k-p_k|]/(2h)
                            +[sum_k B_k]/h.           (BB3)

With original numeric rank r_k and entry/exit displacements D,D',
sum|p'-p|<=sum|D|+sum|D'|. Every actual inverted exchange contracts the
ordinary L1 displacement sum, so this net-motion bill is at most
2sum|D|. Therefore

    W_block <=[sum_k|D_entry(k)|+sum_k B_k]/h.          (BB4)

This is an actual whole-history statement with every same original key
retained. It does not substitute a binary move count, independent
pass inputs, an analytical projection, or a desired output envelope.

If an entry soft stock gives sum|D_entry|<=n h A, and a particular
concrete band word were proved to have sum B_k<=C n h m, then its
complete fee would be

    W_block<=nA+Cnm,
    scans<=nm,
    C_block<=W_block+scans,
    TOTAL_block<=2nA+(2C+2)nm.                        (BB5)

Thus the needed additive A+m block price has a concrete physical payer:
the total backtracking length of named keys. The desired bound is not a
bound on the number of direction changes: one reverse excursion may
have length much larger than h. Nor does complete 2g-sortedness or a
bounded inversion degree by itself prove it.

The bound sum B_k<=Cnhm remains OPEN for the relevant OP/SF/direct
constructions. Generic matching words do not satisfy such a useful
global theorem: the old full-support descending quadratic-move example
already rules out treating the per-key path as automatically monotone.
One must use genuine retained-order relations between the selected
gaps, or a specific input-independent implementation with its own
backtracking proof. The new near-H output tables do not provide this
bill without such an argument.

## BB6. The unrestricted distinct-band conjecture is already false by §531

There is a decisive SAME-INPUT obstruction to extending BB5 to every
set of distinct band gaps, even with the lower band endpoint already
held. This reuses the existing frozen §531 common CRT acquisition
theorem; it is not a new classification or a new main lower bound.

Choose k pairwise-coprime integers m_i>=2, q=product_i m_i, and take

    g_i=q+q/m_i,       q<g_i<=3q/2.

The gaps are distinct, and may be put in ANY fixed order. Use §531's
single q-sorted lexicographic CRT block source y, omitting only its
preliminary q-chain reversal. On that one actual input, all g_i passes
simultaneously attain their conditioned fee up to the theorem's explicit
linear error. In its notation,

    W_(g_1,...,g_k)(y)
       >=N^2/(4q) sum_i[(m_i-1)/(m_i+1)]-N E_m,
    E_m=sum_i(2m_i+1)+(1/2)sum_i(m_i-1).               (BB6)

Since each ratio is at least 1/3, this is at least
kN^2/(12q)-N E_m. The entry has q-order genuinely, and every subsequent
old order is retained. The construction is not an independent maximum
for each pass: the original lex CRT rank blocks ensure all the displayed
actual fees along ONE history, as proved in §531.3--4.

For any ordinary permutation, its actual L1 displacement F satisfies
F<=N^2. Hence, once N is sufficiently large compared with qk and the
fixed finite E_m,

    W_block(y)/(Nk+F(y)/q) >=k/48.                    (BB7)

For example take N>=max(qk,24qE_m/k); then W>=kN^2/(24q)
and Nk+F/q<=2N^2/q. Since k is arbitrary, no absolute C can give

    W_block<=C[Nk+F_entry/q]

for every ordinary input and arbitrary distinct q-band gaps, even on
Fix(q). Thus a universal n(m+A) block lemma would be false. Any positive
application to the proposed sparse-anchor cooling word MUST include its
specific previously acquired orders or a substantially different word
structure; soft displacement size plus one held modulus is insufficient.

The CRT source does not automatically satisfy the proposed previous
sparse-anchor table, or Fix(q,q+1). It therefore does not refute those
more specific positive constructions, nor a full-schedule optimal bound.

The stronger generic restriction sigma_entry/q<=m does not rescue it:
fix ell small pairwise-coprime radices, add arbitrary different primes
until the total count m is sufficiently large, and take N=q m. Then
sigma_entry<=N gives A<=m. Only the ell fixed profitable passes are
needed: BC3 in `scratch-agent-oct27b-global-bounded-stock-crt-band.md`
gives W>=ell N m/12-N E_ell, so m>=24E_ell/ell gives ratio at least
ell/48 even against N(m+A). All remaining actual pass costs are
nonnegative. This is a finite common-source argument without PNT or
an estimate for the added primes.
