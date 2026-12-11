# Conditional common-input multiband transfer for the nested coset word

Root proof, 2026-10-11. This is a reduction theorem. Its periodic reserve premise is NOT proved. It does not establish a full-word lower, and it cannot be used to add bounds from independent fresh sources.

Let the periodic integer bijection be X_i=i+v_(i mod d), with sum v=0 and ||v||∞≤V0. Restrict the SAME numerical keys to positions0,...,N−1; rank compress once. Restriction changes comparison outcomes nowhere. Complete finite and periodic passes preserve the raw numerical error cap V0: an inverted q-edge has old errors e_left,e_right satisfying e_left−e_right>q; its new errors e_right+q,e_left−q lie between the old errors. This holds for all anchors and repeated passes.

An inversion partner is at distance≤2V0. A token's destination follows its chain inversion rank and is at distance≤2V0. Thus a complete pass output at p is determined by incoming values within4V0 of p. Inducting over T paid or inert passes gives exact finite/periodic coupling at distance>4TV0 from the restriction endpoints. The chain-rank formula supplies this locality; no implementation claim that insertion sort reads only nearby values is needed.

Let L_j be the periodic inversion count of the j-th pass per translation class d, computed on the one evolved periodic state (§230). Choose complete residue periods of lower physical inversion endpoints within a common interior of distance4TV0+2V0. Every such inversion has both partners in the coupled region. Different periods give distinct pairs, and moves for a complete insertion pass equal chain inversions. If K complete periods fit, then

    W_finite ≥ K sum_j L_j,
    K ≥ floor((N−8TV0−4V0)/d)−2.

In particular K≥N/(4d) for all sufficiently large N whenever TV0=o(N), d=o(N). Later low-band passes may add cost but cannot remove already paid moves.

Take any fixed ε∈(0,1), N dyadic, and a common dyadic d→∞ that divides all nested sampling moduli on m≥N^ε. A permissible choice is a power of two at most the minimum §227 d_H on these bands. Then d=exp(O(sqrt(loglogN)))=o(r_(N^ε)), and d divides m/4 on every retained high band.

Take m0 the largest dyadic at most N/[d(logN)^3]. Use the §231 reflected source at scale m0. It has V0≤m0 d/4≤N/[4(logN)^3]. Every earlier regular gap is1modd and larger than m0−1; every earlier anchor is0 or−1modd and also large enough. The entire earlier prefix is therefore ACTUALLY inert on the SAME restriction. This remains true after rank compression.

Execute all bands m between N^ε and m0, including EVERY m−1 negative anchor and both divisible anchors. The total pass count satisfies T=O((logN)^2/loglogN), hence

    TV0 = O(N/[logN loglogN]) = o(N).

Moreover m0/N differs by only subpolynomial factors, logm0=logN−O(loglogN). Therefore the exact registered cardinalities obey

    sum_(N^ε≤m≤m0) r_m = Θ((logN)^2/loglogN).

The following is the missing premise, not a proved fact:

    sum_(retained high bands) L_regular,band
      ≥ c d² sum_(retained high bands) r_m

on this SINGLE source's correct-anchor periodic orbit, for an absolute c>0. A per-band c r_m d² bound is sufficient but stronger than necessary. Under that premise the common-input finite transfer gives

    W_full(N) = Ω(N d (logN)^2/loglogN) = Ω(B(N)d).

All fitting weighted-window, AL3 and mesh selection properties can coexist with these nested cosets by §227. If the premise were proved uniformly for the allowed central selections, the reduction would produce a constrained family with all those properties and super-B cost. It would refute properties⇒O(B), not automatically the unconstrained lex-first word and not all possible Shellsort words. The final optimum remains unresolved.

Uniform discrete shape tracking sufficient to produce the premise is the next mathematical gate. The exact continuum triangular reserve in §232 and the finite long-orbit data in §231 are not this premise.
