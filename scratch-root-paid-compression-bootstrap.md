# Paid conductor compression would yield a strict whole-Shellsort log-power gain

2026-10-17. Unregistered conditional construction. This records exactly why
the current compression research can close a global order improvement.
The compression hypothesis below is NOT proved. This is not an achieved
sub-Pratt bound or a stopping result. Frozen files are not modified.

## 1. A sufficient paid prefix, with no free entry acquisition

Suppose for every sufficiently large integer q there is a computable fixed
word P_q, and a computable cofinite retained semigroup S'_q containing q,
with these properties on EVERY ordinary input length m initially holding
q and q+1:

* Its actual successful shifts satisfy W_(P_q)(x)<=m p(q).
* Its actual output holds S'_q, whose conductor is at most C q^a.
* p(q)<=C(1+log q)^b, where b<2 and a<sqrt(2) are fixed constants.

The prefix is executed on the original array, and all of its moves are
charged. Gap order, number of passes and repetitions are unrestricted.
Comparison and scan costs require separate bounds and are NOT claimed to
improve by the following moves-only theorem.

One can take a>=1 without weakening the hypothesis. Choose real s with
max(1,a)<s<sqrt(2), then an integer k>s so large that

    K0*(s/k)^2<1,       K0=k(k+1)/2.

Choose b<beta<2 sufficiently close to 2 that

    K0*(s/k)^beta<1.                                    (1)

The construction below gives a legal input-independent all-N family with
worst successful shifts O(N (log(N+2))^beta). Thus proving the paid prefix
hypothesis would strictly improve the GLOBAL moves order, not just the
price of a local image class.

## 2. Finite-source extraction after the paid prefix

Use the real finite-rank-window theorem in the unregistered
scratch-route-word-selection-window.md. For q held by S'_q, its normalized
q-count graph has height H_q<=ceil((c'_q+q-1)/q), since every Apéry value is
at most c'_q+q-1. Its real entry/exit padding is therefore at most

    K_q=2q H_q=O(q+q^a).

Take n_q=ceil(q^s). Then K_q/n_q tends to zero. If an ORIGINAL all-input
n_q-sorter w has proved worst moves D(n_q), restricting it to Fix(S'_q)
gives the ALL-length intrinsic bound

    W_w(y)<=m D(n_q)/(n_q-K_q)    for EVERY y in Fix(S'_q).

This is the same word on all m; no best input or best output is chosen
at each checkpoint. After the actually executed P_q, concatenate w. The
resulting macro U_q really sorts every Fix(q,q+1) input, and pays

    W_(U_q)(x)<=m R_q,
    R_q=p(q)+D(n_q)/(n_q-K_q).                          (2)

For a one-element local array every positive-gap pass has zero moves.
Consequently (2) may be applied only to the keys in local chains of
length at least two, rather than charging an inert key R_q.

## 3. An all-N word and the otherwise dangerous top-degree cells

For a target N put q=floor(N^(1/k)); handle finitely many small targets
directly. List H=q^u(q+1)^v<N in descending numerical order, and execute
H U_q at each cell, deleting only genuinely vacuous gaps >=N. The parent
cells qH and (q+1)H were completed earlier, or their orders are vacuous.
Thus every local H-chain genuinely holds q and q+1 before its macro.
Every macro ends in a complete H-sort; the H=1 cell sorts the original
array. All acquisition belongs to this one actual fixed word.

For large q, no cell has total degree u+v>=k+1. There are at most K0
cells of degree below k. Each costs at most N R_q. Degree-k cells cannot
be charged as another k+1 full cells: their H satisfies

    q^k<=H<N<(q+1)^k,
    N-H<=Delta_q=(q+1)^k-q^k=O_k(N/q).

Every such H exceeds N/2 for large q. Exactly N-H local chains then have
length two and all others length one. Only 2(N-H) keys can move. Their
total macro cost is at most 2(N-H)R_q. There are at most k+1 such cells.
Hence the real complete-word certificate is

    D(N)/N <= J_N [ p(q)+D(n_q)/(n_q-K_q) ],
    J_N=K0+2(k+1)Delta_q/N=K0+O_k(1/q).                   (3)

This pays boundary stitching explicitly; a fixed-q lattice asymptotic
cannot simply be substituted when q grows with N.

## 4. Constructive induction, without using an unknown optimal source

Define the family recursively: for each large N use the construction
above with the ALREADY constructed family word at n_q; n_q<N. For the
finite base sizes use ordinary insertion. Formula (3) computes a valid
source certificate recursively. Since

    log(n_q)/log N -> s/k,
    n_q/(n_q-K_q) -> 1,
    J_N -> K0,

(1) leaves strict contraction in the coefficient of (log N)^beta.
The paid prefix has smaller exponent b<beta. Strong induction therefore
gives D(N)<=A N(log(N+2))^beta for one sufficiently large finite A.
The finitely many small targets merely enlarge A. Every word is finite,
computable and independent of its realized input; no optimal-word oracle
or nonconstructive seed selection is needed.

For example, if compression could reach c'=O(q) with p(q)=O(log q), one
could choose s only slightly larger than 1 and k=2. Any beta larger than
log(3)/log(2/s), and still below 2, would then be certified. This numerical
example remains conditional on that much stronger paid compression.

## 5. Exact missing obligation

The active work is to CONSTRUCT AND PROVE P_q with the stated uniform
prefix fee and conductor reduction. Current finite half-band common
duals and sawtooth tests do not prove it for all q or all inputs. A
median order's small local examples cannot be iterated as a theorem.
If a future construction has many low-move passes, its comparisons and
scans may stay large; that does not invalidate a moves gain, but it
does not solve the separate optimal-comparison problem. The full long
term goal, and the user's stricter non-stopping standard, remain active.

## 6. A bounded-ratio subsequence of q is sufficient

The compression hypothesis need only be proved on a computable unbounded
sequence Q whose successive elements have bounded ratio, for example
Q={2^j:j>=1}. A binary-digit construction does not need to extend to every
integer q before it can have a genuine ALL-N consequence.

Suppose q_next<=Aq for a fixed A. Given N, choose the largest q in Q with
q<=N^(1/k). Then q^k<=N<(Aq)^k. For sufficiently large q, no coarse cell
q^u(q+1)^v<N has u+v>=k+1. Charge every cell of degree at most k at its full
actual bound N R_q; there are at most K1=(k+1)(k+2)/2 such cells.
No small-boundary estimate is needed in this variant. Since
log(q)/log(N)->1/k, the resulting constructive recurrence is

    D(N)/N <= K1 [p(q)+D(ceil(q^s))/(ceil(q^s)-K_q)].       (4)

Choose k sufficiently large that K1*(s/k)^2<1, possible for every s<sqrt(2),
and then choose b<beta<2 with K1*(s/k)^beta<1. The same strong induction
proves the ALL-N moves bound O(N log^beta(N+2)). All source words are
recursively constructed at smaller ordinary lengths, and all genuinely
executed macros are charged. The factor A changes only the sufficiently
large threshold and lower-order logarithmic errors.

Thus a uniform paid prefix on powers of two, with fixed a<sqrt(2), b<2,
would already give the strict global moves order improvement. This is
still conditional: no such growing-q paid-prefix fee is asserted here.

The same argument also allows a computable increasing sequence Q with
log(q_next)/log(q)->1, even when q_next/q is unbounded. Then maximal
q<=N^(1/k) gives log(N)/log(q)=k+o(1); consequently q^(k+1)>N eventually,
and exactly the same degree<=k cell bound K1 and logarithmic contraction
apply. For example q_j=2^(j^2) is admissible. This matters if a future
paid construction uses growing radix dimension m=j and radix Q=2^j.
It does not supply the missing uniform actual acquisition bound.
