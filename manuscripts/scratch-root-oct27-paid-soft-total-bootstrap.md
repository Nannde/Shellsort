# Paid soft compression and the complete all-N TOTAL bootstrap

2026-10-27. Root integration of SP7 with the existing paid-compression
bootstrap and its slowly-varying version. Conditional theorem: the required
growing family of compression prefixes is NOT constructed here. The point
is to specify the correct full-cost constructive obligation without a
conductor requirement or an impossible fixed-log-power TOTAL target.
Unregistered, not Lean verified.

## PST1. A strictly weaker output condition, with the complete price kept

Let Q be a computable increasing unbounded sequence with
log(q_next)/log(q)->1 (all integers or powers of two suffice). Fix a<sqrt(2)
and delta>0. Define, using natural logarithms,

    F_delta(t)=(log(t+e^e))^2/(loglog(t+e^e))^delta.

Suppose every sufficiently large q inQ has a computable, input-independent
complete-insertion prefix P_q with the following properties on EVERY
ordinary input x of ANY finite length n holding q and q+1:

1. TOTAL_(P_q)(x)<=C n F_delta(q), with one uniform constant C.
2. Its ACTUAL output y has Gaussian displacement proxy sigma_q², where
   sigma_q<=C q^a, uniformly in n andx.

TOTAL means successful shifts plus actual key comparisons plus scans.
Both hypotheses must hold along the same actual prefix history. No
conductor bound, prescribed output semigroup, matching-pass restriction,
or independently maximized rank-cut input is required.

Then a computable fixed all-N standard Shellsort family exists with

    worst TOTAL(N)=O(N F_delta(N)).                       (PST1)

This theorem does not assert the hypotheses. For delta>2 they cannot
both hold, by the known unrestricted comparison lower discussed below.
The useful constructive range for this particular target is0<delta<=2.

## PST2. The local macro really sorts every length

Choose constants max(1,a)<s<sqrt(2) and a fixed integer k>s large enough
that, with K=(k+1)(k+2)/2,

    K*(s/k)^2<1.                                        (PST2)

Let M_q=ceil(q^s). Choose a computable integer radius

    R_q>=max(1,sigma_q sqrt(4ln(sigma_q+2)))

with R_q=O(q^a sqrt(log(q+2))). In using this definition one may replace
sigma_q by its explicit proved upper Cq^a, so no input is read. Then
16R_q/M_q->0. SP5 gives L_(R_q)(y)<=C_0 n on every ACTUAL prefix output,
with one constant C_0. This is the hinge tail of ordinary displacements,
not an assertion that the actual output has bounded maximum displacement.

Take the recursively ALREADY constructed original-input M_q-sorter
w_(M_q), whose true worst TOTAL is bounded by D(M_q). SP7 constructs a
fixed canonical suffix U_q that contains1 and, on every such y, satisfies

    TOTAL_(U_q)(y)<=n D(M_q)/(M_q-16R_q)+4C_0 n.

The suffix uses the finite-kernel joint-cost transfer, including scans;
its reference projection is analytical and the displayed error pays it.
Consequently the actual concatenation V_q=P_q U_q sorts every ordinary
Fix(q,q+1) input, at every finite length n, and pays

    TOTAL_(V_q)(x)<=n A_q,
    A_q=C F_delta(q)+4C_0+D(M_q)/(M_q-16R_q).          (PST3)

All positive-gap requests on a chain of length1 are vacuous. They have
zero moves, comparisons and scans, although charging n A_q is still a
valid convenient upper. Vacuous requested gaps may be dropped by length.

## PST3. Actual acquired entries and uneven-chain stitching

For target N choose the largest q inQ with q<=N^(1/k). For large N,
log q/log N->1/k and M_q<N. Enumerate distinct cells

    H=q^u(q+1)^v<N,   u,v>=0,

in descending numerical order. At each cell execute the literal word
H*V_q, meaning multiply every request byH and omit globally vacuous gaps.
The parent cells qH and(q+1)H were completed earlier or are vacuous.
Their complete sorts establish both required orders on every actual
H-runner. Every such order survives all intervening complete passes.
Thus the P_q premise is genuinely supplied by this SAME full word.

An actual gapHg is exactly gapg on each finite H-runner. Intrinsic numeric
ranks standardize the runner without changing its insertion comparisons,
moves or scans. The runner lengths n_r have sumN, including unequal short
endpoints, so summing (PST3) pays at mostN A_q for the entire cell. There
is no H ceil(N/H) substitution or repeated boundary padding.

For sufficiently large N, q^(k+1)>N, so every listed cell hasu+v<=k.
There are at mostK such cells. The last cell isH1, whose macro actually
sorts the entire original array. Hence the constructed family obeys

    D(N)/N <= K[C F_delta(q)+4C_0
                         +D(M_q)/(M_q-16R_q)].         (PST4)

For the finitely many base sizes use ordinary insertion. No source word
at an equal or larger N is queried; this is a finite strong recursion.

## PST4. Closing the recurrence without a circular optimal-word oracle

For the chosen fixeds,k,

    F_delta(M_q)/F_delta(N)->(s/k)^2,
    M_q/(M_q-16R_q)->1,
    F_delta(q)/F_delta(N)->1/k².

By (PST2), the inductive source contribution has a fixed coefficient
strictly less than1. Choose a sufficiently large uniform A so that its
remaining margin absorbs K C F_delta(q)+4KC_0. The finite base cases
increase A if necessary. Strong induction in (PST4) then proves
D(N)<=A N F_delta(N) for all N. Every word is computable from the stated
prefix construction and smaller already constructed words, never from
the realized input or an unknown optimal source.

## PST5. What is genuinely weaker, and what remains forbidden

The former conductor hypothesis c(S_out)=O(q^a) would imply a hard
displacement envelopeO(q^a), hence the soft condition above. The converse
is not assumed: the new route can allow a much larger conductor while
controlling the ordinary histogram. The actual acquisition TOTAL must
still satisfyPST1. Having a promising final basis without its prefix fee
does not satisfy either hypothesis.

More generally the proof needs only a fixed radius R_q=o(q^s) and a
uniform actual hinge bound L_(R_q)(P_q x)<=O(n F_delta(q)); Gaussian is
one sufficient way to obtain it. If only a second moment sigma² is known,
the naive radius sigma² may double its exponent and destroy the required
s<sqrt(2). This is why the full ordinary Gaussian theorem, rather than
just a variance assertion with the same symbol, matters here.

Poonen's Theorem4 applies to arbitrary input-independent gap order and
repetitions and proves worst comparisons Omega(N(logN/loglogN)^2).
Primary source: https://math.mit.edu/~poonen/papers/shell.pdf . Therefore
PST1 withdelta>2 is impossible. More strongly, replacing its prefix
TOTAL byO(n log^bq) for any fixedb<2 would let one choosebeta in(b,2)
with K(s/k)^beta<1 and would yield TOTAL O(Nlog^betaN), contradicting
the same lower bound. Such fixed-log-power savings remain a separate
possible moves-only question, where scans cannot be discarded afterward.

Atdelta2 a successful actual prefix would give a matching comparison and
TOTAL order against that known lower. It would still NOT automatically
settle optimal successful moves: its upper for moves and the currently
smaller move lower must be compared separately. The user's full objective
therefore remains stricter than satisfying this one constructive gate.

## Implementation and verification scope

No false implementation of an unavailable P_q is supplied. The proof
above explicitly reuses SP7 and the old actual coarse-cell construction.
The companion arithmetic checker verifies finite cell counts, uneven
runner cost additivity for actual literal words, and the stated asymptotic
coefficient limits. It is a sanity check of the reduction, not evidence
that the unknown compression family exists or that optimality is solved.

Fresh check completed:468 uneven-runner histories independently compare
global scaled words with standardized actual runner executions, including
all comparisons and scans;456 finite coarse grids check cell count and
chronological parent availability. Strict coefficient witnesses include
(s,k)=(1.1,6),(1.25,12),(1.35,32),(1.4,148). All checks pass. Close-to-
sqrt(2) choices have very small induction margins and correspondingly
large thresholds; these examples are not practical schedule claims.
