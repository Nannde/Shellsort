# A scoped growing-arity obstruction for terminal single-column mergers

2026-10-11. Root corollary of the explicit consecutive-sorted source and completed-barrier compatibility. No Lean or all-schedule no-go claim.

Let K>=3 be a merger arity and b=K-1 orK+1. Consider ANY fixed merger word whose every nonterminal gap before its first gap1 is a multiple of b. This includes the descending powers-of-b word, but allows arbitrary order, repeats, and skipped powers.

Set k=min(K,b), so {K,b}={k,k+1}. The explicit consecutive-sorted input of section285 lies in Fix(K) and also Fix(b). Every prefix gap is a multiple of b, so every such pass is an actual move-noop on this source. Its first gap1 must therefore pay all original inversions. For every N>=2k^2, the ordered-tail construction gives

    max_(Fix(K)) W_w >=N(k^2-1)/16,
    max_(Fix(K)) C_w >=N(k^2-1)/16.

No maxima at incompatible entry states were added: one source is fixed before the word begins, the prefix is literally inert, and gap1 pays its known inversions. Extra comparisons only increase the cost. Thus these single-column mergers cannot meet a uniform comparison target O(N log N/log log N) whenever K grows at least on the scale sqrt(log N), including K asymptotic to(log N)^a with a>=1/2.

For a precise recursive consequence, let N=2^H, local lengths n=2^h, and all arities K(n)=2^d with d comparable to a log_2 h for a fixed a>0. Suppose every chosen local merger belongs to the single-column class above. Each recursive prefix uses multiples of its current K and completely sorts all K residue children. Therefore the completed-gcd barrier theorem makes prefix maximum and every merger-output maximum compatible on the same original input. The actual worst costs add over the tree.

For h in the top half[H/2,H], each local merger costs at least c n h^(2a), while one depth's total n is N. Each depth reduces h by O(log H), so at least c' H/log H top-half depths occur. For sufficiently large H the input-length condition n>=2k^2 holds uniformly. Consequently

    worst comparisons >=c'' N H^(2a+1)/log H.

The ratio to the Poonen target N H^2/(log H)^2 is bounded below by a positive multiple of H^(2a-1)log H. For a>=1/2 it diverges. Thus this specified completed-barrier, single-column family cannot match the target at these arity exponents.

This leaves0<a<1/2 open even within this family; the upper estimates may still be expensive, but those estimates alone are not lower bounds. More importantly, mixing gaps outside the multiple-of-b column invalidates the inert-prefix witness and is not excluded. Arbitrary nondivisor schedules, more general mergers, and the unrestricted Shellsort optimum remain open.

For calibration, the uniform cubic theorem gives an explicit upper for the powers-of-b word on Fix(K): every q-chain is k/(k+1)-sorted by initial K and the previous bq pass. With lambda_k=(k^2-1)/6,

    C_w<=N(lambda_k+1) ceil(log_b N).

This upper is valid on every actual entry but does not itself prove a matching whole-word lower. The no-go above instead uses the fixed source and actual barrier compatibility. The accompanying verifier checks finite inert prefixes, scaling, and actual gap1 costs; the asymptotic conclusion follows from the explicit source and depth count.
