# Independent audit of423/424 and an exact reversal after completing the sort

2026-10-15. Root alone at the user's explicit request to check the models
behind423 and424. No agents, concrete Lean source or high-school guides.
New result is not Lean-verified. It concerns two explicit fixed full-word
families on one source, not the unrestricted optimum.

## Audit verdict: the local equations survive, their terminal task matters

423 uses q=min(S), a new LEGAL gap g>=q, H>=q and N>=2H. Its Apéry
update is a membership calculation in the infinite extension of actual
retained generators; only distances below N are physical constraints.
Allow infinity for unreachable residues. Removing q/gcd(q,g) copies of
g from a residue-minimizing representation proves the finite min-plus
formula. Unchanged minimum q makes the two first-window bases comparable.
At N=2H every basis pass has chains of length at most two, hence its
comparison cost N-e is exactly input-independent. This proves the
local difference C_g(x)-D_gV without an assumption on output uniformity,
the number of moves, or independence between ranks. g<q needs rebasing;
N>2H does not permit replacing basis comparisons by scans.

424's source is an ordinary q-sorted permutation, with q>=2t and N=2tq.
The lag/wrap and record arguments give the stated actual moves and
comparisons. Its common reverse-chain original pays the q-prefix and
returns exactly that entry. The two words being compared stop once the
large band is ordered; they do NOT finish sorting. Their outputs need
not agree. No defect was found in those local formulas under those
hypotheses. The independent verifier checks both arithmetic membership
and numeric costs using methods different from the registered verifiers.

The model boundary is consequential: a worse band-closing prefix can
produce a much cheaper sorting suffix. The following all-size calculation
proves that this happens on the very source used in424. Thus424 cannot
justify abandoning q+1 acquisition in a whole-word construction. Its
source-specific local obstruction remains valid, but is NOT a monotone
measure of progress toward complete sorting.

The correction in423 of422's omitted acquisition excess remains necessary;
the invalid old total upper is not reinstated by this audit.

## Two fixed complete sorting words on one paid original input

Take t>=2, q=2t, N=q^2=4t^2 and H=N/2=tq. Start with the same q-major
entry as424,

    x_(kq+r)=q(q-1-r)+k,       0<=k,r<q.

Let z be obtained by reversing x along EACH physical q-chain. Executing
q on z returns x with W=C=q binom(q,2). Define basis words in increasing
offset order (the order is now specified, since outputs matter):

    B=(H+1,H+2,...,H+q-1),
    B'=(H+t+1,H+t+2,...,H+q-1).

Both of the following are ordinary input-independent COMPLETE sorting
words on N positions:

    Q_direct  = (q, B, 1),
    Q_acquire = (q, q+1, B', 1).

Gap1 is the same final pass in both. Repetitions if any are legal. The
claims below are actual costs on the common original z; they are not
worst-input upper bounds for these words.

## Exact acquire output: one reflection inside each diagonal chain

Write i=kq+r. The candidate output of the q+1 pass on x is

    y_(kq+r)=qk+q-1-r.

The original slot j=(q-1-r)q+(q-1-k) contains this key. Moreover
j-i=(q-1-r-k)(q+1), so y merely permutes values inside each actual
q+1 chain. Along a q+1 step, y increases by q-1 without a residue wrap,
and by3q-1 across the wrap. Therefore y is sorted on EVERY such chain
and is the exact pass output, not an inferred or independently chosen
poststate.

It is an ordered sequence of q decreasing rank blocks, each of length q.
All its inversions have span<q. Every B' pass (gap>=H>=q) is genuinely
inert, while paying its comparisons. Its remaining ordinary inversions
and final gap1 comparisons are

    I_acquire = q binom(q,2),
    C_1(y) = I_acquire + N-q.

There are q prefix-minimum records, all in the first rank block.

## Exact direct output: a larger residual rank arrangement

The B macro passes couple each left row k<t with the corresponding
right row k+t. Offset a sends residue r to r+a in the same row pair
if r+a<q. Wrapped gates go to a later right row; they are initially
ordered, remain ordered as left values decrease and right values
increase, and hence never exchange. Each row pair therefore runs the
same elementary two-row process with initial relative values

    E_q=(2q-2,2q-4,...,0 | 2q-1,2q-3,...,1).

After offsets1,...,a, the left value at r is
2(q-1-r)-a for r<q-a, and q-1-r otherwise. The right value at r is
2q-1-r for r<a, and2q-1-2r+a otherwise. Before pass a, exactly r<q-a
left slots exceed their target right slots by1 in this relative scale.
Swapping them proves these formulas by induction, including the seam.
At a=q-1 the outputs are decreasing lower and upper rank halves.

Restoring the actual row keys, the output v of B on x is exactly

    v_(kq+r)=t(q-1-r)+k,               0<=k<t;
    v_((t+k)q+r)=H+t(q-1-r)+k,         0<=k<t.

Its two halves have disjoint increasing rank ranges, so no inversion
crosses them. Inside one t-row half, each physical row contributes
binom(q,2) inversions and each ordered pair of rows contributes another
binom(q,2). Consequently

    I_direct = binom(q,2) t(t+1),
    C_1(v) = I_direct + N-q.

Again there are exactly q prefix-minimum records. This is a same-output
comparison of the two actual suffix entries; no separate maxima are
being combined.

## The complete-sort comparison and move differences reverse sign

424's positive local comparison difference is

    delta_prefix = (4t^3+3t^2-13t+6)/6 >0.

The common final gap1 pass contributes difference

    delta_suffix = I_acquire-I_direct
                 =-t^2(2t-1)(t-1).

Adding ALL paid prefix and suffix costs on z therefore gives

    C_Q_acquire(z)-C_Q_direct(z)
      =(t-1)(-12t^3+10t^2+7t-6)/6 <0,

    W_Q_acquire(z)-W_Q_direct(z)
      =-t(t-1)(2t-1)(3t-1)/3 <0.

The sign is strict for every t>=2. The complete comparison difference
has leading term -2t^4=-N^2/8. This reverses the positive Theta(N^(3/2))
prefix difference, on the SAME unbounded input family.

More explicitly, in q=2t notation, total paid costs on z are

    W_direct = q^4/8 + 7q^3/8 - q^2,
    C_direct = q^4/8 + 9q^3/8 - 3q^2/4 - q/2;

    W_acquire = q(q-1)(8q-1)/6,
    C_acquire = 19q^3/12 - 7q^2/8 - 19q/12 + 1.

Thus on this source the first word costs Theta(N^2), and the second
Theta(N^(3/2)), counting both moves and comparisons. This is a
source-specific contrast between two complete word families; it is
NOT an ALL-input O(N^(3/2)) upper for Q_acquire, a lower for all words,
or a new bound on the optimal Shellsort complexity.

For t=2 (N16,q4), z is
(15,11,7,3,14,10,6,2,13,9,5,1,12,8,4,0). The full direct word
(4,9,10,11,1) has(W,C)=(72,90). The acquire word(4,5,11,1) has(62,82).
Before final gap1, comparisons are42 versus46; suffix comparisons are
48 versus36. This literal example makes the model distinction explicit.

## Consequence for continued main research

The correct scope is now stronger than “the suffix might change it”:
the suffix DOES reverse the obstruction on424's own growing witness.
The next potential should retain actual residual inversion/rank traffic
at band boundaries. Semantic closure price V alone discards this state;
charging a generator by C_g-D_gV alone can reject a useful operation.
A joint multi-scale proof must account for the suffix reserve it creates.

For a completion specifically by gap1, the residual scalar is exact:
F(x)=Inv(x)+N-R_1(x), so a prefix's total completed cost is
C_prefix(x)+F(T_prefix x). Other suffixes require their own valid
residual estimates; F is not an automatic bound for arbitrary future
Shellsort words. This returns the main investigation to actual paid
rank/residue transport rather than local support maximization.

Uniform-INPUT expected TOTAL O(NlogN) remains the user's secondary
direction. Neither this source nor the completed-sort contrast has a
proved distributional mass sufficient for an average-case claim.
Both goals remain OPEN/ACTIVE.
