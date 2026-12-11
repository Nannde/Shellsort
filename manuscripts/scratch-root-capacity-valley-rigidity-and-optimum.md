# Fee-one reflection, critical profile rigidity, and exact two-sorted move optima through length459

2026-10-11. Root independent proof and bounded complete computation. No Lean or arbitrary-size optimum claim. All words are common fixed standard insertion schedules; moves and comparisons are separate objectives.

## 1. Exact fee-one characterization

For e>0, A_w(e)=1 iff the word contains gap q=e and every odd gap before its first occurrence is at least2e+1. Before the unique nonzero quotient, all zero-quotient passes leave e unchanged. The charged quotient must be1. After it, no further fee is allowed, while the final gap1 forces the residual to zero, so e-q=0. This proves necessity; the stated condition makes the same trajectory sufficient. Even passes are inert.

For two fee-one locations0<a<b, the b-pass must precede the a-pass; the latter's zero-cost prefix forces b>=2a+1. Hence at most floor(log_2(M+1)) positive fee-one locations lie in1,...,M. The descending Mersenne gaps2^j-1 attain this bound, so it is globally sharp.

More strongly, if A_w(q)=1 for odd q=2r+1, all preceding gaps are inert on0,...,q. The q-fold fixes0,...,r and reflects q-s to s with fee1. Thus

    A_w(q-s)=1+A_w(s), 0<=s<=r.

In the descending normal form, a fee-one q forces gap q to be present and forbids every odd gap p with q<p<2q+1. These are exact common-word realizability conditions, stronger than a generic positive Lipschitz curve.

## 2. Critical-radius rigidity at heights one through four

A complete original-edge enumeration on M=c_h=(3^h-1)/2, with peak budget h, records ALL terminal profiles. After the same proven parity pruning, the numbers are:

| h | M | search nodes | accepted word completions | distinct profiles | profile area |
|---:|---:|---:|---:|---:|---:|
|1|1|1|1|1|1|
|2|4|11|2|1|6|
|3|13|391|12|1|27|
|4|40|314031|504|1|108|

All gaps above2M-1 are inert on the test prefix, so these are universal statements about words, not only bounded original schedules. The unique profile is T(e), the balanced-ternary nonzero-digit weight, throughout0,...,c_h. Its area is h*3^(h-1). Different words may produce the same terminal fee profile; no context equivalence or intermediate-array equality is inferred.

## 3. Exhaustive first-record deficits

Let i_k be the first positive edge of fee k. The fixed-height capacity certificates imply i_k<=j_k=(3^(k-1)+1)/2 for k=1,...,5. Positivity/unit slopes force i_k>=k and i_k congruent k modulo2.

For each such possible i, enumerate all descending odd words up to2i-1, tracking edges0,...,i. Larger gaps are inert. Require fees below k on1,...,i-1 and fee k at i. A residual-budget cut for the first i-1 edges uses budget k-1, while the last edge uses budget k; no lastmax, endpoint or area conjecture is assumed. This completely audits the actual fold language rather than an abstract curve relaxation.

The maximum of the exact deficit

    D(w,k)=k*i_k-sum_(e=1)^i_k A_w(e)

is, for k=1,...,5, respectively0,1,6,25,92. The pure-three profile attains each value. The numerical formula is ((k+2)3^(k-2)-k)/2, with k1 treated separately. These five instances do not establish that formula for every k.

For every input length n with m=floor(n/2) and m>=j_k, the explicit worst-input template at i_k gives

    max_(Fix2) W_w >= k*m-D_k.

Thus minimizing over ALL legal common words preserves these five lower lines. The pure-three exact record envelope gives the matching upper whenever no higher line dominates.

## 4. Exact optimum through m229

For m=0 the cost is zero. For1<=m<=229, the optimized two-sorted worst-move value is exactly

    1,                    m=1;
    2m-1,                 2<=m<=5;
    3m-6,                 6<=m<=19;
    4m-25,                20<=m<=67;
    5m-92,                68<=m<=229.

Each is attained by one fixed descending powers-of-three word. The lower covers arbitrary order, repeats and any pass count through the proved normalization and the complete first-record certificate. Even and odd lengths2m,2m+1 have identical worst moves, so this determines beta_(2,W)(n) for every n<=459.

The next pure-three line is6m-321, crossing5m-92 at m229. At m230 the certified lower is1058 and pure-three upper1059; no optimum is asserted there. To advance the same proof scheme one needs the unproved level-five capacity and new first-record data. Finite agreement is not extrapolated to all m.

## 5. Why scalar capacity inequalities alone lose realizability

An explicit abstract core on0,...,40 is

    0,1,2,1,2,3,2,1,2,3,2,3,4,3,2,3,2,1,2,3,2,3,2,3,2,3,4,3,2,3,2,3,2,3,4,3,2,3,4,3,4.

Its maximum is4 and area102, whereas actual critical profiles have area108. Extend it to0,...,100 by the exact scalar81-fold recipe d=floor((e+40)/81), A(e)=d+core(|e-81d|). This curve is positive offzero, even-reflectable, has unit slopes and correct parity. Direct checks show that every prefix through100 satisfies the proposed lastmax, endpoint and both suffix inequalities, and every fee-one point satisfies the reflection identity.

Nevertheless its worst functional at m100 is402, below the proven actual optimum408. The curve is not realizable by any gap word: its critical height4 core contradicts the complete rigidity certificate. Thus even those capacity inequalities plus fee-one reflection do not fully characterize the physical fold language. This is a relaxation obstruction, not an improved algorithm or a counterexample to the actual optimum.

The way forward is to retain actual max-plus preimage history or an equivalent low-fee language/critical-profile constraint. A conventional curve-height potential is too coarse for exact optimization. General capacities and the final unrestricted Shellsort matching problem remain open.
