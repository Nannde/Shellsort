# Full support: descending reordering has unbounded move loss, with scans paid

This is a corollary combining the OLD Pratt matching construction, MR
full-support completion, and FD's exact descending half-rotation orbit.
It is not a new general lower for Shellsort or a new optimal schedule.
It settles a specific remaining question from the preceding N9 reordering
probe: a uniform constant-factor MOVES bound for reordering is false.
All words below are standard complete-insertion words, fixed before inputs.

## Explicit words for every N>=4

Set k=floor(N/2). First recursively acquire k using the OLD explicit-seen
compiler: acquire2g, acquire3g, then execute g, omitting g>=N and already
seen requests. For even N this is just(k); for odd N it is(2k,k).

Next execute every unseen 2/3-smooth gap in[2,N) in numerical decreasing
order. Next execute every still unseen gap in[2,N), again decreasing.
Finally execute1. Call this word u_N. Let d_N=(N-1,N-2,...,1), which is
exactly the descending reordering of u_N's support. Each gap occurs once
in each word and1 is last, so BOTH have the exact scan bill

    B_N=N(N-1)/2.

Every nonvacuous2g and3g explicitly precedes g in u_N: this is true for
the first acquisition, for the smooth portion, and for each remaining
nonsmooth request because its parents are larger and are either already
smooth or earlier in the descending nonsmooth list. Thus u_N belongs to
the full parent-precedence family A_N of MR3, not just a source-specific
matching class. The same is true of d_N. Both sort all original inputs.

After the smooth portion, orders2 and3 hold on EVERY input, hence every
distance>=2 is held. All following nonsmooth passes are universally inert
but their scans/comparisons are paid. If P_N counts the smooth gaps belowN,
at most P_N+2 passes can have moves. Since every such pass is matching,

    max_x W(u_N,x)<=(P_N+2)floor(N/2)=O(N log^2 N).

This is a reused Pratt-order upper, not an improvement. Its full-support
comparisons/TOTAL are quadratic because of B_N.

## One ordinary input with exact fees

Take x_N to be the half rotation of the first2k keys, followed by the
largest singleton when N is odd:

    x_N=(k,k+1,...,2k-1,0,1,...,k-1 [,2k]).

The optional first2k pass in u_N is inert. Its k-pass sorts this source
in exactly k successful shifts, each terminating at a runner root. The
rest of u_N is consequently inert on this SAME source. Therefore

    W(u_N,x_N)=R(u_N,x_N)=k,
    C(u_N,x_N)=B_N,
    TOTAL(u_N,x_N)=2B_N+k.                         (FR1)

For d_N, the OLD FD half-rotation proof gives min(g,2k-g) moves at
each g<2k and no moves at the optional g=2k. Thus

    W(d_N,x_N)=k^2.                                (FR2)

The larger singleton does not participate in any success. Root records
are also unchanged by appending it. For gaps g>=k on the2k-block, all
2k-g successful insertions reach a runner root. For g<k, FD's active
window has left endpoints k-g,...,k-1. A swapped lower endpoint is a
global chain root exactly when it is less than g, giving max(0,2g-k)
root records. Hence

    R(d_N,x_N)=k(k+1)/2+floor((k-1)^2/4)=ceil(3k^2/4).

Using literal complete insertion's C=B+W-R, this proves

    C(d_N,x_N)=B_N+floor(k^2/4),
    TOTAL(d_N,x_N)=2B_N+k^2+floor(k^2/4).           (FR3)

All identities are for the actual ordinary input, including unequal odd
lengths, terminal failed comparisons and all full-support scans. They do
not sum incompatible maximizers.

## What the result does and does not establish

The pointwise move ratio is EXACTLY k and is unbounded. In addition,
FD's all-input maximum is floor(N^2/4), while u_N has the upper above.
Consequently the ratio of worst moves of d_N to worst moves of u_N is
at least Omega(N/log^2 N). This is a comparison of two explicitly fixed
word families, not a new lower on the optimal arbitrary-word move value.

This disproves constant-factor move domination under descending reordering
even within the full explicit-parent family A_N. It does NOT disprove
constant-factor comparison or TOTAL domination. Indeed for ANY universally
matching word, B<=C<=3B/2 and2B<=TOTAL<=3B. Here B is identical, so BOTH
comparison and TOTAL reordering ratios are at most3/2 on every input.
On x_N specifically, FR1--3 give limiting ratios9/8 and21/16 respectively.
The large move gain is hidden beneath a paid quadratic scan bill.

The unrestricted comparisons/TOTAL optimization cannot be reduced to
these dense words without paying that bill; MR3 remains moves-only.
For the main question this closes the proposed constant-factor move
reordering escape, but does not close the general comparison minimax gap.
No new optimality theorem or registration number is claimed.

## Reproducibility and credited sources

Run python verify_root_full_support_reorder.py. It independently generates
the two words, checks explicit parent precedence and positive closure, then
executes literal insertion with actual W/C/B/root counts and disjoint-swap
checks. It verifies166 full-support source cases, covering both length
parities through N513, and all5904 original permutations at N4..7. The
saved JSON is PASS. These checks calibrate the analytic proof above; they
are not the asymptotic proof or a claim of minimal finite counterexample.

The old sources reused are:
- scratch-agent-full-descending-footrule-exact-61.md (FD1--7);
- scratch-root-oct19-all-word-matching-move-reduction.md (MR1--3);
- scratch-root-oct28-semantic-matching-macro-optimum.md (SM2).
