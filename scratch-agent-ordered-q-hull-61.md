# Ordered q-chain boundary hull and fixed-I_d edit transfer

2026-10-11. Independent scratch theorem and finite verification. This note creates a new proof/verifier/audit set; it changes no older frozen file, manuscript, or index. No Lean source or high-school guide was read. All claims below concern one pass with a stated boundary-supported entry error.

## Definitions and exact integer conventions

Let N,g,q,d,R be positive integers, lambda an integer with gcd(lambda,g)=1, and b a positive integer satisfying lambda q = -b mod g. Assume every complete physical q-chain has length at most R. For N>0 this condition is exactly ceil(N/q)<=R. The nonempty chains are

    C_r={r,r+q,...,r+q floor((N-1-r)/q)}, 0<=r<min(q,N).

Thus neither q|N nor g|N is assumed. Allow q>=N, when all chains are singletons. Set sigma(i)=lambda i mod g in {0,...,g-1}. Initialize the distinct source ranks x by the lexicographic order of (sigma(i),i). Let Q_q sort the entries increasingly on each complete q-chain. Let y have comparable entries, with

    {i:y_i!=x_i} subset E_H,
    E_T={i:sigma(i)<T or sigma(i)>=g-T},

where H is a nonnegative **integer**, and T will always be a nonnegative integer. A reachable permutation y of x is a special case; the transfer theorem itself does not need reachability or preservation of the global multiset.

Write B=b(R-1), C_g=ceil(N/g), M_d=ceil(N/d), and m_d=M_d-1. Integer boundary color counts are exactly

    |{c in [0,g):c<T or c>=g-T}| = min(g,2T).

In particular E_0 is empty, and E_T is the full physical domain if 2T>=g. For odd g, the first full-circle integer width is ceil(g/2), rather than floor(g/2). The exact physical multiplicity of a color c is

    n_c=0                         if r_c>=N,
    n_c=1+floor((N-1-r_c)/g)      if r_c<N,

where r_c is the unique residue in [0,g) with lambda r_c=c mod g. Consequently define the capped count

    C(T)=min(N,min(g,2T) C_g),       |E_T|<=C(T).

One can replace C(T) by the exact sum of n_c over its boundary colors when sharper finite constants matter. If an external estimate gives a real width h, use H=ceil(h), since E_h subset E_ceil(h). It is incorrect to use the physical count 2h C_g directly for arbitrary real h: at g=5,h=0.2, the boundary already contains color 0, whereas 2h=0.4. In the intended phase-budget application the width is a sum of integer phase contributions, so H is already an integer.

## Complete-chain hull lemma

**Lemma.** Every complete q-chain meeting E_H lies wholly inside E_(H+B). Therefore

    supp(Q_q y-Q_q x) subset union{C_r:C_r meets supp(y-x)}
                         subset E_(H+B).                       (1)

The first containment holds because the input lists, and therefore the sorted output lists, agree on every q-chain that contains no edited input site. This argument uses the full chain, rather than only the edited entries or a partial execution.

For the geometric containment, if 2(H+B)>=g then E_(H+B) is full and the claim is immediate. Otherwise suppose a chain contains a site i with color

    H+B <= sigma(i) < g-H-B.

For any site j=i+kq in the same chain, k is an integer with |k|<=R-1, and sigma(j)=sigma(i)-bk mod g. The ordinary integer sigma(i)-bk lies in [H,g-H), since |bk|<=B. It lies inside [0,g), so there is no reduction across the circular cut, and it equals sigma(j). Every site of this chain is outside E_H. This proves the contrapositive and hence the lemma.

This proof requires no order property of x or y. Ordered initialization is used later only for the optional explicit source inversion bound. A chain may wrap more than once when B is large; the full-circle case already covers this, so no single-wrap hypothesis is hidden in (1). Noncanonical choices b=b_0+kg are allowed, although they weaken the radius.

For H=0 the actual input support, and therefore the output support, is empty. The looser count C(H+B) remains a valid upper bound. For R=1, Q_q is the identity and B=0.

## Fixed ordinary I_d pairs and the desired transfer

Define the ordinary inversion statistic on the same fixed physical pair set at both checkpoints:

    I_d(z)=sum_{0<=i<j<N, d|(j-i)} 1[z_i>z_j],
    Delta I_d(z)=I_d(z)-I_d(Q_q z).

If two arrays u,v differ only at a set S, an inversion indicator can change only on a pair incident to S. A site belongs to one d-chain of size at most M_d, and hence to at most m_d=M_d-1 such pairs. Thus

    |I_d(u)-I_d(v)| <= |S| m_d.                              (2)

Counting a pair twice only makes the upper bound larger. There is no factor 2 for one checkpoint: each site has at most M_d-1 *total* partners, including both earlier and later positions.

Apply (2) once at entry and once at output. By (1),

    |Delta I_d(y)-Delta I_d(x)|
       <= (|supp(y-x)|+|supp(Q_q y-Q_q x)|) m_d
       <= (C(H)+C(H+B)) m_d.                               (3)

For any externally proved source bound U_src>=|Delta I_d(x)| this gives the capped statement

    |Delta I_d(y)| <= U_src+(C(H)+C(H+B))(ceil(N/d)-1).      (4)

Since C(H)<=2H C_g and C(H+B)<=2(H+B) C_g, it implies precisely

    |Delta I_d(y)|
       <= U_src+2(2H+B) ceil(N/g) ceil(N/d).                (5)

The coefficient 2(2H+B) is the **sum** of the entry width 2H and the output width 2(H+B). It is not a claim that the enlarged output hull has only 2H+B colors.

For completeness, if N=ad+t with 0<=t<d, the total number of fixed pairs is

    P_d=d a(a-1)/2+t a.

Both inversion counts lie in [0,P_d], so |Delta I_d(y)|<=P_d. Accordingly the right side of (4) or (5) can be capped at P_d. If d>=N, then m_d=0 and P_d=0, handling the otherwise loose ceil(N/d)=1 factor exactly. These formulas cover truncated chains and all integer-floor endpoints.

## Optional explicit ordered-source bound

The theorem above uses an abstract U_src and needs only gcd(lambda,g)=1. To reuse the usual source indicator bound with the period dg, one additionally needs gcd(d,g)=1. Under that condition one valid choice is

    U_src=2B ceil(N/g) ceil(N/d)
           +N(4B+1) ceil(N/(dg)).                          (6)

Here is a self-contained proof. Sorting a q-chain transports each token between two chain sites, so its new physical site's old source color and the transported token's color differ by a residue represented by an integer in [-B,B]. If an old physical color is outside E_B, this shift does not cross 0 or g. For a pair of sites with both old colors outside E_B and ordinary old color difference greater than 2B, the transported colors preserve their strict order. The source rank order is lexicographic in color and original token index, so a changed inversion indicator must either touch an old wrap-boundary site in E_B, or have old colors differing by at most 2B. Equal old colors, including possible tie-order changes, are included in the latter condition.

The first class has at most 2B C_g M_d pairs by the same site incidence bound. For the second, for each first endpoint there are at most 4B+1 possible old colors at the second endpoint. Along a physical d-chain a specified color repeats with physical spacing dg, since gcd(lambda d,g)=1, so it occurs at most ceil(N/(dg)) times. Summing over N first endpoints bounds this class by the second term of (6). This overcounts orientation and the diagonal, which is harmless. If 2B>=g, every site is already in E_B and the first term alone dominates all pairs, so (6) remains valid through the full-circle case.

More generally let k=gcd(d,g). The same proof works with period d(g/k) and yields

    U_src=2B C_g M_d+N(4B+1) ceil(N/(d(g/k))).             (7)

The assumption gcd(lambda,g)=1 alone does not justify replacing this period by dg. Formula (5) itself needs no gcd(d,g) condition, because it edits a fixed pair set without a color-frequency count inside a d-chain.

## Improvement and its scope

The generic chain-count propagation bounds input discrepancies by A and output discrepancies by AR, producing an error A(R+1) ceil(N/d). With A<=2H C_g this is 2H(R+1) C_g ceil(N/d). The new boundary count replaces it by 2(2H+b(R-1)) C_g ceil(N/d). In the nondegenerate regime H=Theta(R log R), fixed b, and H+B=o(g), the correction changes from O(R^2 log R C_g ceil(N/d)) to O(R log R C_g ceil(N/d)), a factor of order R. The exact ratio of the two uncapped displayed estimates is H(R+1)/(2H+B), for H>0.

For the rational-anchor parameters with H=O(R log R), fixed b, N=qR, q=Theta(M), and charge length a=Theta(M), multiplying (5) by d/(aN) gives an edit correction

    O(R^2 log R/g + R log R/M).

This improves the older generic correction's leading R-power by one. It follows from ceil bounds C_g<=N/g+1 and ceil(N/d)<=N/d+1 with fixed d. This is a conditional bookkeeping improvement at one target pass; no new bound on H is asserted here.

If H>=ceil(g/2), entry support can already be the entire array. If H+B>=ceil(g/2), the hull supplies no localized output support. The capped formula still holds, but a claimed factor-R improvement needs a genuinely small boundary regime. This note provides no spectral/AL3 certification for any selected word, no sum of full-word costs, and no optimal-complexity conclusion.

## Verification and frozen artifact scope

The companion standard-library verifier `verify_agent_ordered_q_hull_61.py` directly builds complete physical chains and distinct lexicographic source ranks. It exhausts small integer geometries, then separately tests the explicit source bound, and exhausts every boundary-confined permutation on a smaller domain. Seeded larger cases add truncated chains, noncanonical b, inflated R, and all tested d. It independently counts physical inversion pairs, entry/output supports, exact color fibers, full-circle caps, and the P_d floor formula. The audit records the exact tested domains and counter counts.

These finite tests supplement the proof and do not substitute for its infinite quantifiers. They read no project mathematical source and import no old verifier. After the first successful run, this note, verifier, and JSON audit are frozen as an independent set; the accompanying delivery reports their SHA-256 hashes. No older frozen artifact is regenerated or modified.
