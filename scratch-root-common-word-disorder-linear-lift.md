# A shared-word block lift makes internal-disorder excess linear

2026-10-14. Root working alone. Analytic all-k family from388's
independently verified finite input; not Lean-verified. This is an
exact ONE-input/ONE-word simulation, not an independent-stage sum.
No all-H superlinear lower or final complexity answer is claimed.

## General ordered rank-block simulation inside a macroband

Fix a base size h>=1, ordinary input z=(L_0,...,L_(h-1)|R_0,...,
R_(h-1)) using ranks0,...,2h-1, and k>=1. Let H=kh. Construct ONE
input of length2H with k left blocks and k right blocks:

    left block b: 2hb+L_i, at position bh+i,
    right block b: 2hb+R_i, at position H+bh+i,
    b=0,...,k-1, i=0,...,h-1.                         (1)

The input has all ranks0,...,2H-1 exactly once. For ANY fixed full
macroband word pi containing gaps H+d, d=0,...,H-1, in ANY order,
all gates compare left position i to right position j=i+d.

If left block b is earlier than right block c>b, its rank interval
is entirely lower, so the gate is ordered. If b>c, then i>j and
there is no macroband gate between those positions. All actual
successes therefore remain within the SAME block. Shared rank
intervals and occupied positions are preserved through every pass.
This is a pointwise actual induction, not merely a comparison of
initial inversions.

For same-block positions their local diagonal is d<h; d>=h has
no same-block pair and is genuinely inert on the whole input. The
remaining local gates are exactly the base h-macroband matching.
Let pi_<h be the restriction of the GLOBAL word to diagonals<h,
retaining its actual order. Consequently

    W_H(z^(k),pi)=k W_h(z,pi_<h),                     (2)

and the participants' local rank trajectories agree after EVERY
complete pass. The global gaps H+d and local gaps h+d have different
physical lengths, but both complete passes consist of the identified
two-element matching gates. No ordinary longer chain is ignored.

Under a uniform GLOBAL H! diagonal permutation, the restricted order
on h diagonals is uniform among h! orders. Every block uses the SAME
restricted order, so their random costs are perfectly correlated when
the blocks are copies. Linearity of expectation remains valid without
independence. More strongly, the pointwise identity(2) holds for every
global order, which justifies the sum of block fees on ONE actual input.

If the two base rank lists are individually sorted to Sz, the global
halves of(1) sort exactly block by block: earlier blocks already have
lower rank intervals. Thus S(z^(k))=(Sz)^(k). It follows both
pointwise and in expectation that the cost difference also scales by k.

## Applying the actual H7 counterexample

Use388's base h=7,

    z=(8,6,9,10,11,12,13 | 0,1,2,3,4,7,5),
    Sz=(6,8,9,10,11,12,13 | 0,1,2,3,4,5,7).

At H=7k,N=14k, the ONE input z^(k) and its sorted-halves version
have exact expectations under the GLOBAL uniform macroband word:

    mu_H(z^(k))=k*4463/420,
    mu_H(S(z^(k)))=k*85/8,
    mu_H(z^(k))-mu_H(S(z^(k)))=k/840=N/11760.           (3)

This establishes a LINEAR internal-disorder excess for an explicit
infinite family, rather than just a small finite anomaly. No uniformly
bounded or o(N) additive correction can make side-sorting an expected
cost domination theorem for ALL these inputs. It is still entirely
consistent with a general O(H) random-macroband bound or an O(H)
paid compensation gate in389.

For each global order, the difference is k times the base integer
cost difference. The probabilities of those values are unchanged:

    -4k:130/5040, -3k:10/5040, -2k:218/5040, -k:746/5040,
    0:2499/5040, k:1176/5040, 2k:241/5040, 4k:20/5040. (4)

In particular, the blocks do not average their positive/negative
fluctuations away: one shared word synchronizes them. An independence
assumption would give the wrong event law and risks. The expectation
is k/840 nevertheless, by the exact pointwise identity and ALLword
base expectation counts already verified in388, and the SAME-halves
histogram independently counted here. The histogram differs from388's
comparison against the standard half rotation, although both comparator
means are85/8. Equal expectations do not imply equal orderwise laws.

## What the general sorted-half envelope still permits

The input in(3) exceeds its OWN sorted-halves version by a linear
amount. For large H it does NOT establish that it exceeds198's global
sorted-half maximum E_H, whose leading term is2H. Indeed(3)'s leading
move expectation is about1.518H. This distinction is material:
the H7 base itself beats the sorted-half class maximum by1/840, but
the block lift proves a linear SAME-halves correction, not a growing
excess over the full sorted-half envelope at every H.

There is no O(HlogH) lower, no impossibility of a general linear
expectation, and no complete Shellsort worst-case theorem here.
The macroband alone is not a full sorting word. Appending a sorting
suffix adds true fees; the excess in this prefix is paid but does
not by itself prescribe a universal final optimum.

## Compatibility with the signed rank-correction interface

389's four adjacent numeric-rank corrections stay inside each
14-rank block, at global indices14b+6,14b+5,14b+7,14b+6. Inter-block
rank intervals never overlap, so each correction's first-collision
law depends only on the restricted local diagonal order, exactly as
the base case. Applying all4k corrections along ONE input path gives

    sum signed expected corrections=-k/840,

with all original color choices still shared. This precisely matches
(3), without choosing separately worst events per rank block. The
linear negative net confirms that389's desired general O(H) signed
budget, if true, must pay an actual linear term; it cannot be zero
or sublinear by monotone side-sorting.

## Scope for the main and secondary goals

385 already forces universal movement research to actual ORDER/history
because full-support static held-large Inv/span certificates stay<=N.
387 provides all-input fixed-role band structure and O(Nlog²N) WORD
expectation. This family now quantifies the missing disorder term on
one shared time history and prevents a free reduction to198's subclass.
A uniform linear band budget remains open, as does deterministic
all-input word selection and comparison matching.

The probability is over input-independent WORDS on designed inputs,
not uniformly random INPUTS. This does not settle the user's secondary
average TOTAL O(NlogN) question; the full macroband has deterministic
comparison fees H(H+1)/2. All main/secondary scope remains active.

## Independent verification scope

The standalone verifier independently runs complete standard insertion
on base and lifted arrays, checking EVERY checkpoint, participating
block and cross-block no-op condition. It exhausts all5040 base
restricted orders for a nontrivial lift and tests full global orders
at larger k. Since the analytic pointwise simulation proves the
restriction law, no astronomical H! enumeration is claimed. Exact
fractions and the ALLword base histogram give the expectations.
No prior kernel, generator, DP or frozen verifier is imported.

Completed independent audit:ALL5040 relevant base orders on a nontrivial
k=2 lift,107112 versus107100 actual comparative shifts and exact excess
1/420. Ninety-six sampled FULL global orders and160 other-base
simulation cases check the general pointwise lift. There are150056
actual complete-pass/checkpoint identities and226863 successful
same-block pair checks over10432 histories;1024 exact rational
parameter checks supplement the all-k proof. A draft test imported
388's histogram against half rotation; direct replay showed that the
SAME-halves comparator has a different orderwise law, corrected to(4).
The means and all-k linear difference were unchanged. No frozen388
bytes were modified.
