# Exact uniform-input cost through one marked original key

2026-10-28. Positive whole-history reduction for the active CLASSICAL
STRICTLY DECREASING average-case upgrade. It also applies to arbitrary
fixed words. The rank-threshold/marked-key technique is reused; the result
here gives exact original-uniform weights and actual comparison records
for arbitrary complete insertion words, and links them to the preceding
Bernoulli response representation. No asymptotic optimality is claimed.

## MC1. One genuine original key, three comparison classes

Fix an original physical site v and let its original key be marked. Let
A be the set of other original positions whose keys are smaller. Replace
the initial keys by0 on A,1 at v, and2 elsewhere. Execute the SAME fixed
complete gap word, with strict> comparisons. At every pass boundary,
the unique1 is at exactly the position of the marked original numeric
key; all original smaller keys occupy exactly the0 positions.

Proof: inside each runner, complete insertion produces the sorted list of
its current keys. The marked key's new position is determined solely by
how many smaller keys are in that runner. Sorting and this three-class
projection commute at pass endpoints. Induction preserves the assertion
through the entire word; relative orders inside the0 and2 classes do not
affect it. The three-class trace is used to measure ONE marked key's
contribution, not mistaken for the full numeric comparison count.

At entry to a gap g let I be the marker position, r=I mod g and
L_r the number of0 entries on that runner. Then the exact update is

    I_next = r+g L_r.                                  (MC1)

The full background is simultaneously runner-sorted, so the next state
is the actual projected state, not a newly sampled binary array.

Equivalently, run two low-indicator trajectories starting from A and
A union{v}. Coordinatewise monotonicity and mass conservation imply
their outputs differ at exactly one physical site, namely I. A g-pass
moves that site by MC1, using the smaller trajectory's actual L_r.
This is the pathwise version of BC4's conditional response vector.

## MC2. Actual moves and key-comparison records

For an entry state define

    f_g(A_current,I)=#{j>I : j=I mod g, j currently has class0},
    r_g(A_current,I)=1_{I>=g and no class0 at I-g,I-2g,...}.

One ordinary g-pass performs exactly its entry runner inversions. Charge
each such pair to its LARGER original key. Then f_g is exactly the marked
key's contribution. Summing f_g over every original marked key gives
the pass's actual successful moves W_g.

The indicator r_g says that this marked insertion key is a nonroot
prefix-minimum record of its ENTRY runner. Standard complete insertion
has the exact comparison identity

    C_g = W_g+(N-g)-R_g,
    R_g=sum_(original marked keys) r_g.                 (MC2)

Each nonroot entry has a final failed key comparison unless it reaches
the runner root. The latter happens exactly for these entry records.
Counting only local roots or using C=W+B would be incorrect.

The marker's NET movement does not equal f_g: larger keys before it may
move it left, while smaller keys after it move it right. MC1 gives its
net movement, whereas f_g retains every entry inversion attributable
to it. Both are needed; cancellation in the net movement is not a refund
of actual successful moves.

## MC3. Exact original-uniform weights; no conditional-law reset

For a uniformly random original permutation, and a fixed original site v,
the probability that its smaller-key set is exactly A is

    pi_N(A)=|A|! (N-1-|A|)! / N!
           =1/[N*binom(N-1,|A|)].                    (MC3)

The marker's rank is forced to |A|. The smaller and larger original
keys can be internally permuted in |A|! and(N-1-|A|)! ways. These weights
sum to1 for each fixed v, and depend only on the ORIGINAL marked state.
They are carried unchanged through its deterministic complete history.

Let f_t(v,A),r_t(v,A) be the actual quantities in MC2 at pass t after
executing the preceding word on this marked original. Then

    E_uniform W(w,X)=sum_v sum_(A subset [N]\{v}) pi_N(A) sum_t f_t(v,A),
    E_uniform C(w,X)=E W+B(w)
                       -sum_v sum_A pi_N(A) sum_t r_t(v,A),
    E_uniform TOTAL=2E W+2B(w)-E R(w,X).               (MC4)

All expectations are of one fixed word on ORIGINAL uniform inputs.
There are no independently optimized intermediate states and no renewed
uniformity assumptions after a pass. The same formula can be averaged
over an independently selected descending word if desired.

In Bernoulli notation, MC3 is the beta integral

    pi_N(A)=integral_0^1 p^|A| (1-p)^(N-1-|A|) dp.

Thus MC4 also equals sum_v integral_0^1 E_(other original bits iid p)
sum_t f_t dp. These are precisely the coupled low/marked trajectories
behind BC4--6. Unlike bounding moves by sqrt(Q), this equality introduces
no Cauchy--Schwarz or Jensen loss and includes the final gap1's REAL work.

## MC4. Consequence for the strictly decreasing candidate

For SA2's constant-k descending band words, B=Theta(N log N).
Consequently the desired mean TOTAL bound would follow from

    (1/N) sum_v sum_A pi_N(A) sum_t f_t(v,A)=O(log N). (MC5)

This is also necessary for an O(N log N) TOTAL bound, since W<=TOTAL.
MC5 is an exact marked-history formulation of the missing average-move
estimate; naming it does not prove it. It can be attacked using MC1's
actual transport rather than a stronger uniform bound on every ranked
input or every checkpoint energy. The upper remains unavailable until
the cumulative marked traffic is bounded for all sizes.

In particular MC1 cannot be replaced by a residue-independent random
walk: I and the actual background count L_(I mod g) are correlated.
The initial mixture over A is explicit; it must be propagated through
the same descending word rather than replaced by new independent sets.

## MC5. Exact evaluator and independent audit

The new pure evaluator `scratch_root_oct28_marked_uniform_cost.py` executes
N*2^(N-1) ternary original states for each candidate word and sums integer
numerators over N!. This replaces factorial original-input enumeration
by exponentially many marked states with polynomial per-state work.
It is an exact finite evaluator, not a polynomial-time synthesizer or
an asymptotic proof. It reports W,C,nonroot records, and scans separately.

Run `python verify_root_oct28_marked_uniform_cost.py`. It independently
executes literal numeric insertion on350270 original permutations for
70 words, including EVERY strictly descending word ending1 through N=7,
nonmonotone/repeated controls, a non-sorting prefix and the empty word.
The mean W/C/record sums agree exactly. Additional trajectories compare
the marked original numeric key, both coupled binary arrays, and MC1
at every actual checkpoint. The JSON contains the resulting check count.

The evaluator also computes the following EXACT original-uniform TOTAL
means, not sample estimates:

| N | Fixed strictly decreasing word | Exact mean TOTAL |
|---|---|---:|
|12|11,7,5,3,1|6906/77|
|12|9,5,3,1|1175521/13860|
|16|15,11,7,5,3,1|3173381/21840|
|16|13,7,3,1|89070389/720720|

At N=16 this uses524288 marked originals per word instead of16! ordinary
permutations. The candidates were specified in advance and are not claimed
optimal even at these finite sizes. The full audit uses1121372 marked
histories. Small finite means and improved evaluation do not establish
the all-N bound MC5. The user's classical descending average upgrade and
the unrestricted worst-case main goal both remain active.
