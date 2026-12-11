# A subquadratic all-input macroband order by bit reversal

2026-10-11. Independent note; registered files and shared manuscript
unchanged. This concerns ONLY the macroband gaps H,...,2H-1 on N=2H
positions. It proves an all-input successful-move upper for an explicit
order, disproving a quadratic lower uniform over macroband orders.
It does not upper-bound any completed full-gap sorting word, its lower
gap suffix, or universal Shellsort worst moves.

## 1. The actual macroband network

Write the first half positions as L_i and second half as R_k,
0<=i,k<H. A complete gap H+d pass consists of the disjoint comparators

    (L_i,R_(i+d)), 0<=i<H-d, d=0,...,H-1.

Each chain has at most two vertices, so these are exactly the actual
complete insertion comparisons. Every successful comparison puts the
smaller rank in L and larger rank in R. Consequently every fixed L-slot
value is nonincreasing and every fixed R-slot value nondecreasing.
An edge which is ordered at ANY time remains ordered thereafter.
Actual tokens need not move monotonically: they can alternate between
halves. The proof below does not assume monotone token trajectories.

After all diagonals have appeared, every relation

    L_i<R_k for i<=k                           (BR1)

holds, independently of their order. This follows from persistent
ordering of each processed edge.

For H=2^k define the bit-reversal diagonal order recursively by

    pi_1=(0),
    pi_(2m)=(2*pi_m followed by 2*pi_m+1).       (BR2)

For example pi_8=(0,4,2,6,1,5,3,7). Let F(H) be the maximum number
of actual successful swaps over all permutations of 2H distinct ranks
when executing gaps H+d for d in pi_H.

**Theorem.** For every H=2^k,

    F(H)<=3^k=H^(log_2 3).                      (BR3)

For arbitrary H, restrict the bit-reversal order of the least power
of two M>=H to diagonals d<H. Its maximum cost is at most

    M^(log_2 3)<=3*H^(log_2 3).                 (BR4)

## 2. The first, even-diagonal phase

Put H=2m. The even diagonals 2d connect even-indexed L to even-indexed
R, and odd-indexed L to odd-indexed R. They are precisely two disjoint
m-macroband networks, each in order pi_m. Their total cost is at most
2F(m). At their actual exit state, all their edges are ordered:

    L_(2a)<=R_(2b) for a<=b,
    L_(2a+1)<=R_(2b+1) for a<=b.                (BR5)

These inequalities remain true throughout the subsequent odd phase.
Distinct ranks make all ordered relations strict, but nonstrict
notation is convenient for the interval argument.

## 3. Two cross types cannot have overlapping inversion intervals

The odd diagonal 2d+1 compares two possible types:

    A: L_(2a) with R_(2b+1), b-a=d>=0;
    B: L_(2c+1) with R_(2e), e-c=d+1>=1.

At entrance to the odd phase, represent each INVERTED A-edge by its
closed index interval [a,b], and each inverted B-edge by [c,e].
If two opposite-type intervals overlap, then a<=e and c<=b. BR5
would imply

    L_(2a)<=R_(2e)<L_(2c+1)<=R_(2b+1)<L_(2a),

a contradiction. Thus an inverted A interval and an inverted B interval
NEVER overlap at odd-phase entrance. Since fixed L/R values change
monotonically, an odd-phase successful edge must have been inverted
at that entrance; no initially ordered cross edge can become active.

Take the connected components of the union of these initial inverted
closed intervals, with touching intervals joined. Each component is
one contiguous index domain [u,v] and contains only one type. Different
domains are disjoint, and the sum of their integer domain lengths is
at most m. Every odd-phase successful event lies inside one such
pure-type domain. All other cross comparisons are inert for the entire
phase. Therefore no token participating in successes can pass between
different domains or different types.

## 4. Pack the entire odd-phase cost into ONE smaller network

In an A-domain [u,v] of integer length t=v-u+1, use local slots

    left a-u, right b-u.

The actual comparisons have difference d=b-a, exactly the diagonal
parameter visited by pi_m. This is an ordinary t-macroband network
with the inherited restriction of the same pi_m order.

In a B-domain [u,v] of length t, only left indices c in [u,v-1] and
right indices e in [u+1,v] can be endpoints of an inverted edge.
Use local slots

    left c-u, right e-u-1.

The local difference is e-c-1=d, again precisely the odd-phase diagonal
parameter. It is a (t-1)-macroband network. The unused boundary slots
cannot be involved in any initially inverted B-edge and never move
in the odd phase. Other comparisons in either domain, initially
ordered, remain inert; processing them in the local network changes
nothing. Thus each local component follows exactly the original
actual successful history.

Now pack these local networks into consecutive INDEX intervals of
one m-macroband. Their total index lengths are at most the sum of
domain lengths, hence at most m. Give each packed component its own
consecutive rank interval, in the same order as its index interval,
and relabel the actual values within it by their relative rank. Add
ordered singleton-index components for any unused slots.

All within-component comparisons preserve their original outcomes.
Every macro edge across packed components points from an earlier
index component to a later one and is ordered by the assigned rank
intervals, so it is inert. Translating both left and right indices
within a component preserves its diagonal parameter. Executing pi_m
on this ONE m-macroband input therefore reproduces the SUM of all
actual odd-phase successes. This sum is at most F(m).

This packing is an upper-bound simulation of one actual phase, not
an addition of independently optimized lower witnesses. No component
requires a special local diagonal order: all inherit precisely pi_m.
Together with section 2,

    F(2m)<=2F(m)+F(m)=3F(m).

Since F(1)=1, induction proves BR3.

## 5. Non-power-of-two sizes and scope

For arbitrary H let M be the least power of two at least H. Embed an
H-macroband input in the first H LEFT/RIGHT indices of an M-macroband.
Relabel its 2H ranks to 0,...,2H-1 and give every later index an ordered
pair of larger ranks. All edges touching a later right index are
already ordered; no edge goes from a later left index to an earlier
right index. Thus every added comparator is inert, while diagonals
d<H act exactly as before. This proves BR4 by the actual padded
execution and M<2H unless H itself is a power of two.

The recurrence does not establish O(H log H), and it is not claimed
tight. It does settle one branch of the submodel: arbitrary diagonal
orders cannot all have a quadratic worst cost, because the explicit
bit-reversal order has o(H^2) on EVERY input. Ascending or descending
diagonal orders can still make all H(H+1)/2 comparators successful.
Ordinary recursive median preorder is a different order and must not
be confused with BR2.

The macroband word by itself only establishes BR1; it does not fully
sort the input. Appending lower gaps could have substantial cost.
The upper therefore supplies no full-sort worst-case upper and no
counterexample to a universal super-N-log-N move lower.

## 6. Audit

The verifier executes actual complete macro passes, checks the permanent
slot-order property, forms the initial odd-phase inversion intervals,
constructs the packed smaller network, and checks EXACT equality of
its cost with the original odd-phase cost. It verifies the recurrence
bound on all small inputs and additional fixed-size inputs, and checks
actual padding for non-power sizes. The asymptotic bound follows from
the proved recurrence, not a fitted finite table.
