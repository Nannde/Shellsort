# Ordered-tail padding transfers fixed Shellsort words to every size

2026-10-11. Root exact finite-boundary lemma. No Lean or asymptotic construction claim.

Let x be a distinct rank permutation of length n, and append the increasing keys n,n+1,...,M-1 to form P_M(x), M>=n. Every q-chain is a concatenation of an original prefix and a larger increasing dummy suffix. Sorting it preserves the original number of real keys and does not exchange any dummy key. Hence for every fixed word w, at every completed prefix,

    F_w(P_M x)=P_M(F_w x),
    W_w(P_M x)=W_w(x),
    C_w(P_M x)=C_w(x)+sum_(q in w)[(M-q)_+-(n-q)_+].

Each appended nonroot dummy makes exactly one failed comparison; original insertion comparisons are unchanged. The difference in counts of nonroot sites gives the last formula, including n<=q<M and q>=M. Arbitrary order, repetitions, and words not sorting the input are allowed.

If x is k-sorted then P_M x is k-sorted: original chains are ordered, the added rank ranges are larger, and every dummy suffix is increasing. Thus any common word sorting all length-M permutations also sorts all length-n permutations; the same restriction statement holds for Fix(k). Its moves and comparisons do not increase upon restriction.

In particular, if fixed full sorting words have O(M(log M/log log M)^2) worst comparisons at all dyadic M, choose the next dyadic size for each n. Since n<=M<2n, applying its fixed word directly to length n gives the same O(n(log n/log log n)^2) upper. Likewise any monotone regular asymptotic upper transfers. This performs the arbitrary-n completion of a conditional dyadic construction; it does not construct the needed dyadic words.

The independent verifier checks every complete state and exact cost difference, including unequal chain lengths, q exceeding one or both sizes, odd n, and nondivisor/repeated words. The proof is direct finite-chain concatenation.
