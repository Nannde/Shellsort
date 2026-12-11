# A quadratic-size actual-state interface for arbitrary-suffix condensation

2026-10-27 solo continuation of DJ and SR. Unregistered, not Lean verified.
The general arbitrary-Q extension of DJ is STILL UNPROVED. This note
gives an exact all-n conditional state reduction and records what the
new exhaustive finite evidence does and does not establish.

## SC1. Exact original threshold states, not an independent binary model

Consider the ordinary entry class Fix(4,6), n>=2. In a physical parity
chain of length l, the retained local distances2and3 imply every local
distance>=2. For a threshold LOW set of size a in that chain, exactly
these masks are possible:

* the initial segment of length a;
* if1<=a<l, that segment with local position a-1 replaced by a.

Proof: a HIGH position before a LOW one can be separated by only one
site. If present, that inversion forces every preceding site LOW and
every following site HIGH. Conversely both listed masks hold all the
required orders. Thus a nonempty chain has exactly2l masks, including
the empty and full masks once each.

Combine the two parity-chain masks. The allowed original threshold
sets are exactly the ideals of the true4/6 position-order constraints,
with

    V_n=4 floor(n/2)ceil(n/2)=n^2-(n mod2)

states. Add a rank edge S->S union{p} whenever both sets are allowed.
There are at most4outgoing edges. The exact edge count is

    E_n=3[n^2-(n mod2)]-4n.

Indeed each length-l one-chain state graph has3l-2 edges; the full graph
is their Cartesian product. A maximal empty-to-full path specifies the
positions of successive ORIGINAL numeric ranks, and is in bijection
with an ordinary Fix(4,6) permutation. This preserves all rank-threshold
compatibility rather than selecting a favorable mask independently.

## SC2. Exact signed word costs on these original rank edges

For a fixed complete word w, let F_w(S) be the actual binary LOW-set
image after its prefix. Complete chain sorting commutes with thresholding.
For neighboring original states S,S+p, the two current sets differ at
one physical position r. During the next gap g, the fee attributed to
this numerical rank is

    moves: number of LOW sites to the right of r in its g-chain;
    comparisons: that number plus1 if the chain has a LOW site left of r.

These are the existing whole-word marked-rank formulas. Summing along
ONE maximal original rank path gives exactly the ordinary moves and
comparisons of that input. Apply this to w=Q and w=(2,Q), subtract
their edge weights, and maximize their DIFFERENCE on the shared graph.
The result is the exact max over the SAME original input of

    W_Q(x)-W_(2,Q)(x), and similarly C or TOTAL.

For TOTAL subtract the constant removed scan count n-2 in addition to
the W+C edge difference. Maximizing the two word costs separately is
incorrect and is never done by this method.

The Bellman values satisfy one inequality per allowed rank edge and
yield a maximizing path. These constitute a finite upper certificate
plus an ordinary attaining permutation, independently replayable by
standard insertion. No asymptotic conclusion follows without a uniform
description and bound for these certificates over n and Q.

There are O(n^2) states and edges. The direct implementation uses
O(p n^3) elementary position/count operations for a p-pass word, plus
O(n^3) edge generation, with O(n^2) integer entries (masks have n bits).
It avoids both n! input enumeration and the unrestricted2^n lattice.
No sorting-time complexity claim is made for this analysis algorithm.

## SC3. A uniform two-trajectory constraint survives every common prefix

For any allowed original mask S, compare F_P(S) with F_P(F_2(S)), where
P is an arbitrary common prefix. Initially each parity chain has at most
one adjacent HIGH/LOW defect; binary2-sort changes at most two sites in
each parity chain. Thus their Hamming distance is<=4.

Complete binary g-sorting is Hamming nonexpansive: on each g-chain its
output distance is the absolute difference of LOW counts, at most the
input disagreements. This is a previously proved general property, used
here on the two real threshold trajectories. Therefore, for every P,

    |F_P(S) symmetric_difference F_P(F_2(S))|<=4,

and the distance never increases at a pass. Both masks remain in the
exact4/6 ideal class; the second is also2-sorted throughout. The masks
have the same cardinality. This leaves a bounded number of disagreement
sites PER threshold while retaining their actual positions and shared
rank-edge path. Summing these discrepancies independently over thresholds
would lose precisely the cancellation sought in the conjecture.

## SC4. The tempting stronger per-input comparison is false

Let x=[3,0,4,1,5,6,7,2], a genuine4/6-sorted entry. For Q=(1),
deleting the leading2-pass changes W,C,scans by(0,-6,-6). For Q=(3,1),
it changes them by(2,-3,-6). Thus interposing a real3-pass can INCREASE
the same input's deletion penalty, even though both are below DJ's
global n8 maxima. One cannot prove the conjectured global sharp envelope
by asserting that direct1 is the worst suffix on EACH fixed input.

Nor is cost/order commutativity available: at x=[1,2,3,0], F_3F_2x
differs from F_2F_3x. Their completed parent endpoints agree only after
the true remaining sorter. These boundaries do not refute the proposed
max-over-input extension; they identify invalid candidate inductions.

## Exact finite evidence and the remaining proof obligation

scratch_root_oct27_sparse_conditioned_oracle.py implements SC1--3. Nine
independent crosschecks at n5,8,11 agree with the separate full Boolean
lattice difference oracle. Thirty chosen suffixes through n128 were
optimized over ALL allowed original inputs, with literal attainers and
local Bellman inequalities; the suffix search itself is not exhaustive.
The separate full-lattice tool also checked40chosen words through n20.

The sparse tool additionally checked784384paired-mask checkpoints for
SC3's retained orders and nonincreasing Hamming distance. This supports
the already proved contraction application; it is not a substitute for
the still-missing signed-fee bound across maximal rank paths.

At n12, EVERY legal sorting suffix is covered by1957normalized words:
held even gaps>=4 are inert forever; repeated completed gaps are inert;
the first1 sorts both inputs. Thus only permutations of subsets of
{2,3,5,7,9,11}, followed by1, matter. SC's exhaustive computation gives

    max DeltaW=8, max DeltaC=-3, max DeltaTOTAL=-5,

all equal to DJ's direct-parent sharp formulas. It gives finite full-word
evidence at n12 only, not a theorem for arbitrary n. The original safe
compiler still requires adjacent(2d,d); it was NOT broadened using this
experiment.

Next: derive a uniform coupled-rank-path certificate using SC3's bounded
disagreement geometry and SR's signed fees, or find an actual larger
counterexample. A finite upper certificate for a selected word cannot
replace this quantifier. Main goal remains active and unchanged.
