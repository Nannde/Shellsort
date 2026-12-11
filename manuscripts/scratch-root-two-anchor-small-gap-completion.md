# Every small-gap completion of a consecutive-anchor reserve costs Omega(Nk)

2026-10-14. This is a conditional all-suffix lower bound using the existing
consecutive-anchor affine source and the elementary inversion-drop identity.
It is a corollary of registered mechanisms, not a new unrestricted
Shellsort lower theorem. Its purpose is to test whether the nonmatching
potentials of §339 can keep a uniform budget as the anchor arity grows.
No Lean or historical-priority claim is made.

## Uniform theorem over all suffix orders and pass counts

Fix k>=2, N>=2k², and G>=1. Let S=<k,k+1> be the positive additive
semigroup. Consider any fixed finite word Q which sorts every input in
Fix(k) intersect Fix(k+1), and for which every gap q satisfies

    q<=G or q in S.

There is **one explicit original input**, independent of Q, such that

    W_Q >= N(k²-1)/[16(2G-1)].

In particular, if all effective gaps are at most k-1,

    W_Q >= Nk/32.

The result allows arbitrary order, repetitions, and unbounded finite
pass count. It also allows any number of larger increments in S: those
passes remain genuinely inert throughout the same execution. It suffices
that Q sort the stated source; all-input completion on the anchored
domain is a stronger hypothesis. The same lower applies to standard
comparisons because every successful shift requires a key comparison.

## One actual source and its reserve

Let N0=k floor(N/k). On the first N0 sites put the existing distinct raw
keys

    X_i = k floor(i/k) -(k-1)(i modulo k).

Rank-compress that finite block, then append larger increasing keys to
length N. The result x is both k-sorted and(k+1)-sorted; the append does
not create inversions or violate an old order. The known direct pair
count gives

    Inv(x)=N0(k²-1)/6-k(k²-1)(k-2)/24
          >= N(k²-1)/16.

The conservative last inequality holds uniformly for N>=2k². This is
the same source and reserve already proved in the consecutive-gap
congestion note; the present theorem changes the subsequent word from
a single costly insertion to an arbitrary completing word.

## Every successful exchange has bounded payment

For any current distinct-key array, a successful conceptual adjacent
q-chain exchange of ranks A>B at positions i,i+q decreases ordinary
inversions by exactly

    1+2 #{i<j<i+q : B<x_j<A} <= 2q-1.

Complete standard insertion has exactly as many successful shifts as
this adjacent-chain exchange realization and the same completed output.
The ordinary inversion decrease may be much smaller than2q-1, but
cannot exceed it.

All complete passes preserve retained k/(k+1) sortedness. Every gap
q in S is therefore inert before and after any intervening smaller pass.
Consequently every successful exchange in the word has q<=G. If the
word finishes sorting, the entire original Inv(x) must be removed on
this **same** execution. Thus

    Inv(x) = total inversion decrease <= (2G-1) W_Q(x).

Combine this with the reserve to obtain the theorem. For G<=k-1,

    (k²-1)/[16(2k-3)] >= k/32.

No fresh adversary is chosen at different stages, no prefix moves are
omitted, and an arbitrary increase in the number of passes cannot defeat
this transport payment bound. The class restriction on large gaps is
essential: a larger gap outside S may be effective on the source and
can remove more inversions per exchange.

If a prefix contains only gaps in S, the source is fixed by the entire
prefix. The lower consequently applies to that full prefix followed by
Q, with the prefix's comparison scans paid as additional cost.

## Corollary: the dyadic/minus-one backbone alone has a superlinear polynomial lower

Let B_N contain all legal gaps2^j and2^j-1, include1, and execute them
in any fixed completing order, with any repetitions. For N>=32 define

    m = the largest power of2 at most floor(sqrt(N/2))+1,
    k=m-1.

Then k>=3, 2k²<=N, and k>=sqrt(N)/6. Every backbone gap at least k lies
in <k,k+1>. The gaps at the chosen anchor are k and k+1. For a>=1,

    2^a m = 2^a(k+1),
    2^a m-1 = k+(2^a-1)(k+1).

All remaining backbone gaps are below k. Therefore the source fixed at
k/k+1 sees only effective gaps<=k-1, and the uniform theorem gives

    max W_(B_N) >= Nk/32 >= N^(3/2)/192.

This excludes the **backbone alone** as a near-linear polylogarithmic
worst-case construction, even with arbitrary ordering/repetition. It
does not exclude the burst candidate, which adds fixed random cell
increments outside this backbone, nor arbitrary other connectors.
Related restricted-grid adversaries already exist in the project; this
is a direct simpler corollary for the isolated backbone and a precise
statement of why its extra effective connectors matter.

For completeness, the bound k>=sqrt(N)/6 follows from the maximal-power
choice m>(floor(sqrt(N/2))+1)/2>sqrt(N)/(2sqrt2). Since m>=4,
k>=3m/4>3sqrt(N)/(8sqrt2)>sqrt(N)/6. Thus the stated constants hold
for every N>=32, not just powers of two.

## Implication for an all-scale potential

The §339 fixed k=4 certificate pays a constant per element after anchors4,5.
For growing k, no method can give a constant per element **uniformly for
all anchored states** if the subsequent word has only effective gaps<k:
the actual worst cost grows at least linearly in k. This does not say
that every original input of a richer prefix reaches the hard source;
it says that a prefix-independent bound using only these two retained
orders has this unavoidable price.

More generally, to claim cost<=CN L uniformly on that anchored domain,
any cap G on effective gaps must meet

    2G-1 >= (k²-1)/(16 C L).

Thus one must either retain stronger constraints excluding the source,
use effective larger connectors outside S, or budget the arity loss.
This requirement is about actual costs, so a better potential formula
alone cannot eliminate it. For the current burst candidate the important
next question is whether its nonsemigroup connectors dissipate the
reserve early enough on a common whole-word input; deleting those
connectors or resetting to a fresh two-anchor state would lose the
candidate's essential mechanism.

Independent audit:48 explicit finite source/reserve formulas,2115 exact
lower/anchor-scale checks including huge integers,510 same-original
histories with arbitrary order/repeats and inert semigroup passes,
1677100 successful exchanges with exact interval inversion-drop checks,
507 genuinely inert semigroup passes, and15 full dyadic-backbone inputs.
The general proof is the source count plus the analytic exchange identity.
No LP, search optimizer, or registered verifier is imported.
