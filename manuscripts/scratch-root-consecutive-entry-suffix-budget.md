# A single actual entry budget controls every later move

2026-10-11. Root corollary of the uniform cubic theorem. No Lean or new inversion-monotonicity priority claim. The new role of the sharp cubic bound is to price an entire actual suffix once, rather than charge it independently at every pass.

For distinct keys let Inv(x) be the ordinary inversion count. A conceptual successful adjacent-q-chain exchange swaps positions i<j=i+q whose current keys A>B. Its exact ordinary-inversion decrease is

    1+2*#{i<t<j:B<x_t<A} >=1.

All pairs outside the interval cancel; intermediate keys outside(B,A) contribute zero change. Standard complete gapped insertion has exactly as many successful shifts as these conceptual adjacent-chain swaps and the same completed output. Therefore, on any one chronological actual word v,

    W_v(x)<=Inv(x)-Inv(F_v x)<=Inv(x).

This statement allows arbitrary order, repeats, any pass count, and a suffix that does not yet sort. It does not require an attained per-pass worst input or a fresh source.

If the actual entering state y is both k-sorted and(k+1)-sorted, the proved uniform cubic theorem gives Inv(y)<=floor(N(k^2-1)/6). Consequently every future word has

    W_v(y)<=floor(N(k^2-1)/6)-Inv(F_v y).

Even without a further retained-state assumption, the initial reserve suffices; complete passes in fact preserve those sortedness constraints too. Arbitrary future swap histories cannot regenerate ordinary inversions. This is the temporal transfer mechanism, not a claim that the rank-clock cubic potential itself telescopes across different q coordinates.

For actual key comparisons use the exact per-pass correction

    C_q=W_q+(N-q)_+-R_q,

where R_q counts nonroot strict minimum records of its current q-chains. Hence

    C_v(y)<=floor(N(k^2-1)/6)+sum_(q in v)(N-q)_+.

The scan sum cannot be omitted or inferred from moves. Choosing the single completing gap1 gives a sorting suffix with C_1<=floor(N(k^2-1)/6)+N-1. The all-k affine source and suffix(1) attain the move budget up to the explicit O(k^4) boundary term, so the uniform leading reserve coefficient cannot be improved.

As a concrete sufficient gate for a global construction: if one fixed prefix h_N sends EVERY original permutation into Fix(k_N) intersect Fix(k_N+1), at worst comparison cost B_N, then the common completing word(h_N,1) satisfies

    max C<=B_N+floor(N(k_N^2-1)/6)+N-1.

A Poonen-scale upper would follow from B_N=O(N(logN/loglogN)^2) and k_N=O(logN/loglogN). This is a sufficient interface, not a constructed prefix or a claim that producing the entry constraints is cheap. The analogous merger-scale target uses its own smaller budget and requires k_N^2 to fit that budget. Cost and input compatibility of the prefix must be proved separately.

The verifier checks the exact ordinary-inversion exchange identity, actual complete-pass moves/comparisons along chronological words, and the one-time sharp reserve on random admissible consecutive-sorted inputs plus the explicit affine family. The elementary inversion mechanism is credited as standard; no final optimal-complexity claim follows from this corollary alone.
