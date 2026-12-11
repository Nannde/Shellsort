# Paid-prefix information bound for a fixed Shellsort prefix

> Correction: PF7--9 now use bits consistently. The old PF10 and its
> small-suffix asymptotic claim are false and withdrawn. See PF8 for the
> N=32 exact contradiction and PF9 for the independent repair audit.
> This corrects ledger entries 410--411 and supersedes earlier summaries.

2026-10-29. This note gives an all-N prefix/image inequality for the
one-frontier reduction. Let P be any fixed input-independent prefix before
the first gap1, and let F_P be its deterministic complete-insertion map on
S_N. Write I_P=im(F_P), C_P(X), W_P(X), B_P for its actual comparisons,
successful shifts and deterministic scans on a uniform original permutation
X.

## PF1. Transcript injection

Let T_P(X) be the complete binary comparison transcript of the prefix,
including the terminal leaf of each insertion. The pair (F_P(X),T_P(X))
determines X: start from the final prefix array and reverse the successful
swaps recorded by the transcript in reverse chronological order. Failed
comparisons change no state; their positions are determined by the earlier
transcript and fixed loop control. Hence X -> (Y,T) is injective.

Conditioned on Y=y, the surviving transcripts are leaves of a binary
prefix-code tree. Therefore the conditional source-coding inequality gives

    H(X|Y=y) <= E[C_P(X) | Y=y].

Averaging and using H(Y)<=log_2 |I_P| yields the exact all-N bound

    E_X C_P(X)
      >= log_2(N!) - H(Y)
      >= log_2(N!) - log_2 |I_P|.                    (PF1)

Since each prefix pass obeys C<=W+B, the same prefix pays

    E_X W_P(X)
      >= log_2(N!) - log_2 |I_P| - B_P.              (PF2)

The worst-case prefix costs are at least these averages. If the right side
is negative, PF2 is read as the trivial W>=0 statement.


## PF4. Distribution-general form

The transcript injection does not require a uniform input. For any finite input
law X on permutations, let Y=F_P(X). The same reversibility gives

    H(X|Y) <= E[C_P(X)|Y] averaged over Y,

and therefore the stronger distribution-general inequality

    E C_P(X) >= H(X)-H(Y).                            (PF3)

Uniform X has H(X)=log_2(N!), and H(Y)<=log_2|I_P| recovers PF1. Keeping
H(Y), rather than replacing it by log image size or by a uniform image law,
is useful when a paid-prefix construction produces a highly nonuniform
suffix entry. The moves version remains

    E W_P(X) >= H(X)-H(Y)-B_P.                        (PF4)
## PF2. Connection to the constrained-source suffix problem

For the one-frontier word P followed by its descending complement, I_P is
exactly the constrained entry image in which the suffix must operate. PF1
says that a small image cannot be acquired cheaply: the missing information
is paid by actual prefix comparisons, and, up to the deterministic prefix
scan bill, by successful moves. Conversely, if B_P and prefix costs are small,
then |I_P| must be exponentially large, so a suffix lower can seek many
compatible entry states rather than one arbitrary state.

This is a genuine paid-prefix statement; it does not assume that the suffix
can see a uniform distribution on I_P, and it does not exchange max and
expectation. It is weaker than the desired worst-case whole-history bound
when |I_P| is large, but it supplies an all-N quantitative bridge between
prefix acquisition and constrained-source image size.

## PF3. Earlier finite diagnostic: limited scope

The original verify_root_oct29_paid_prefix_information.py checked image-size
inequalities using ordinary double-precision math.log2 and a tolerance of
1e-12. It did NOT check rational logarithm inequalities or use high precision.
Its loop covered 391 prefixes in total (341 at N=6); at smaller N its length
cap was lower than four. It did not test Gibbs normalization, transcript
reversibility, conditional Kraft sums, or the later PF10 claim. Thus its PASS
cannot certify PF7--10. PF9 below describes the independent repair audit.

## PF5. Full split: suffix transcript and moves-plus-scans

Split any fixed sorting word at an arbitrary checkpoint into prefix P and
suffix Q, and let Y=F_P(X). The suffix comparison transcript together with
the final sorted array reconstructs Y by reversing its recorded successful
swaps. Hence its conditional prefix-code entropy gives

    E C_Q(X) >= H(Y).                                  (PF5)

Combining PF4 for the prefix with C_Q<=W_Q+B_Q gives the same-history
whole-word inequality

    E W_P(X)+E W_Q(X)
       >= H(X)-B_P-B_Q = H(X)-B_word.                  (PF6)

Also E C_word>=H(X), recovering the ordinary decision-tree bound but with an
explicit prefix/suffix information split. For uniform original permutations,
PF6 reads E W_word >= log_2(N!)-B_word. Thus any fixed word whose actual
scans are below the information scale must pay the remaining scale in
successful moves on average. PF6 is an all-N paid-history inequality, not a
worst-case superlinear lower and not a substitute for the constrained suffix
source construction.
## PF6. Image-size versus a common large-inversion entry

For any set I of permutations and any fixed identity reference, a Kendall ball
of radius R has size at most binom(N+R,N). Therefore, if

    log_2 |I| > log_2 binom(N+R,N),

then I contains a permutation y with Kendall distance
D_K(y,id)>R. Applying this to I_P=im(F_P) gives a same-entry dichotomy:
for every R, either

    E C_P >= log_2(N!)-log_2 binom(N+R,N),

or there is a P-sorted entry y with D_K(y,id)>R. If the remaining suffix Q
has maximum effective gap G and sorts y, each successful exchange drops the
ordinary inversion count by at most 2G-1, so the latter branch gives

    W_Q(y) >= D_K(y,id)/(2G-1) > R/(2G-1).             (PF6-image)

This is a genuine one-entry constrained-source statement, but the factor
2G-1 can erase the gain when Q retains very large gaps. It is therefore an
interface, not the final all-schedule lower.
## PF7. Corrected entropy-to-inversion bound (bits throughout)

CORRECTION: The original PF7--9 mixed natural-log entropy with bit entropy.
Their constants as written were invalid. All H_2 below are measured in bits.
Use the rational Gibbs law

    pi(y)=2^(-Inv(y))/Z_N,
    Z_N=product_(i=1)^N sum_(r=0)^(i-1) 2^(-r) <= 2^N.

Relative entropy in bits gives exactly

    H_2(Y) <= E Inv(Y)+log_2 Z_N <= E Inv(Y)+N.       (PF7 corrected)

For the actual split w=P followed by Q, prefix transcripts and inversion
transport consequently give

    E C_P+(2G-1)E W_Q >= H_2(X)-log_2 Z_N,
    E W_P+B_P+(2G-1)E W_Q >= H_2(X)-log_2 Z_N.       (PF8--9 corrected)

Here Inv(Y)<=(2G-1)W_Q(Y) holds POINTWISE before taking expectations.
Replacing log_2 Z_N by N weakens each displayed lower and is valid.
No general dominance over the image-cardinality bound is asserted; these
are different bounds with different hypotheses and weights.

The original bit-unit entropy assertion is itself false. At N=4, use
pi(y)=2^(-Inv(y))/(315/64). Then

    H_2(pi)-E_pi Inv=log_2(315/64)>2,

whereas 4 ln(1/(1-e^(-1)))<2. For the last strict inequality, put t=sqrt(e).
The elementary e>8/3>(3+sqrt(5))/2 implies t>(1+sqrt(5))/2, hence
1/(1-e^(-1))<sqrt(e). This supplies a rational-Gibbs counterexample to
the old mixed-base inequality, independently of any Shellsort history.

## PF8. WITHDRAWN: the old small-suffix-gap corollary PF10

From A+bC>=D with A>=0 it does NOT follow that bC>=D.
The old PF10 dropped E W_P from corrected PF9. Low prefix scans do not
bound prefix moves, so the claimed conclusion and its asymptotic example
are withdrawn, rather than retained as a conditional theorem.

Concrete counter even after repairing the bit constant: at N=32 let
P=(2,3), Q=(1). B_P=59. Every output of P is 2- and 3-sorted, so it
holds all distances >=2. Its remaining adjacent inversions are disjoint.
Thus W_Q<=16 on EVERY original input, in particular in uniform expectation.
But the old claimed formula, even with constant 1 instead of c0, would give

    E W_Q >= log_2(32!)-32-59 >16,

because 32!>2^107. Hence correcting entropy units alone does not repair PF10.
As N grows, this same prefix has B_P=2N-5=o(N log N) and suffix G=1,
yet E W_Q<=N/2. It also refutes the claimed omega(N log log N) example.

What actually follows is

    E W_Q >= max(0, [H_2(X)-log_2 Z_N-E C_P]/(2G-1)).

If one separately PROVES E C_P<=U, then it is legitimate to replace
E C_P in the numerator by U. Alternatively a proved E W_P<=V yields
numerator H_2(X)-log_2 Z_N-B_P-V. No such small prefix bound is supplied.
These repairs do not establish a new optimal Shellsort complexity bound.

## PF9. Independent exact repair audit

Run python verify_root_entropy_repair.py. No prior checker is imported.
The audit enumerates ALL gap>=2 prefixes of lengths 0 through 4 at N=2..6:
499 words, 260816 literal histories, and 17380 conditional fiber Kraft sums.
It reconstructs every original permutation from the final prefix array and
comparison bits, checks injectivity within fibers and the prefix-code property,
and checks literal comparison/move/scan identities. Kraft sums use Fractions.

Eight exact enumerated Mahonian partition sums (N=1..8) equal the products
above. Z_4=315/64>4 is checked as a rational number. The suffix counter has
46232 literal histories at N=2..8; its N=32 contradiction is verified via
the exact integer factorial inequality, not by enumerating S_32. The all-N
2/3-sortedness proof supplies the universal tail cap. Saved JSON records PASS.

These finite checks calibrate the proof and the corrections. They are not
an asymptotic Shellsort theorem. The main fixed-word matching goal is open.
