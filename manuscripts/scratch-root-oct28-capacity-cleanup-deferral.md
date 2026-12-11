# Paid deletion of bounded-capacity nonmatching cleanup passes

Later sharpening: scratch-root-oct28-sharp-hole-occupancy.md proves
sigma_i<=floor((K+1)/2), so the uniform price2K(t-1)N below can be
replaced by2floor((K+1)/2)(t-1)N. It also gives sharp cross-distance
attainers and shows why that price need not be actual deletion cost.

2026-10-28. Constructive extension of the OLD matching deletion theorem
CD/RD/SR from October27. The all-suffix first-collision transport is reused
from section307, not claimed new. The new ingredient bounds cross-child
comparison changes for a NONMATCHING cleanup with universal per-insertion
capacity K. It does not prove an improved asymptotic sorting bound.

## KD1. Exact same-input setup and an occupancy parameter

Let d divide a, t=a/d>=2. Let x be an ACTUAL complete-pass checkpoint
whose genuinely held semigroup S satisfies

    kappa_S(a)=#{r>=1:ra<N, ra notin S}<=K.

OLD HC2--3 says this is exactly a universal K bound on successful shifts
in each a-insertion episode. Do not interpret it as a matching hypothesis
when K>1. Run the actual a-pass, producing y, with costs w,c,s=N-a and
R=w+s-c. The prefix used to obtain S remains part of the baseline bill.

Partition each physical d-parent into its actual a-children. A child has
length m_i. Rank its own keys0,...,m_i-1 in numeric order, and define

    sigma_i=max_(0<=q<=m_i)
       #{positions among the first q child sites whose own rank>=q}.

For each threshold q, this is the number of LOW keys outside their sorted
initial segment, equal to the number of HIGH keys inside it. Sorting
the child changes exactly twice this many binary membership indicators.
This definition makes sense on any input, without semigroup assumptions.

## KD2. Universal capacity gives sigma_i<=K

Consider the quotient semigroup M={r:ra in S}, with every r for ra>=N
included. It has at most K positive holes. If l were a hole with l>=2K,
then among pairs r,l-r for0<=r<=l, both members cannot belong to M.
Counting the pair{0,l} and the midpoint when applicable requires at
least floor(l/2)+1>=K+1 positive holes. Contradiction. Hence every
local child distance at least2K is held whenever it fits.

Threshold every child at any numerical q. Its binary inversions can
therefore have no span>=2K. If an inversion exists, its first1 and last0
are less than2K sites apart, and all inverted endpoints lie in that
interval of at most2K positions. Its binary inversion count is at most
K^2. On the other hand if sigma LOW keys lie outside the sorted initial
segment, the sigma earlier misplaced HIGH keys invert against all of
them, giving at least sigma^2 inversions. Thus sigma<=K at every q,
and

    sigma_i<=min(K,floor(m_i/2)).                    KD1

This is why cross-child price is LINEAR in K. Bounding every success's
numeric span separately by a binary inversion count would unnecessarily
produce a K^2 estimate.

## KD3. Exact internal distance and bounded external changes

Within each d-parent use its own intrinsic numeric ranks. Let D be the
sum of adjacent-NUMERIC-label Kendall distances between x and y. It is
also the count of physical-pair numeric comparisons whose orientations
differ between those two states, summed within parents.

Inside any one a-child, sorting flips exactly its entry inversions.
Their total is the ACTUAL insertion fee w. Let X be the remaining number
of changed comparisons, between different children in the same parent.
Then exactly

    D=w+X, X>=0.                                    KD2

For an upper bound, analytically repair children one at a time. At that
step an outside key z belongs to a different child and is fixed during
this child's repair. Its comparisons with the child keys change on at
most2sigma_i positions: threshold that child's original key set at z,
and use the preceding membership-count identity. Even if another child
was already repaired, this assertion holds for whatever value now
occupies each outside position. For a parent of length m, there are
m-m_i outside positions. Triangle inequality on comparison indicators
therefore bounds the total CROSS-child changes by

    X <= sum_parents sum_children_i 2sigma_i(m-m_i)
      <= 2K(t-1)N.                                  KD3

Each parent has at most t nonempty children and sum_i m_i=m, so
sum_i(m-m_i)<=(t-1)m. No key's global rank span was assumed small.
This argument does NOT identify the analytical child-by-child repair
with the actual baseline execution; it bounds the endpoint distance,
whose internal part is exactly w independently of repair order.

## KD4. Any common parent-preserving suffix, with remaining distance

Let Q be any fixed word consisting of multiples of d. It may be long,
nonmonotone, repeated, or nonmatching on either of the two entries.
Let D_Q be the intrinsic distance of the two actual Q endpoints.
The OLD first-collision transport applied to a shortest adjacent-label
path gives

    |W_Q(x)-W_Q(y)|<=D-D_Q,
    |C_Q(x)-C_Q(y)|<=D-D_Q.

Subtract the actual a-pass costs from the baseline a,Q. For the word
with that pass deleted, define Delta=new minus old. Then

    Delta W <= X-D_Q,
    Delta C <= X-s+R-D_Q,
    Delta scans = -s,
    Delta TOTAL <=2X-2s+R-2D_Q.                     KD4

These are the existing transport ledger, now licensed by KD3 for a
nonmatching capacity-K pass. There is no sum of incompatible inputs:
x,y,Q,D_Q and every recorded fee refer to this same original input.

If Q ends with a real d-pass, it sorts the common multiset of every
parent, so Q(x)=Q(y), D_Q=0. Any arbitrary common suffix AFTER this
endpoint has identical states and costs. Thus this is a genuine fixed
word substitution, with move penalty at most2K(t-1)N and exact saved
scans N-a. It need not improve comparisons or TOTAL; KD4 keeps the
possible increase visible. For K1 it recovers OLD CD, not a new theorem
in that previously proved case.

## KD5. Multiple deletions on ONE paid baseline history

Start from a fixed baseline G and select deletions by inspecting indices
right-to-left, as in OLD RD. At deletion i, the prefix remains precisely
the original baseline prefix, so its semigroup S_i and bound K_i are
genuinely held. The CURRENT retained following module must preserve
d_i-parents until a retained d_i endpoint; choose this certificate using
only the word, never observed keys. Its own earlier deletions do not
invalidate the common completed endpoint.

Every X_i,w_i,c_i,s_i,R_i is measured on ONE original baseline execution.
The true word-to-word differences telescope, yielding

    W_pruned<=W_baseline+sum_i X_i,
    C_pruned<=C_baseline+sum_i(X_i-s_i+R_i),
    B_pruned=B_baseline-sum_i s_i,
    TOTAL_pruned<=TOTAL_baseline+2sum_i X_i-2sum_i s_i+sum_i R_i,
    X_i<=2K_i(a_i/d_i-1)N.                           KD5

The pruned word itself need not retain those original capacity bounds.
They are used only while comparing a deletion with its still-original
prefix. The initial baseline cost remains paid. The bound still cannot
show a subquadratic-log worst cost if there are Theta(log^2N) deletions
with constant O(N) charges and no further cancellation. The goal requires
a genuinely shared estimate or an improved baseline; neither is assumed.

## KD6. Executed independent validation

verify_root_oct28_capacity_cleanup_deferral.py imports no old checker.
Each test first ACTUALLY acquires2a and(2K+1)a, so the quotient semigroup
has at most the K odd holes of<2,2K+1>. It then executes the nonmatching
cleanup and both real suffixes, checking every checkpoint's distance,
literal moves/comparisons/scans, record correction and KD4. It separately
computes each child's threshold occupancy and internal pair changes.

All17970 histories and90090 suffix checkpoints pass, including1888
cleanups with an insertion making more than one move (hence genuinely
outside the old matching case). Tests cover all original permutations
at N3..7, K1,2,3 and240 larger unequal-parent cases through N129 with
ratios2/3, K up to4, mixed nonmonotone modules and repeated gaps. Prefix
costs are retained in the JSON examples; no free initialization is used.

These finite checks validate the extension and accounting, not a new
global asymptotic estimate. Main goal remains ACTIVE/OPEN. The next
construction obligation is controlling the cumulative actual X/refund
budget for a useful family, rather than charging each removed pass
independently or keeping an already-expensive baseline hidden.
