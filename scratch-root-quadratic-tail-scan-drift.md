# Quadratic actual-tail growth at a linear-cost completed nondivisor pass

2026-10-14. Root working alone. Analytic all-t proof, with independent
literal verification; not Lean-verified. This closes the scan-allowance
question posed after §365 in the negative on its stated two-old-gap domain.
It does not exclude a history-sensitive upper for the balanced candidate
or determine the optimum over all gap words.

## Statement

Let t>=1, N=12t, m=6t and q=m-1. There are genuine permutations x,y with

    x,y in Fix(m) intersect Fix(m+1),  y=F_qx,
    W_q(x)=2t, C_q(x)=6t+1,
    T(y)-T(x)=2t²,  T(z)=W_2(z)+W_1(F_2z).            (1)

The four same-source statistics L_A,L_B,C,L0 of §364 are unchanged.
In particular, for every fixed finite c, sufficiently large t violates

    T(F_qx)-T(x) <= c(N-q),
    T(F_qx)-T(x) <= c C_q(x),
    W_q(x)+T(F_qx)-T(x) <= c(N-q).                   (2)

These are statements about TRUE costs on a completed pass and its actual
future sorting tail, not about a loose upper potential, a weighted stock,
unfinished insertion, or different inputs at different checkpoints.

## The explicit finite input

For a=0,...,t-1 concatenate these physical six-tuples:

    first layer:  (a,4t+a,5t+a,t+a,8t+a,2t+a);
    second layer: (3t+a,11t+a,6t+a,7t+a,10t+a,9t+a). (3)

Thus each of the twelve disjoint rank blocks [jt,(j+1)t), j=0,...,11,
occurs once, in increasing a within that block. Denote their group values
by F=(0,4,5,1,8,2) and G=(3,11,6,7,10,9); the actual key is group*t+a.
Both old orders follow from

    F_r<G_r and F_r<G_(r+1 mod6),  r=0,...,5.         (4)

The second inequality with r=5 connects row a to row a+1 in the second
layer; its group inequality is strict, so this carry is satisfied whenever
the finite physical arc exists. At the last row the carried arc lies
outside the array and is not required. Gap N-1 is also inert, since x0=0.

## The complete q pass, including both exceptional length-three chains

Every q chain has length two except residues 0 and 1, which have length
three. Residue0 is

    (0, 3t-1, 11t-1),

and is increasing. Residue1 is

    (4t, 3t, 10t-1),

and has exactly one shift. Its last insertion is inert even after the
first two values exchange. For all other chains, group order shows that
the only inverted pairs start at sites 6a+1 or 6a+4 in the first layer,
with targets m+6a and m+6a+3 respectively. The residue1 shift is precisely
the a=0 case of the first list, not an extra shift.

Consequently the complete pass exchanges, for each a,

    4t+a with 3t+a, and 8t+a with 7t+a.               (5)

There are exactly 2t shifts. Every active insertion makes a new minimum
of its own chain. No other insertion does, so the actual comparison count
using the exact record correction is

    C_q=W_q+(N-q)-records=2t+(6t+1)-2t=6t+1.         (6)

The output has group patterns

    F'=(0,3,5,1,7,2), G'=(4,11,6,8,10,9).           (7)

It again satisfies all inequalities (4), and therefore BOTH checkpoints
are in the original domain of §364, now with k=3t.

## Exact gap-2 cost and invariant layer losses

Within a layer, each physical parity chain has three interleaved rank
groups. At both checkpoints the even pattern is (low,mid,high); the odd
pattern is (high,low,mid). For an increasing-row t-fold pattern their
inversion counts are respectively

    3t(t-1)/2 and (3t²+t)/2.                         (8)

For each pair of groups, when the larger group occurs earlier in the same
physical row it contributes t(t+1)/2 inversions; otherwise t(t-1)/2.
This directly proves (8), including within-row and finite-boundary counts.
Each layer therefore has 3t²-t same-parity inversions.

Across the two layers, even pairs of inverted groups are exactly
F2>G0, F4>G0, and F4>G2, both before and after the pass. Each contributes
t². No first-layer odd group exceeds a second-layer odd group. Thus

    R(x)=R(y)=W2=2(3t²-t)+3t²=9t²-2t,
    C(x)=C(y)=3t².                                  (9)

The maximum reverse-order inversion count per layer is 2*binom(3t,2).
Subtracting its actual 3t²-t gives

    L_A(x)=L_A(y)=L_B(x)=L_B(y)=6t²-2t.             (10)

The even anchor of each layer is smaller than every other even key in its
own layer at both checkpoints. Each contributes 3t-1 to L0, giving

    L0(x)=L0(y)=6t-2.                               (11)

The definition of L0 counts nonanchor later tokens, so neither anchor is
erroneously counted as a self-pair. These calculations also verify the
same-source decomposition R=2k(k-1)-L_A-L_B+C with k=3t.

## The signed terminal cost increases quadratically

After gap2 each parity chain is increasing. In increasing global rank
order, let E/O be its original physical parity counts and delta=E-O.
The new rank's exact contribution to S=Inv(F2z) is (-delta)_+ for an
even key and (delta-1)_+ for an odd key. This counts the already-selected
smaller keys lying to its right in the completed gap-2 output.

Set

    A=t(t-1)/2, B=t(t+1)/2,
    D=t(3t-1)/2, E=t(3t+1)/2.

Each rank block has t consecutive ranks of one parity. The following
table lists that parity and its exact sum of rank credits. It can also
be checked by the formulas sum_(j=0)^(t-1)(-delta-j)_+ for an even block
and sum_(j=0)^(t-1)(delta-j-1)_+ for an odd block.

| rank block j | x parity | x credit | y parity | y credit |
|---:|:---:|---:|:---:|---:|
|0|E|0|E|0|
|1|O|A|O|A|
|2|O|0|O|0|
|3|E|B|O|0|
|4|O|0|E|E|
|5|E|B|E|B|
|6|E|0|E|0|
|7|O|A|E|0|
|8|E|0|O|D|
|9|O|A|O|A|
|10|E|0|E|0|
|11|O|A|O|A|

Here the symbol E in the credit column denotes the defined polynomial,
whereas E in a parity column denotes even. The table includes all twelve
blocks and both terminal endpoints; no rank threshold has been dropped.
Summing,

    S(x)=4A+2B=3t²-t,
    S(y)=3A+B+D+E=5t²-t.                            (12)

Together with (9) this gives

    T(x)=12t²-3t, T(y)=14t²-3t, gain=2t².            (13)

Thus even the SIGNED R/S cancellation does not save a constant scan price
on this two-old-gap domain. The earlier unsigned-distance example was
only a limitation of a proof estimate; (13) is instead genuine positive
growth of the actual suffix cost.

## Compatibility with the sharp §364 certificate

At k=3t, write M=(7k²-3k)/2, D_k=M-T, and
E_k=(3k²+k)/2-(S+C-L0). The formulas above imply

    D_k(x)=(39t²-3t)/2, D_k(y)=(35t²-3t)/2,
    E_k(x)=(15t²+17t-4)/2, E_k(y)=(11t²+17t-4)/2.   (14)

All are nonnegative for t>=1. The layer-loss part L_A+L_B-L0 is unchanged,
and the entire 2t² decrease in tail deficiency occurs in the rank-path
residual E_k. Hence §364 is intact: it bounds each entry path exactly,
but its slack cannot be reused across this transition at constant scan
price. The input has ample initial quadratic reserve; this is not a
claim that a linear initial potential produced quadratic free cost.

## Real full-word fees and limits of the implication

On this SAME original x the legal sorting word

    Q=(m+1,m,q,2,1)

has its first two passes inert. The actual total moves are

    W_Q(x)=2t+T(y)=14t²-t.                           (15)

The initial two passes pay 12t-1 comparisons. The q pass pays 6t+1.
At y, gap2 has one nonroot minimum record and pays 9t²+10t-3 comparisons;
gap1 has no nonroot minimum record because key0 is already at site0,
and pays 5t²+11t-1. Therefore

    C_Q(x)=14t²+39t-4.                               (16)

No comparison cost was replaced with W+(N-q) as an equality.

Equations (1)–(2) reject only this proposed LOCAL drift gate from old
m/m+1 sortedness, even when strengthened by N-1 sortedness and all four
unchanged layer-loss statistics. The natural q-residue translations of
the two old gaps are 1 and 2: bounded-width local compatibility graphs
and short new chains do not themselves guarantee a small signed message
allowance. They may still support exact computation of a large allowance.

The balanced constructor's earlier sampled gaps are not certified inert
on (3). Nor is q=6t-1 necessarily one of its target anchors. This theorem
does not reject that constructor, exclude another potential using its full
old history, prove a universal lower, or settle matching complexity. The
next global step must retain additional old constraints, paid prefix
information, or another residual that measures this quadratic export;
merely adding a constant multiple of per-pass scans to the §364 tail
reserve cannot work on the stated domain.

## Verification

`verify_root_quadratic_tail_scan_drift.py` imports no previous constructor,
laboratory, DP, or verifier. It literally traverses insertion chains by
residue, checks moves/comparisons/records, checks R by within-parity
inversions and S both by actual ordinary inversions and rank credits,
checks all layer statistics and D/E, and executes the complete word.
The completed run passed t=1,...,96: 96 cases, 111744 old-order arcs and
111744 original checkpoint positions, 480 complete-word passes, 4188848
moves and 4374704 key comparisons. The analytic group and credit counts
above prove all-t scope; the finite run is additional independent evidence.
