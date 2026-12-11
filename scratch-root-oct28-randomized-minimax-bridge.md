# The randomized global optimum and the remaining fixed-word gap

2026-10-28. All-size consequence of the proved narrow-band upper and the
previous arbitrary-word atom entropy lower. This is a complete randomized
minimax result, not completion of the requested deterministic minimax goal.
The finite counter below quantifies why pointwise selection cannot simply
remove the remaining word randomness. No priority claim or Lean verification.

## RM1. Three randomized global optimization problems are Theta(N log N)

For J equal to W, C, or TOTAL=W+C+B, define

    R_J(N)=inf_(input-independent distributions mu on legal sorting words)
                  sup_(original ranked input x) E_(w~mu) J(w,x).

All sampled words must individually sort every input by ordinary complete
insertion passes. Let R_J^down be the same infimum restricted to strictly
decreasing gap words. The SN construction supplies, for every N,

    R_W(N)<=R_W^down(N)<=O(N log(N+1)),
    R_C(N)<=R_C^down(N)<=O(N log(N+1)),
    R_TOTAL(N)<=R_TOTAL^down(N)<=O(N log(N+1)).          (RM1)

These are worst-input WORD expectations, not uniform-INPUT means.
Its explicit finite law and generation algorithm are in
`scratch-root-oct28-strict-narrow-average-theorem.md`, SN1--14.

The matching lower uses the SAME input against EVERY possible word.
For H=floor(N/2), put

    A_H=(1,3,...,2H-1,0,2,...,2H-2),

and append the largest singleton if N is odd. The previously proved187
atom theorem states, for every legal sorting word w,

    W(w,A_H)>=H ln(2H)/(2 ln5).                       (RM2)

Because the witness does not depend on w, RM2 survives ANY probability
mixture, without exchanging max and expectation:

    sup_x E_mu W(w,x)>=E_mu W(w,A_H)
                         >=H ln(2H)/(2 ln5).

Since C>=W and TOTAL>=W pointwise, the same lower holds for the other
objectives. Consequently

    R_J(N)=R_J^down(N)=Theta(N log(N+1))
         for J=W,C,TOTAL.                            (RM3)

Equality here denotes equality of asymptotic order, not identical finite
values. For N=1 all costs are0. The constants are uniform for N>=2.
The distribution may depend on N but is fixed independently of the input.

## RM2. Why the lower is a legitimate one-input whole-history bound

For clarity, the essential187 mechanism is recalled rather than replacing
it with an information-theoretic claim about comparison counts.
An atom A_h has physical size2h. For q<=h write h=a q+r,0<=r<q.
Its actual complete q-pass has

    W_q(A_h)=q a(a+1)/2,
    output=(A_r directsum B_(q-r))^a directsum A_r,

where B_s consists of a smallest singleton, A_(s-1) shifted in rank,
and a largest singleton. For q>h the atom is fixed. All direct-sum blocks
have increasing, disjoint rank intervals, so no successful movement ever
crosses their boundaries under ANY gap order. Thus the fragmentation
continues on the SAME original input after every real pass.

Assign each nonsingleton block of physical size m the potential m ln m;
singletons contribute0. An active atom breaks into at most4a+1 nonempty
pieces of total mass2h. Concavity gives

    DeltaPhi<=2h ln(4a+1)
          <=2(a+1)q ln(4a+1)<=4 ln5 W_q(A_h).

The last inequality follows from ln(4a+1)<=a ln5 for integer a>=1.
Initially Phi=2H ln(2H); after sorting it is0. Telescoping proves RM2.
Every universal sorting word contains gap1: a lone reversed adjacent
numeric pair in an otherwise sorted array is fixed by every gap>=2.
Suffix passes and repeated passes cannot remove already paid moves.
This proof charges successful moves only; no scan lower is substituted.

## RM3. The randomized move optimum also has full matching representatives

The existing MR1--3 theorem in
`scratch-root-oct19-all-word-matching-move-reduction.md` transforms every
fixed sorting word into a permutation of ALL gaps1,...,N-1, respecting
2g,3g before g, with pointwise NO MORE successful moves on every input.
The transformation depends only on the word and N. Push the SN word
distribution through this compiler; repeated outputs simply accumulate
their probabilities. It follows that

    inf_(mu on full parent-ready matching words) sup_x E_mu W(w,x)
                      =Theta(N log N).               (RM4)

More precisely, the finite randomized move optimum over that restricted
family EQUALS the unrestricted finite randomized move optimum: one
direction is containment, and the other is pointwise compilation.
The same finite equality holds for deterministic move minimax.

The compiled distributions have exactly N(N-1)/2 scans on every input.
Thus RM4 is solely a move objective reduction; it does NOT preserve the
randomized comparison or TOTAL upper in RM3. Those use the original sparse
strictly decreasing SN words.

## RM4. A strict finite randomization gap under ALL legal words

At N=4 every sorting word may be truncated after its first1. Repeated
gaps are move-inert because their sortedness persists. Therefore the
following five words exhaust all move-relevant possibilities:

    (1), (2,1), (3,1), (2,3,1), (3,2,1).

Let u=(2,3,1),v=(3,2,1). The complete set of actual move-cost pairs
(W(u,x),W(v,x)) over all24 inputs is

    {(0,0),(1,1),(2,2),(2,4),(3,3),(4,2),(5,1)}.

The deterministic optimum is4, attained by v. The half-half mixture of
u and v has worst expected moves3. The common original A_2=(1,3,0,2)
costs at least3 under ALL five reduced words, so no random mixture can
do better. Hence the exact unrestricted finite values are

    D_W(4)=4, R_W(4)=3.                               (RM5)

This is a rational certificate, not reliance on a floating-point LP.
Within the two-word mixture the coefficient p of u must satisfy
4-2p<=3 and2+2p<=3; therefore the optimum p=1/2 is unique.

There is also NO legal sorting word z with

    W(z,x)<=min(W(u,x),W(v,x)) for EVERY x.

Indeed all five possibilities are checked, or use the pointwise matching
reduction to u or v; neither dominates the other. Thus sampling several
cheap-on-different-inputs words and taking their inputwise minimum does
not specify a legal common word. It would permit input-dependent choice.

The obstruction persists on arbitrarily large true arrays in a precisely
limited sense. On N=4k, restrict originals to k consecutive four-key blocks
whose rank ranges are increasing, with arbitrary internal permutations.
Every gap>=4 is inert and every smaller pass acts independently in the
blocks. For this restricted input class, deterministic move minimax is
exactly4k, and randomized move minimax exactly3k. The two words above
still sort EVERY N-key input, but their low cost here is only on the stated
block class. This does not establish a growing randomization gap or a
new full-S_N asymptotic deterministic lower.

## RM5. Exact remaining research distinction

Let D_J(N)=inf_w sup_x J(w,x) be the deterministic objective of the main
task. RM3 settles its input-independent RANDOMIZED relaxation. The main
question is the asymptotic cost of selecting one fixed word rather than
a distribution. The already audited deterministic baselines imply

    Omega(N log N)<=D_W(N)<=O(N log²N),
    Omega(N(log N/loglog N)²)<=D_C(N),D_TOTAL(N)<=O(N log²N).

These are reused baselines, not strengthened here. In particular the
comparison/TOTAL deterministic-to-randomized gap is already known to grow
at least as log N/(loglog N)² and at most as O(log N). Determining its
matching asymptotic size is still part of the main problem. For moves,
RM5 proves a finite strict gap, not a growing asymptotic one.

The positive conclusions are RM3/4, with all sizes, real original inputs
and the correct quantifiers. They do not justify marking the complete
long-term objective achieved. No restart, multiword minimum, or mixture
is silently substituted for the user's deterministic fixed schedule.

## RM6. Independent exact calibration

`verify_root_oct28_randomized_minimax_bridge.py` enumerates all five reduced
N4 words and24 inputs, checks the exact cost vectors and rational mixture,
and verifies1600 literal block additivity cases and640 arbitrary repeated/
nonmonotone atom histories against the separate fragmentation recurrence.
It reports PASS. The all-size RM3 theorem relies on the explicit SN upper
and the entropy proof RM2; small tests do not prove the asymptotic claim.
No frozen existing result or audit was modified.
