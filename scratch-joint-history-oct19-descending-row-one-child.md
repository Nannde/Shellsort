# A complete actual one-child theorem for two descending rows

2026-10-19 joint-history positive continuation. This closes a genuine
ordinary source class for the live DE10 priority order. No general DE
entry or final worst-case asymptotic improvement is claimed.

Consider two rows of m distinct numeric keys. Each row is strictly
DESCENDING in its column coordinate, and its vertical pairs are ordered:

    L_0>...>L_(m-1),   R_0>...>R_(m-1),   L_i<R_i.

At color a, 1<=a<m, compare exactly (L_i,R_(i+a)), 0<=i<m-a.
Use any fixed selected subset of colors, each once, in any fixed
execution order. These are the actual complete (q+a)-passes on an
array of length2q when initially m=q. There is no masked comparator
or free sorting of a row. Later source and sink windows may have
different origins within those same two fixed physical rows.

## DR1. The current active colors form an interval

For descending rows, existence of an inversion at offset b implies
existence at every larger offset b'<m. Given L_i>R_(i+b), enlarge
the sink index first and decrease the source index as necessary;
the source value can only increase and the sink value can only
decrease. Thus the active offsets are a suffix {b_0,...,m-1}, or
the empty set. Vertical order rules out b_0=0.

All source values weakly DECREASE under every actual bank comparison,
and all sink values weakly INCREASE. Every physical pair which is
ordered at a checkpoint is consequently ordered forever. This
monotonicity concerns the actual fixed source and sink sites, not
the original identities of the numeric keys.

## DR2. A successful pivot has at most one live side

Let a be the next active color, and abbreviate the ORIGINAL values
at the current checkpoint by L,R. After its complete matching,

    L'_i=min(L_i,R_(i+a))       if i<m-a; otherwise L'_i=L_i,
    R'_j=max(R_j,L_(j-a))       if j>=a; otherwise R'_j=R_j.

An inversion at a later offset b<a can only have indices u,v=u+b
satisfying

    u>=m-a,       v<a.                              (DR2)

Indeed if u<m-a then L'_u<=R_(u+a)<=R_v<=R'_v,
because v<u+a. If v>=a then R'_v>=L_(v-a)>=L_u>=L'_u,
because v-a<u. In both cases the purported inversion is impossible.
Thus every left-side inversion is an UNTOUCHED original pair
L_u>R_v inside the common column window [m-a,a).

An inversion at a later offset b>a necessarily has its source in
[0,m-a) and its sink in [a,m). It further forces

    R_l>L_k,       k=(i+b)-a<m-a,       l=i+a>=a,      (DR3)

since L'_i<=R_(i+a) and R'_(i+b)>=L_(i+b-a).

If a left inversion also existed, its indices would obey

    k<m-a<=u<v<a<=l.

The descending original rows would give

    L_k>=L_u>R_v>=R_l,

contradicting DR3. Therefore left-side and right-side inversions
CANNOT coexist. Some pivot gates may have been inert; the proof
uses the actual min/max at every paired site and does not assume
an entire affine diagonal succeeds.

## DR3. The surviving bank belongs to the same class

If the right side is live, retain source window [0,m-a) and sink
window [a,m). Their equal length is m-a. Each updated row is a
pointwise minimum or maximum of two descending sequences, hence
is descending. Their vertical pairs were sorted by the just
executed pivot, so are ordered. The new local offset is b'=b-a.
All possible surviving original colors are strictly greater than a.

If the left side is live, DR2 says to retain the SAME window
[m-a,a) in both rows. Its length is2a-m>0. Neither row changed
there, so both remain descending and their vertical pairs remain
ordered. The local offset is still b. All surviving colors satisfy
b<2a-m<a.

If neither side is live, the bank is finished. In either case every
excluded physical edge is ordered now and, by DR1 monotonicity,
can never become inverted later. This proves the actual invariant
inductively on the whole finite input: one active bank, equal row
lengths, two descending rows, ordered vertical pairs, and no inverted
edge outside that bank. It does not restart the bank with a different
multiset or freely permute its keys.

## DR4. One Cartesian branch pays the entire finite stage

Window origins only TRANSLATE the original offset coordinate.
DR1 gives one active interval of selected original colors. Its next
successful pivot is the earliest executed color in that interval.
DR2--DR3 retain at most one strict child interval on one side of
that pivot. Colors outside the interval are permanently inert.

Let H be the Cartesian height of all originally selected offsets,
in ASC coordinate order, with execution priorities. The entire
actual successful pivot sequence follows one branch of this tree;
restriction to a smaller initial interval only removes/contracts
ancestors. Every matching phase has at most q successful exchanges.
For the actual ordinary array of length N=2q this gives

    #successful phases<=H,       W_stage<=q H.        (DR4)

The live input-independent DE10 order simultaneously gives
H=O(log q/loglog q) in ASC coordinates. Hence EVERY source with
two descending rows and q-held vertical pairs satisfies

    W_stage=O(N log q/loglog q).                     (DR5)

This includes every possible Catalan interleaving of the two numeric
row populations, not only the affine source AS1. It has no bulk or
boundary qualification. The first complete q-pass is an actual
zero-move identity on this class. After this stage the rows need not
both be descending, so DR5 has not been silently reapplied to the next
dyadic stage. An arbitrary DE entry also need not have two descending
rows; that remains a real obligation of the general research.

Fresh independent `scratch_joint_history_oct19_descending_one_child.py`
enumerates ALL Catalan ordinary row-population interleavings through
q=7. It uses all priority permutations through q=5 and seven independent
priorities for every larger entry. At each actual complete pass it
checks the entire success set, the min/max finite-window update, both
row orders, vertical order, and ALL possible future color edges. It
independently checks the original Cartesian height. The 5,031 histories,
26,944 complete passes, 19,695 actual successes, and 11,531 active pivots
all passed; both left (1,683) and right (4,864) children occurred.

## DR6. A shared ambient price for arbitrarily many ordered populations

There is also a genuine direct-sum extension, with no fresh ambient
q budget for every population. Partition the real column interval
[0,q) into arbitrary contiguous intervals I_1,...,I_t in ascending
physical order. On each I_j assume the two actual row restrictions
satisfy DR1's descending-row/vertical-order conditions. Their numeric
populations can have arbitrary sizes and arbitrary internal Catalan
interleavings, but EVERY key in population j is smaller than EVERY
key in population j+1.

A comparison of offset a>0 whose endpoints lie in different populations
is ordered, because its source column is earlier than its sink column.
It never exchanges those keys. All population boundaries are therefore
permanently respected by the actual complete passes; this is a proved
absence of injections, not a deletion of external events. Each interval
runs exactly its own finite DR bank under the SAME selected offsets and
the SAME execution priorities. Colors larger than its real length are
inert, as in DR1's interval restriction.

Applying the same original Cartesian height H to these actual banks
and SUMMING THEIR REAL LENGTHS gives

    W_stage <=H sum_j |I_j| = q H.                  (DR6)

Thus DE10's O(N log q/loglog q) price holds for arbitrarily many
such populations on ONE input, with total ambient q rather than tq.
No population is independently rearranged after the stage. General
interleaved populations can produce cross-population successes;
DR6 does not charge their endpoint injections or claim they can be
discarded. A paid decomposition of that more general history remains
the next research obligation.

## DR7. A simultaneous order with an O(log log q) actual DR price

The polynomial-source-family guarantee in DE10 does not require using
its loose uniform height for the one ASC coordinate order. It can be
strengthened simultaneously, at NO extra pass or support cost.

For d=|B_q|>=1 put

    k=ceil(log_2(8d(d+1))).

Under a uniform random execution permutation, a fixed outward record
count R has E[2^R]<=d+1, by the exact record generating function
product_(j=1)^d(1+1/j)=d+1. A union bound over both sides of every
one of the d sites gives

    P(any ASC site-side has R>=k)
       <=2d(d+1)2^(-k)<=1/4.                       (DR7)

The ASC Cartesian height is at most2k+1 on the complementary event.
DE10's simultaneous bound for its at most4q^2 coordinate orders fails
with probability much less than1/4 at its stated large-q threshold.
Thus a single execution permutation exists satisfying BOTH the old
all-coordinate guarantee and this extra ASC height bound. Requiring
both in the same finite lexicographic selection makes it a genuine
input-independent deterministic order. None of the endpoint caps,
short relations, or scan counts changes.

For this strengthened order, the COMPLETE ordinary DR class and its
arbitrarily many ordered populations satisfy the sharper actual fee

    W_stage<=q(2k+1)=O(N log(d+1))
                       =O(N loglog q).               (DR8)

The same intersection can accommodate polynomially many additional
specified orders in d with O(log d) height by adjusting k's constant.
It cannot do so for an arbitrary unknown order of the input's choice
or all q! coordinate permutations. DR8 therefore remains a proved
positive source-class price, not a generic ordinary bound.
