# Six-mode coupling: all-size symbolic closure, not yet a fee bound

2026-10-27 solo continuation of SC/DJ/SR. Unregistered. The closure
below has a mathematical reduction plus an all-parameter QF_LIA solver
check. It is NOT Lean verified, not independently proof-assistant checked,
and does not prove the arbitrary-suffix sharp cost conjecture.

## SM1. The two families of paired actual threshold states

For a binary LOW mask A holding4/6, let pi(A)=F_2(A). Compare the
actual trajectories of A and its originally repaired reference pi(A)
under the SAME arbitrary complete gap word. At every checkpoint the
pair (X,Y) is in the following proposed invariant family:

H: Y=pi(X). X can have one adjacent hole in either parity chain, both,
or neither. The two parity LOW counts agree with Y.

S: X and Y are both2-sorted, have the same total LOW count, and their
even LOW counts differ by+1or-1.

H has four flag combinations and S has two signs, giving six modes.
The mode labels do NOT specify the whole state: parity counts, hole
positions and the common rank path remain part of the actual history.
In particular a six-state counting argument alone cannot pay the costs.

The initial pair lies in H. Once it enters S, both masks retain2-order
under every complete pass. They have Hamming distance2. Existing binary
Hamming nonexpansiveness and equality of total count imply that they
either remain S or become equal. Thus S cannot regenerate a hole, and
each actual threshold leaves the nontrivial H family at most once.

## SM2. Exact normalization of the remaining one-step question

It remains to check H under an arbitrary g-pass. Gap1 coalesces the
equal-count masks. Gap2 projects X to Y. Even gaps>=4 are already held
by both. Only odd g>=3 requires a calculation.

Use ordered infinite binary tails (LOW to the left, HIGH to the right),
which represent finite ordinary chain sorting exactly upon restriction.
Let a,b be the two LOW boundary counts of Y and epsilon,eta its two
possible source holes. Translating physical coordinates by-2b reduces
the counts to e=a-b and0, preserving parity and the mode condition.

Increasing e by2g adds exactly two LOWs in EACH g-chain. The even-hole
perturbation moves by4g, so its two residue-charge changes stay in the
same g-residues. The odd-hole charges are unchanged. Consequently the
two sorted outputs both translate by2g. This common even translation
preserves the mode condition. The same argument is reversible for
negative shifts. Hence it suffices, with no loss of parameters, to take

    0<=e<2g, g odd>=3, epsilon,eta in{0,1}.         SM2

Write e=2z+p, p in{0,1}. The four LOW runner counts for Y are

    B=(z+p,0,z,0).

For X, if epsilon=1 add(-1,0,+1,0) when p1, or(+1,0,-1,0) when p0.
If eta=1 additionally add(0,+1,0,-1). These are exactly the two possible
adjacent holes, not arbitrary perturbations within Hamming distance4.

## SM3. Four-runner full-sort formula and linear symbolic cases

Use the existing exact cyclic lift formula from
scratch_root_oct24_multichain_fold.py. For runner vector A and odd g,
let r_j=jg mod4, h_j=floor(jg/4), j0..3, and z_j=h_j-A_(r_j).
Sort the four remainders z_j modg as rho_0<=...<=rho_3. Put

    t=sum_j floor(z_j/g), b=floor(t/4), u=t mod4.

Rotate the sorted remainder list by u, adding g to wrapped entries,
then add bg to all entries; call the resulting list L_j. The exact
output LOW count at runner r_j is h_j-L_j. This formula represents the
actual full g-chain sort, including long insertion, not just one matching
layer. It is prior project machinery, not claimed new here.

For g=4h+r, r1or3, and normalized SM2 input, each z_j lies in[-g,g].
Thus its quotient is-1,0,or1, with the remainder given by three linear
branches. The shifts h_j are jh+floor(jr/4). Sorting four numbers needs
five fixed compare-exchange branches; rotation has four possibilities.
All products by the quotient or rotation can be expanded into these
finite branches. There is NO variable-times-variable term, variable
divisor, numerical gap cap, or quantified solver formula.

Let X',Y' be the two symbolic output vectors. Define projection
pi(v)=(ceil(A/2),ceil(B/2),floor(A/2),floor(B/2)) where A=v0+v2,
B=v1+v3. The assertion checked is

    pi(Y')=Y', and either
    pi(X')=Y', or
    pi(X')=X' and |(X'_0+X'_2)-(Y'_0+Y'_2)|=1.      SM3

For each of2gap residues,2e parities, and4hole choices, the script checks
that the assumptions are SAT (preventing a vacuous proof), proves all
range conditions used in the encoding, and then checks the NEGATION of
SM3. All16cases return UNSAT in QF_LIA, with h unbounded. This establishes
one-step H closure by a computer-assisted all-parameter calculation,
subject to the stated solver/encoding trust boundary. Together with SM1
and SM2 it gives the six-mode invariant for all finite lengths and all
common complete gap words.

The implementation is scratch_root_oct27_coupling_presburger.py. Its
encoded sort was independently compared with the existing numerical
four-runner fold in4080cases. These finite comparisons validate encoding
consistency; the unbounded closure claim rests on the linear symbolic
checks and normalization argument, not on those samples.

## SM4. What this pays, and what it does not

For an ordinary rank path there are N+1thresholds. At most N-1 interior
thresholds can undergo a nontrivial H-to-S transition, each at most once;
the exterior masks are already identical. This is a count of threshold
mode changes, NOT a count of ordinary successful exchanges. Costs depend
on how neighboring thresholds fit together and on their actual marker
positions. A threshold can remain in H or S for arbitrarily many passes.

The viable next step is now sharply separated: account for the single
conversion at each threshold jointly with neighboring rank edges, then
use the exact two-sorted fold for the persistent S phase. It remains
unproved that the resulting signed rank-edge fee has DJ's uniform sharp
envelope. The safe compiler is still restricted to the proved adjacent
(2d,d) rule. No new global Shellsort asymptotic bound is asserted.

## Additional independent finite closure evidence

scratch_root_oct27_binary_coupling_modes.py checks every pair in H and S
at each length3..64 against EVERY next legal gap, including pairs not
seen along sampled words. There were134106pairs and6353946one-step
checks, all closed in the six-mode family. This test is stronger than
word sampling but remains finite; it is kept separate from the symbolic
all-size argument above. No registered verifier or frozen file was run.

## SM5. Exact ordinary post-repair reserve, uniform in prefix and suffix

Let x be an ordinary Fix(4,6) permutation and P any fixed common prefix.
Set A=P(x), B=P(F_2x), and Z=F_2(A). Now B and Z are ordinary2-sorted
arrays containing the same original ranks. At each threshold the six-mode
invariant gives equal parity LOW counts in H; in S the even LOW counts
differ by exactly1. Let s_P(x) be the number of thresholds currently in S.

For ANY two2-sorted permutations, their adjacent-NUMERIC-label distance
equals the Kendall distance of their parity rankwords: each rankword is
the parity of the position carrying successive global ranks. An adjacent
unlike-letter exchange swaps adjacent numeric ranks and preserves the
within-parity increasing orders. Matching identical letters in order is
optimal; its exact distance is the area between cumulative even counts.
This is the standard two-list rankword distance, reused here, not a new
general metric theorem. Thus in this coupled instance

    d_rank(Z,B)=sum_threshold |evenLOW_Z-evenLOW_B|
              =s_P(x)<=N-1.                       SM5a

There is no factor for the length of P, the largest gap, or the number
of subsequent passes. Reference equality holds at the exterior thresholds.

The existing307 whole-word W/C1-Lipschitz theorem then gives, for ANY
fixed common suffix R (even if it is nonmonotone or repeated),

    |W_R(Z)-W_R(B)|<=s_P(x),
    |C_R(Z)-C_R(B)|<=s_P(x),
    |TOTAL_R(Z)-TOTAL_R(B)|<=2s_P(x).               SM5b

Scans are identical for the same suffix. This is a positive approximate
commutation statement for the TWO ENDPOINT ARRAYS F_2P(x) and PF_2(x),
with a uniformly linear remaining fee. It does NOT assert that the full
execution costs of the two orders differ by only that amount.

Indeed the exact rearrangement for the costs of P,2,R versus2,P,R is

    Delta W = W_P(x)-W_P(F_2x)+W_2(A)-W_2(x)
              +W_R(Z)-W_R(B),                     SM5c

with the analogous actual comparisons equation; scans of the complete
two words are equal. The last term is paid by SM5b, but the displayed
prefix and actual repair costs remain. Removing or independently
maximizing those terms would discard the original unresolved problem.

The scaled statement applies separately inside actual d-parent chains
when x holds4d,6d and P uses multiples of d. Subsequent R must likewise
stay within those parents until an exact common parent-sorted endpoint,
if one wants to sum intrinsic-rank distances. An arbitrary later gap
mixing different parents cannot inherit that local metric for free.

New scratch_root_oct27_coupled_sorted_reserve.py verifies SM5a against
the independent full pair distance and SM5b against literal suffix costs
on100ordinary original histories through N127,760common-prefix cuts.
The same mathematical argument uses SM's unbounded symbolic closure;
these finite checks do not independently prove that closure. The general
sharp DJ extension and final Shellsort optimum remain unresolved.
