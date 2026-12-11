# Arbitrarily large distinct-band fees even when the entrance stock is at most m

2026-10-27. Exact scope corollary of the existing §531 common-source
CRT acquisition theorem. It strengthens BB6: the proposed universal
W_block<=C n(m+A) is false even with H held and A=sigma_entry/H<=m.
It does not refute the specific previously acquired sparse-anchor class.
No new general Shellsort lower bound or classification is claimed.

## BC1. A finite common-source construction

Take ANY m pairwise-coprime integers p_i>=2 and q=product_i p_i. Put

    N=q m,       g_i=q+q/p_i,       q<g_i<=3q/2.

All m gaps are distinct, and fix any chronological order. Use §531's
single q-sorted lexicographic CRT rank-block source y of length N,
omitting only the preliminary q-chain reversal. This is an ordinary
permutation holding q, and its maximal displacement is at most N-1.
Hoeffding therefore supplies an ordinary all-theta Gaussian proxy
sigma_entry<=N, hence

    A=sigma_entry/q<=m.                               (BC1)

This is a genuine entrance, supplied if desired by literally executing
the inert q-pass. There is no mean-input or independent perpass source.

For every selected pass i, §531.2--4 gives on that SAME actual history

    W_i(y)>=U_(p_i)(N,g_i)-N(p_i-1)/2,
    U_(p_i)(N,g_i)
      >=N^2(p_i-1)/[4q(p_i+1)]-N(2p_i+1).             (BC2)

These finite inequalities allow different unequal actual g-chains and
require no N->infinity interchange with growing p_i. Earlier passes
retain the old CRT atoms; the lex rank blocks make all the fees jointly
compatible, exactly as proved in §531.3.

## BC2. No prime-distribution theorem is needed

Fix any desired integer ell>=1 and choose ell distinct small primes
p_1,...,p_ell. Add arbitrary further distinct primes until there are m
radices, and keep the chosen ell among the m chronological requests.
Only Euclid's infinitude of primes is needed; no estimate for the mth
prime or pairwise-coprime interval is used.

Let

    E_ell=sum_(i<=ell)[(2p_i+1)+(p_i-1)/2].

Sum BC2 for just those ell passes, and use nonnegativity for all others.
Since (p_i-1)/(p_i+1)>=1/3,

    W_block(y)>=ell N^2/(12q)-N E_ell
                  =ell N m/12-N E_ell.               (BC3)

Choose m>=24E_ell/ell. Then

    W_block(y)>=ell N m/24.                          (BC4)

Yet F_entry=sum|D|<=N^2, so the proposed additive denominator satisfies

    N m+F_entry/q<=2N m,
    W_block/[N m+F_entry/q]>=ell/48.                  (BC5)

The same conclusion holds for the softer denominator N(m+A), because
BC1 gives A<=m. Since ell is arbitrary, no absolute constant C can make
the proposed generic bound true. Every parameter choice is finite; the
large q merely determines a legitimate original length N=q m.

This is a genuine multi-runner common-source obstruction. It does not
add different node maxima, and it does not need each of the m requests
to be expensive. The first fixed ell radices already force an arbitrarily
large multiple of Nm when m is then chosen sufficiently large.

## BC3. What remains open for the positive construction

The source holds q but generally does not hold q+1 or the previous
stage's cofinite sparse-anchor family. Thus it refutes generic soft
stock plus one modulus, including A<=m, while leaving the stronger
SC7/SC10 question on the true accumulated previous class unresolved.

The fresh standalone small literal checker constructs the same ordinary
CRT input from scratch, executes every real complete pass, verifies its
exact cyclic-phase fees and the finite BC2 inequalities, and counts the
inert q acquisition separately. Its finite examples validate the
implementation; BC2--5 prove the all-size scope result.

Completed fresh literal audit: eight ordinary histories, 29 complete
actual band passes, 652,533 successful moves, 1,428,728 key comparisons,
908,670 scans; the literal inert q acquisition costs TOTAL 321,564
separately. Every actual fee equals its independent exact cyclic-phase
sum and satisfies the finite BC2 inequalities. Both forward and reverse
radix order are checked on the smaller cases, with its own corresponding
single lex source. All checks completed with exit0; no old audit main
or frozen constructor was invoked.
