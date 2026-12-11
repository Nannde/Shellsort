# Multi-runner complete-pass folds and an exact common-word rank-path oracle

2026-10-24. Solo continuation under the user's broader paper-driven direction.
Unregistered. No Lean or external review. This is a constructive research
interface and finite exact computation, not an achieved asymptotic improvement.
Do not stop the long-term task at this note. Registered sections through544
and all their artifacts are unchanged.

The affine sorted-lift operation and core/abacus geometry are classical.
See Gorsky--Mazin--Vazirani, *Affine permutations and rational slope parking
functions*, https://arxiv.org/abs/1403.0303, and Stucky--Thiel--Williams,
*Strange expectations in affine Weyl groups*,
https://alco.centre-mersenne.org/item/10.5802/alco.383.pdf . The older project
already uses these static models and affine-window sorting. No priority is
claimed for affine folds. The purpose here is a direct ALL finite ordinary
q-sorted rank-path computation, including arbitrary non-coprime gap words,
gross insertion shifts and a same-input longest-path optimization.

## MC24.1. A complete binary threshold is a sorted residue lift

Fix a genuinely q-sorted finite array. At a numerical threshold its LOW
positions on runner r are r+qk, 0<=k<a_r. First suppose gcd(q,g)=1. Put

    r_j=jg modq,
    y_j=a_(r_j)-floor(jg/q), j=0,...,q-1.

Let z=-y. The exact output of a COMPLETE g-sort is the unique sorted lift

    z'_0<=...<=z'_(q-1)<=z'_0+g

of the multiset {z_j modg}, with sum z'=sum z. Recover

    a'_(r_j)=-z'_j+floor(jg/q).                         MC24.1

Duplicates in the residue multiset are allowed, including equality of the
two extreme lifts at distance g. Let R_0<=...<=R_(q-1) be representatives
in [0,g). Write

    (sum z-sum R)/g=qc+h, 0<=h<q.

Then the lift is explicitly

    z'=(R_h,...,R_(q-1),R_0+g,...,R_(h-1)+g)+cg.       MC24.2

Proof of the invariant: extend the binary input by ordered LOWs on all
negative positions and HIGHs beyond its finite end. This is a proof device,
not an algorithmic padding. A g-sort agrees with the original finite sort
on its actual array because these exterior ordered constants never move
across its boundary. On the q-runner r its first HIGH is
f_r=r+qa_r. The finite-support difference LOW(i)-LOW(i-q) is -1 exactly
at these q frontiers. Summing this difference in each congruence class
modulo g expresses the histogram of f_r modg as differences of the
regularized LOW counts on the g-runners, plus fixed boundary terms.
These counts are conserved by the complete g-sort. Since
f_(r_j)=q y_j+jg and q is invertible modulo g, the residue multiset of y
modulo g is conserved. Total LOW count conserves sum y. At the output,
g-sortedness is precisely f_(r_(j+1))<=f_(r_j)+g, including the cyclic
wrap. Equivalently y'_0>=...>=y'_(q-1)>=y'_0-g. This is the ordered-lift
condition above. Its residue multiset and sum determine it uniquely:
the ordered representatives can only be cyclically cut and lifted once,
and their sum fixes the cut count and common translation. MC24.2 gives
that lift, also for repeated representatives.

For d=gcd(q,g)>1, split the original array into its ACTUAL d-runners.
For each r<d, apply MC24.1 to

    (a_r,a_(r+d),...,a_(r+q-d)), modulus q/d, gap g/d.

These are independent real chain sorts. No endpoint periodicity or
resampling of a different entry is assumed. This supplies F_g(a) in
O(q logq) arithmetic, independent of the numerical size of g. Actual
finite runner capacities are retained by the output, including vacuous
gaps, because it is the literal finite complete sort.

## MC24.2. Gross ordinary fees on a rank edge

Suppose the next larger numerical key appears on runner r at p=r+qa_r.
For each s, smaller keys on runner s occupy s+qk for 0<=k<a_s. An
initial g-chain inversion assigned to this new key is exactly a k with

    s+qk>p,  s+qk=p modg.

Let d=gcd(q,g). If d does not divide p-s, this runner contributes zero.
Otherwise let G=g/d and choose

    k_0=((p-s)/d)*(q/d)^(-1) modG,
    L=max(0,floor((p-s)/q)+1), U=a_s-1,
    k_first=L+(k_0-L modG).

The exact fee is

    c_g(a,r)=sum_s max(0,1+floor((U-k_first)/G)).        MC24.3

Every complete insertion sort costs exactly its entry chain inversions.
Assigning each such pair to its larger entry key counts each once, so
MC24.3 is gross shifts, not merely the key's endpoint displacement.
When G=1 the modular condition is automatic. It includes multiple
insertion shifts and every external smaller rank on the actual chains.

Taking a threshold commutes with sorting. Thus if a rank edge is
a->a+e_r before a pass, its exact image is

    F_g(a)->F_g(a+e_r)=F_g(a)+e_(r').                  MC24.4

The image difference is one coordinate unit because these are adjacent
thresholds of ONE distinct-key ordinary array. One can equivalently
construct that array for every feasible edge by assigning the LOW ranks
to the specified prefixes and the next rank to p. Following MC24.4
through a common word and adding MC24.3 gives its complete edge action
A_w(a,r), including arbitrary rises, repetitions and non-coprime gaps.

## MC24.3. Exact worst moves without incompatible stage maxima

Let L_r be the original finite q-runner lengths. Ordinary q-sorted inputs
are in bijection with paths from 0 to (L_0,...,L_(q-1)) in the integer box
0<=a_r<=L_r, with one positive coordinate increment per rank. For a
FIXED common word w its exact maximum is the longest-path value

    D(0)=0,
    D(a+e_r)=max(D(a+e_r), D(a)+A_w(a,r)).             MC24.5

The edge action follows the same original edge through ALL passes before
this longest path is chosen. Each complete path gives one ordinary input,
and conversely. This proves both upper and attainment; it is not a
binary maximum summed over independent thresholds or a per-pass maximum.
Backtracking supplies a literal ordinary attaining input, replayed by
ordinary insertion independently of the fold computation.

For q=3 this costs polynomially many finite rank-count states rather than
enumerating N!/(L_0!L_1!L_2!) ordinary arrays. Fixed q is not an all-q
uniform complexity claim. Candidate-word hill climbing remains heuristic:
only each EVALUATED word's finite worst-input fee is exact.

## MC24.4. Executed constructive exploration and its limits

New pure modules:

* scratch_root_oct24_multichain_fold.py: actual folds, rank-edge fees,
  ordinary rank-path bill and fresh literal diagnostics;
* scratch_root_oct24_three_runner_search.py: shared-edge action tables,
  exact box longest paths, witnesses and heuristic word search.

The first fresh run checked32256 finite binary complete passes and975
ordinary whole histories. These include q2..8, non-coprime and vacuous
gaps, rises, repeats, and final gap1. A separate direct exhaustive
enumeration checked126 common-word maxima against64344 literal ordinary
input/word histories (q2..4, small finite lengths). All passed. These
finite checks supplement the all-size derivation; they do not extrapolate
a growing bound.

For genuine 3-sorted entries at N30, the word (26,13,8,4,2,1) has exact
worst moves45, versus49 for (16,8,4,2,1). At N60, a searched
(23,16,8,7,4,2,1) has exact118 versus122 for pure powers of two. The
searches also completed N36,48,72. These are finite upper/attainment
facts, not optimality over words or evidence of a proved linear merger.
No growing-order theorem is claimed and no new section545 is registered.

For q3, retained3 makes each residue class of requested gaps separately
decrease after deleting held no-ops: a later h=g+3k is already held.
Unlike q2 there are two nonzero residue threads, and their interleaving
can rise numerically. The exact box oracle retains that freedom. The
constructive next task is to find a scalable two-thread rule or another
odd-runner rule with a proved growing improvement, then pay its actual
acquisition in a full all-N word. Odd arity is not asserted to bypass
every existing lower bound; only the even-arity binary witness does not
automatically cover it.
