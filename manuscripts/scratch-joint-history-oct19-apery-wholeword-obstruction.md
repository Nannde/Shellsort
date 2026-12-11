# One Apery input remains expensive through the whole degree word

2026-10-19. Independent continuation of root's same-day single-layer
Apery construction. This note concerns the fixed word which visits
total degree ell in decreasing order and, within a degree, visits
3^ell,2*3^(ell-1),...,2^ell in ANY order, each exactly once. It is not a
lower bound for arbitrary Shellsort words or for the optimal order.
No frozen file or registration is changed.

The single-layer construction does not become cheap after its first
layer. Its exact infinite periodic output has a self-similar recurrence
through every subsequent layer. A finite restriction therefore gives
an ordinary-input Omega(N log^2 N) MOVE lower bound for this whole
degree-word family. This excludes these orderings as an improvement route; the
positive problem still requires another ordering or another word.

## Integer bijections and the initial actual input

Set X_0(m)=m on ALL integers. For k>=1 define the bijection X_k by

    X_k(2n)   =2 X_(k-1)(n),
    X_k(2n+1) =2 X_(k-1)(n)+3^k.                   (AW1)

The even and odd images are disjoint and exhaust the integers, so
this is indeed a bijection. Write H_k=X_k^(-1). Equivalently, with
q=2^k, B=sum_(j<k) epsilon_j 2^j, and

    W_k(B)=sum_(j<k) epsilon_j 2^j 3^(k-j),

we have X_k(tq+B)=tq+W_k(B), for every integer t. In particular all
maps are q-periodic integer lifts. Their residues form permutations.

At physical site i=X_k(tq+B), assign the integer key

    R_k(i)=tq+q-1-B.                               (AW2)

Root's parent-entry statement can also be checked directly by carries.
The relation 2g_j=3g_(j+1), for g_j=2^j3^(k-j), reduces any coefficient
at least2 to a binary digit and a positive carry. A positive carry
never stops before the q position, since its incoming coefficient is
at least3. Thus adding any degree-(k+1) generator strictly increases
the canonical t coordinate. The generators 2q and 3q do so directly.
Since all keys of tile t lie in [tq,tq+q-1], R_k holds every such
parent generator. It consequently holds every higher-degree smooth
gap as well, because each is a positive integer multiple of a parent
generator. This is one actual entry, not independently chosen children.

## The first layer: reverse bits become forward bits

During the degree-k layer, adding g_j to a physical point with digit
epsilon_j=0 changes only that digit to1, within the same tile. This
edge is inverted until that numeric bit has been corrected. If the
digit was1, the same addition starts the positive carry above, hence
reaches a later tile and is ordered throughout this layer.

It follows that the gaps g_0,...,g_(k-1), in ANY order, execute exactly
the same-tile binary-coordinate matchings. Each matching uses every
site of the infinite array, with one success per two sites. The final
gap q is inert. The output is exactly H_k, with fee k/2 per site.
The intermediate outputs still retain the same tile populations.

## Exact compatibility with the NEXT layer

Let T_(k-1) denote the whole next degree layer, in ANY order. Define
D_k=3^k-2^k. The key identity is

    T_(k-1) H_k (i)= H_(k-1)(i-D_k).               (AW3)

Every one of its k passes is a perfect matching on the infinite
array, hence has fee1/2 per site. AW3 concerns actual key values and
actual positions, not just a multiset or an abstract feasible mask.

First consider numerical DESC order. Put g=3^(k-1), its first gap.
For an even physical site i, AW1 gives

    H_k(i)   =2 H_(k-1)(i/2),
    H_k(i+g) =2 H_(k-1)(i/2-g)+1.

The forward map H_(k-1) holds g: adding one of its own generators
either increases a binary digit or produces a positive tile carry.
Its distinct integer values therefore give H_k(i)>H_k(i+g). All even
physical sites are sources. These pairs partition the array, and
the already-held 2g and 3g orders also ensure the matching property.

Track original key labels m, rather than renaming the output. The
first pass changes their physical positions to

    key 2n:   2 X_(k-1)(n)+g,
    key 2n+1: 2 X_(k-1)(n)+2g.                    (AW4)

All remaining gaps of this layer are even. They act separately on
these two parity copies, each of which is a translated, doubled copy
of H_(k-1) with its numeric values also monotonically doubled. After
dividing by2, their word is exactly T_(k-2). Apply the induction
hypothesis in EACH actual parity copy, without resetting either.
The final positions of the two key labels are

    key 2n:   2 X_(k-2)(n)+2 D_(k-1)+g,
    key 2n+1: 2 X_(k-2)(n)+2 D_(k-1)+2g.

Since 2D_(k-1)+g=D_k, these equal X_(k-1)(m)+D_k for both parities,
which proves AW3. The same induction proves that every remaining
pass is a perfect matching. The base k1 is the gap1 matching on H_1,
whose output is H_0(i-1).

There is also a subset invariant which removes the restriction on
within-layer order. Write the gaps of T_(k-1) as
f_j=2^j3^(k-1-j), j0,...,k-1. If S is the subset already executed,
the CURRENT physical position of original key m is exactly

    Y_S(m)=X_k(m)+sum_(j in S)(1-2 bit_j(m)) f_j.   (AW3a)

Every next unused gap is a perfect matching and adds its indicated
summand. Prove this jointly by induction on k. Until or after f_0
is executed, the two numeric parity classes have positions of the
form 2 Z_T(n)+constant, where Z_T is the common position map obtained
from X_(k-1) by the subset T={j-1:j in S,j>=1}. Therefore any gap
f_j with j>=1 acts independently on the two translated parity copies
and satisfies the lower-dimensional induction hypothesis.

It remains to allow f_0=g to be executed late. Immediately before
it, the two copies have positions 2Z_T(n) and 2Z_T(n)+3^k. Their
common key map G=Z_T^(-1) is H_(k-1) after actual complete gap passes.
Initially H_(k-1) holds g=3^(k-1), and every complete gap sort retains
this held order. Hence G(z)>G(z-g) for all integers z. At physical
site 2z, the current keys at 2z and 2z+g are consequently
2G(z) and 2G(z-g)+1, an inverted pair. Thus f_0 also remains the
perfect matching of all even sites to their right odd sites. It
adds +(g) to positions of even original keys and -(g) to odd keys,
exactly the j0 summand in AW3a. The two resulting constants are g
and 2g as in AW4, so subsequent even gaps still use the same two
translated copies. This proves AW3a for EVERY order and subset.

At S={0,...,k-1}, AW3a gives X_(k-1)(m)+D_k directly. Thus the
outputs as well as the fees are independent of within-layer order
on THIS actual input. Randomizing the order within a degree does
not evade this example. No claim of commutativity on arbitrary
inputs is made.

Translations of the input coordinate commute with every complete
gap pass. AW3 therefore iterates through the ENTIRE lower-degree
word on the one initial R_k. There is no later independent maximum.
The exact total periodic fee per site is

    k/2 + sum_(j=1)^k j/2 = k(k+3)/4.             (AW5)

## Ordinary finite arrays, with all pass work retained

Take N=100*3^k, restrict R_k to the physical interval [0,N), and
replace its distinct integer keys by their global ranks in that ONE
finite input. This order isomorphism preserves every comparator and
every complete pass. All higher-degree passes are inert by AW2.

The sum of the gaps in ALL layers0,...,k is

    S_k=(3^(k+2)-2^(k+3)+1)/2 < (9/2)3^k.        (AW6)

A complete matching pass has dependency radius its gap. Therefore
throughout the whole finite word, every site at distance at least
S_k from both endpoints agrees with the corresponding infinite
history. At each of the k(k+3)/2 active passes, source sites form a
periodic set of density1/2 with period dividing q=2^k. The common
bulk has length N-2S_k; it contains at least
(N-2S_k-q)/2>N/4 such sources. Their comparators and outputs are
genuine finite-array operations. Thus the full ordinary degree word
has at least

    N k(k+3)/8 = Omega(N log^2 N)

successful shifts on this explicit growing family. This includes
all subsequent layers and the sorting endpoint, not a micro prefix.

The independent exact-lift script
`scratch_joint_history_oct19_apery_wholeword.py` checks the actual
integer population and matching prerequisites after each pass. For
k1,...,12 its whole-word fees per site are
1,2.5,4.5,7,10,13.5,17.5,22,27,32.5,38.5,45, exactly AW5. These finite
checks guide and check the recurrence; AW1--AW6 supply the all-size
argument. No numerical observation is used as an upper bound.

The consequence is specific: total-degree DESC, with arbitrary
within-layer permutations, has a coherent, fully inherited
quadratic-logarithmic fee. A positive construction must interrupt
this self-similar parity-copy dynamics by changing the cross-degree
schedule or the executed support, rather than merely reordering or
charging each separate layer more carefully.

## Stronger orbit: ANY parent-respecting interleaving has the same fee

In fact cross-degree interleaving does not help if every gap is
processed only after both parents 2g and 3g are held. Here the word
contains every gap 2^a3^b with a+b<=k, once each, in ANY linear
extension of those parent relations. Gaps of degree>k can also be
included arbitrarily: they are held initially and stay inert.
This includes the full numerical DESC Pratt word. It does not
directly include early unparented gaps or a word using only powers
of2. The MR corollary below removes these schedule restrictions
for the complete MOVE objective when the support stays2,3-smooth.

Track original numeric key m=tq+sum_(a<k) e_a2^a. At EVERY prefix
of a parent-respecting word its physical position has the form

    P(m)=tq+C+sum_(a<k) e_a w_a.                  (AW7)

Initially C=A=sum_(a<k)2^a3^(k-a) and
w_a=-2^a3^(k-a). Every w_a always has exact2-adic valuation a.
Consequently the bits e_0,...,e_(a-1) correspond bijectively to
physical residues modulo2^a. After fixing those lower bits, the
upper-position map is again a bijection of the integers. These
facts hold for negative and positive w_a alike by successive
reduction modulo2, then division by2; the tq term finishes the
finite triangular residue calculation.

For a<k, consider the FIRST processed gap in column a. It is
g=2^a3^(k-a), because the 3g parent order forces the column to be
visited from top to bottom. Currently w_a=-g. For each fixed choice
of all other key bits and t, its two keys with e_a=0 and1 lie at
positions p and p-g. The key at the left endpoint is larger by2^a,
so these are true inversions. They partition all sites. Thus this
complete g-pass changes their positions by -g and +g respectively,
and its exact update is

    w_a: -g -> +g,       C -> C-g.                (AW8)

For every LATER gap g=2^a3^b in that column, the preceding 3g-pass
and the absence of another intervening gap in this column give
w_a=3g. Assume AW7 inductively. Fix the lower a numeric bits,
write m=r+2^a(s+2n), with s=e_a, and divide positions by2^a after
subtracting their fixed common residue offset. They have form

    s=0: 2Z(n),          s=1: 2Z(n)+3^(b+1),

for one common bijection Z of the integers. Put d=3^b. A physical
site with s0 at coordinate2Z(n) has, at distance d to its right,
the s1 key indexed by the unique n' satisfying

    Z(n')=Z(n)-d.

The actual input to this pass holds 2g, by the word's parent
condition and retention under intervening complete gap sorts.
On this same lower-bit/parity class, the two positions of n' and
n differ by exactly2g. Therefore their numeric keys are ordered,
so n'<n. In particular 2n>2n'+1: EVERY one of the indicated
physical pairs is genuinely inverted. They partition the whole
array. This is a true complete matching pass, not a selected
micro gate history. Its key-position update is

    e_a=0: +g,  e_a=1: -g,
    w_a: 3g -> g,         C -> C+g.               (AW9)

No other w coefficient changes. This proves AW7 inductively at
every prefix and shows that all these operations commute on THIS
actual input. The top pure2 gap q is always inert, since
P(m+q)=P(m)+q. There are k(k+3)/2 other gaps in the triangle, and
EVERY one is a perfect matching of the infinite array, with fee
1/2 per site, independently of the parent-respecting interleaving.
At the end w_a=2^a for all a, so the actual output is a translation
of the sorted identity; population is conserved throughout.

The sum of all executed gaps and the source-period bound q are
independent of their ordering. The SAME finite restriction and
dependency-radius argument AW6 therefore give Omega(N log^2 N)
ordinary successful shifts for EVERY such interleaving, with one
and the same initial R_k for each k. The numerical DESC Pratt word
also includes some higher-degree gaps below N, but all of them
are inert by AW2 and can be deleted without changing the history.

The exact-lift probe additionally checked 40 independently sampled
parent-respecting orders for each k2,...,9, all with the same fee
and output, before AW7--AW9 were derived. The proof above, rather
than those checks, supplies the arbitrary-size conclusion.

## AW10. MR strengthens this to EVERY smooth-only legal sorting word

Root's pointwise all-word matching reduction in
`scratch-root-oct19-all-word-matching-move-reduction.md` now removes
the matching-entry and gap-completion restrictions for MOVES.
Let w be ANY fixed universally sorting word whose gaps are all
2,3-smooth. It may be nonmonotone, repeated, or execute a gap long
before its matching parents. A sorting word must contain1. Remove
its suffix after the first1, which has zero moves on every input.

Immediately before that final1-pass insert every missing smooth
gap below the actual array length, in any fixed order. Together
with the final1 this is a refinement within the one1-runner, so
its total moves are no greater than the direct1-pass on that SAME
entry. The earlier original boundaries and their actual states
are unchanged. Next replace every request g by MR's recursive
acquisition of2g,3g,g, skipping already executed gaps. Every added
gap remains smooth. Each entire block ends in EXACTLY the original
g-sorted state and costs at most the direct g-pass's actual runner
inversions. Thus the resulting word w' obeys pointwise

    W(w',x)<=W(w,x)       for EVERY ordinary input x.    (AW10)

The saturation ensures that w' explicitly executes every smooth
gap below N exactly once, and MR ensures both actual parents are
held before every pass. AW7--AW9 therefore apply to w', on the ONE
same finite R_k source used above, regardless of w's original
order. They give

    W(w,R_k)>=W(w',R_k)>=c N log^2 N.                 (AW11)

This is not an inference that an originally unparented pass was
itself matching. Only its paid, endpoint-identical compiled block
is matching. Since the comparison is in the cheaper direction,
the lower bound transfers back to the original unrestricted word.

The family N_k=100*3^k can also cover all sufficiently large actual
lengths. Given N choose the largest M=N_k<=N, so M>N/3. Put the
ordinary rank-normalized R_k on the first M real sites, followed
by the remaining ranks M,...,N-1 in increasing order. Every cross
comparison is ordered, so all these real tail sites remain inert.
The restriction of any smooth-only sorting word to the first M
sites is still a complete smooth-only sorting word; gaps >=M are
vacuous there. Its cost is at least c M log^2 M, which is
Omega(N log^2 N). No imaginary sites or free initialization are
used in this input construction.

Consequently the smooth-only minimax MOVE order is Theta(Nlog^2N):
Pratt supplies the upper bound, and AW10--AW11 supply the matching
lower bound even for arbitrary smooth-only schedules and repeats.
This says nothing comparable for words with rough gaps. Changing
support is therefore necessary for a genuinely better MOVE order;
unsafe smooth reordering or an alternative smooth-only completion
cannot escape this source. The positive research continues on
rough-gap words and their actual ordinary common-history fee.
