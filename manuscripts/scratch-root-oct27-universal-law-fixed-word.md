# Every fixed input law has a logarithmic-mean fixed word

2026-10-27. A positive consequence of the existing project theorems
518--519, and a correction to the recent research state. The secondary
uniform-original-input existence result was already proved in519;
recent continuation notes incorrectly called it open. The main
deterministic worst-case matching problem remains open. No frozen
source, index, ledger, or old verifier is modified by this note.

## UL1. The exact theorem being used

`scratch-root-logarithmic-mean-shellsort.md`, equation519.7, supplies a
finite distribution R_N on legal complete-insertion gap words with

    for EVERY x in S_N:
    E_(w in R_N) TOTAL(w,x) <= U_N,
    U_N=2^51 N bitlength(N),                       (UL1)

for N>=2, with N=1 separately trivial. Every supported word sorts every
ordinary input and is chosen before seeing the input. Repetitions and
nonmonotone gap order are permitted by the user's model. The number of
passes is bounded solely in terms of N. TOTAL includes actual successful
shifts, actual key comparisons, and all scans.

This is a project proof, not an externally peer-reviewed theorem. Its
mathematical dependency is the pointwise binary drift of518, derived
from517's same-input lag contraction, a restricted large-sieve bound,
and low/high denominator absorption. Finite audit files alone are not
its justification. Root and the lower lane reread this chain here; no
specific proof error was identified. The source's very large absolute
constants and expensive exact deterministic synthesis remain material
limitations, even though they do not change these asymptotic statements.

## UL2. Any original input distribution, not only uniform input

Let mu_N be ANY probability distribution on S_N, fixed independently
of which word will be selected. Since both sets are finite, UL1 gives

    E_w E_(x in mu_N) TOTAL(w,x)
       = E_(x in mu_N) E_w TOTAL(w,x) <= U_N.

Consequently there is a single word w_(N,mu) in support(R_N) such that

    E_(x in mu_N) TOTAL(w_(N,mu),x) <= U_N.          (UL2)

The selected word still sorts EVERY input, including inputs outside
mu_N's support; the bound is only on its mu_N average. It is fixed
before the realized original input. This statement holds for arbitrary
real probabilities; exact computable selection below is stated only
where the probabilities can be compared exactly.

For a specified finite rational law, enumerate the finite support of
R_N and define w_(N,mu) to be the lexicographically first minimizer of
the exact weighted sum of actual TOTAL over the input support. This is
a finite computable algorithm depending only on N and the law, with no
access to the future realized input. Its offline synthesis can be
enormously expensive. No efficient synthesis theorem is asserted.

Uniform mu_N recovers519.2: the original-input expectation for a truly
fixed computable word is Theta(N log N), with mandatory scans supplying
the lower bound. The proof does not replace INPUT randomness by WORD
randomness: WORD randomness first supplies a finite average, after which
one word is fixed and only ORIGINAL INPUT remains random.

## UL3. A cheap word for the full original CB law

For the original CB parameters K>=2, q=2^K and N_K=64K^2 q^3, retain
the full K independent coordinate Walsh characters and every original
parameter range. Rank-standardize each finite raw input once. The
resulting mu_K is a finite rational input law, so UL2 yields a computable
fixed word Q_K with

    E_(mu_K) TOTAL(Q_K,X)
       <=2^51 N_K bitlength(N_K)
       <=9*2^51 N_K K.                            (UL3)

Indeed log2 N_K=6+2log2 K+3K and bitlength(N_K)<=9K for K>=2.
The same conclusion applies if an immutable uniform permutation of the
q residue rows is included in the original law: that remains a finite
rational law, selected before the word. Continuous parameter variants
also induce probability distributions on finitely many rank permutations,
so existential UL2 applies to them even without exact synthesis.

These are the FULL original joint patterns, not the collapsed or
short-period counterfamilies CC/OB. Thus restoring full joint-pattern
independence cannot rescue a universal same-law Omega(N_K K^2) service
theorem. The obstruction is the quantifier order, not solely missing
pairwise geometry.

The CB initial-to-final bank demand itself remains valid:

    Phi_0-Phi_final >= K(K-1)/2-1/(8K).

It follows that a proposed whole-history inequality of the form

    Phi_0-Phi_final
       <= A_K * E_mu TOTAL(Q,X)/N_K + B_K          (UL4)

for EVERY legal fixed Q cannot have both A_K=o(K) and B_K=o(K^2).
Apply it to Q_K from UL3: its right side would be o(K^2), while the
left side is Theta(K^2). In particular, a constant-factor actual-fee
payer with O(K) initial correction is impossible on this fixed law.
The same restriction applies to a telescoping auxiliary credit whose
initial value is o(K^2) and whose terminal value is nonnegative.

This does not invalidate KA's activation ownership, KP's parking
inequality, or KV's exact vector-variation identity. It proves that
their missing uniform same-law service bound cannot have the hoped-for
strength. Kinetic unions and variation can be large even along a word
with small average actual cost on that law.

## UL4. The lower-bound quantifiers that remain available

The deterministic worst-case goal requires

    for EVERY fixed word w, there EXISTS a hard input x_w.

UL1--UL3 do not exclude this. A distributional approach may instead
choose a law mu_w AFTER inspecting w, and prove a large mean under that
law. Applying UL2 to mu_w then gives some OTHER cheap word v_mu; it
does not make the original w cheap. Keeping this distinction explicit
avoids the invalid swap of a common input law and a common word.

Likewise the word-dependent law can be a mixture of unchanged original
inputs selected using the whole fixed schedule, but its actual trajectory
must remain one original law throughout execution. Changing it again at
each pass would still require a valid whole-history payment argument.

Research action: stop seeking a super-logarithmic universal service
bound on one schedule-independent CB law, including its immutable random
row-permutation version. Pursue schedule-dependent hard inputs/laws or a
non-distributional adversary, while continuing the deterministic upper
construction. This correction leaves all main worst-case obligations
intact and restores the already proved secondary existence result to
the active research record.
