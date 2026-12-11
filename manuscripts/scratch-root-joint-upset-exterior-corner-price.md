# Sharp exterior-corner repricing: a linear-cost pass can create quadratic stock

2026-10-14. Root works alone after section357. This is a uniform actual
joint-stock growth bound plus an all-parameter sharp obstruction to paying
arbitrary joint-upset repricing by moves or comparisons alone. It preserves
the true original source and all complete-pass fees. No Lean/priority claim.
It is NOT a Shellsort complexity lower or a rejection of the balanced word.

## The actual outward corners of one successful exchange

Let J(R,P) be ANY joint interval-inclusion upset with 0<=J<=1, not
necessarily a positive separated-product mixture. Define its inversion
stock Phi_J(x)=sum_inverse J([B,A],[i,j]). For an inverted exchange A>B
at i<j, let

    E_e=#{l<i:x_l>A}+#{l>j:x_l<B}.

These are the two OPPOSING EXTERIOR rank/physical corners of the actual
PRE-exchange state. Then

    Phi_J(after)-Phi_J(before)<=E_e-J([B,A],[i,j])<=E_e<=N-(j-i)-1.

Proof: the same third-key case split as357 applies. Inside/inside pairs
disappear; a single inside coordinate yields a nested rectangle and cannot
increase an upset weight; the aligned exterior corners are unchanged.
For C<B at l>j, the old large rectangle [C,A]x[i,l] contains BOTH new
rectangles [C,A]x[j,l] and [C,B]x[i,l]. Thus the two new weights minus
this old weight and the other old nonnegative weight are at most1. The
corner C>A at l<i is symmetric. Sum only these actual keys and subtract
the deleted exchanged-pair weight. This uses true two-key/third-key
positions, not independently maximizing different corner marginals.

Along ANY actual standard insertion word prefix, therefore,

    Phi_J(Px)-Phi_J(x)<=sum_(actual e in P) E_e.

E_e uses the real successful exchanges, each exactly one insertion shift.
It may be bounded by sum_e(N-q_e-1), but not by an absolute constant per
move or comparison. Positive product mixtures in357 have stronger Monge
cancellation and require no such positive top-up; arbitrary joint upsets
need this separate occupation fee.

## The complete old prefix constrains these corners

Every left-corner key makes an inversion with the smaller endpoint B at
physical lag j-l>q, and every right-corner key makes an inversion with A
at lag l-i>q, where q=j-i. If S is the semigroup of all ALREADY retained
sorted gaps, these corner inversions can only occupy lags outside S.
Complete standard passes preserve the earlier gap orders at COMPLETE
checkpoints, not necessarily after each interior exchange. Consequently,
at the initial checkpoint and the first successful exchange of a later pass,

    E_e<=#{q<L<=j:L notin S}+#{q<L<=N-1-i:L notin S}.

At any later interior exchange let Z_S be the actual number of current
inversions at lags belonging to S. The same bound holds WITH an additional
Z_S on the right. Every exterior corner not accounted for by a hole is
one of these distinct current old-order violations. Z_S is zero at the
two complete boundaries, but can be positive in between. For example the
3-sorted input(3,0,2,4,1), during a complete gap1 pass, becomes
(0,3,2,4,1) after its first exchange. Before the next exchange3>2 at
sites1,2, the exterior lower key1 atsite4 forms a lag3 inversion, despite
the genuine initial gap3 order. A bare old-semigroup hole cap at every
microswap would incorrectly set this corner to zero.

These are boundary-truncated real old-semigroup hole counts, plus actual
temporary violations, not a statement that different witnesses for each
hole are simultaneously realized. Do not drop Z_S from an interior budget.
In particular when all larger lags are ordered (the full descending gap
word), section169's maximum-span ELEMENTARY-exchange invariant preserves
that condition inside the pass: E_e=0 and EVERY joint-upset stock is monotone.
That does not prove small cost: the full descending word still has its
already established quadratic move maximum. For the balanced word, the
aggregate same-source sum E_e or a better Monge-paid replacement still
requires a quantitative bound; the hole cap alone can be too large.

## One genuine complete pass with quadratic joint stock birth

For any k,m>=1 put g=k+m and N=2g. Initialize the ONE permutation

    left first k: a_r=2m+2r+1, 0<=r<k,
    left next m: 0,1,...,m-1,
    right first k: b_r=2m+2r, 0<=r<k,
    right next m: m,m+1,...,2m-1.

The g-pass has chains of length TWO. Exactly the k pairs a_r>b_r
exchange; each is globally adjacent in numerical rank. The remaining m
chains are ordered. Thus the actual standard fees are

    W_g=k, C_g=g=k+m.

No alternative algorithm or periodic density supplies this comparison
count. Each active exchange has exactly m exterior lower keys in its
right tail, and no exterior higher keys on its left. Hence sum_e E_e=km.

For every r<k and t<m, put c_t=m+t and j_t=g+k+t. The output inversion
rectangles are

    small endpoint: R_(r,t)^s=[c_t,b_r], P_(r,t)^s=[r,j_t],
    large endpoint: R_(r,t)^l=[c_t,a_r], P_(r,t)^l=[g+r,j_t].

Define J as the indicator that an inversion rectangle contains at least
ONE of these2km target rectangles. This is a joint upset taking only0/1.
The smaller target for(r,t) can be contained in only ONE old rectangle:
the old(a_r,c_t) at sites r,j_t. Indeed physical containment of the smaller
target needs an old first-k endpoint s<=r, while rank containment needs
s>=r. Tail rank lower containment and tail physical upper containment
likewise force its tail index exactly t. The larger target can be contained
in old(a_s,c_t) for s>=r, but has no parents outside these km old rectangles.
For the larger target, an old
b_s endpoint would require simultaneously s<=r physically and s>r in
rank, impossible. The remaining old pairs have too small a right endpoint.
The same arguments count all actual stocks, giving

    Phi_J(initial)=km, Phi_J(after g)=2km,
    Phi_J(after g)-Phi_J(initial)=km=sum_e E_e.

There are 2km target output inversions with only km possible old joint
parents, a Hall deficit of km. Thus the joint-injective lineage failure
of357 is extensive, not just an isolated four-key artifact.

For k=m, N=4m, one true complete pass has W=N/4 and C=N/2 but
joint stock increases N²/16. No uniform constant bound on joint-upset
stock growth by either W or C is possible, EVEN with globally adjacent
numerical endpoint exchanges and a single actual complete pass. A word
containing this pass as a prefix inherits the same actual growth. This
is an obstruction to a proposed budget interface, not an all-word cost
lower or a claim that a high-fee candidate has been excluded.

For k=1, the sharper gap-dependent universal bound E_e<=N-g-1=m
is attained by the one exchange. Thus its exterior-position coefficient
cannot be decreased uniformly. Actual complete old-prefix constraints
may suppress these corners and must be retained when a candidate-specific
occupation theorem is attempted.

The next required step remains a small uniform budget for genuine
rank/residue occupations or controlled product-Monge repricing on a valid
word. Replacing it by arbitrary joint-upset particle counts introduces
quadratic artificial regeneration that cheap real motion does not pay.
