# Poonen 1993 lower-bound scope audit: standard Shellsort, arbitrary increments, and moves

2026-10-10. Independent primary-source audit; main manuscript unchanged.
Source: references/papers/poonen-1993-worst-case-shellsort.pdf.
This is Poonen's 18-page author manuscript dated October 11, 1992. Its
first page identifies the published article as Journal of Algorithms 15(1),
101-124, July 1993, DOI 10.1006/jagm.1993.1032. Page references below are
verified author-manuscript PDF pages/printed footers, not journal page
numbers. Do not silently convert these to 101+page-1.

Extracted text: tmp/pdfs/poonen-1993-extracted-61.txt.
Pages 2-4 and 14-16 were rendered and visually checked. Relevant complete
pages were read, including definitions, proof branches, and the conclusions.

## 1. The universal lower really exists for ordinary Shellsort

**Theorem 4, Section 10, PDF page 16, literal statement:**

> Any Shellsort-type algorithm makes Omega(N(log N/log log N)^2)
> comparisons in the worst case.

The logarithmic denominator is **squared**. In familiar notation this is

    Omega(N log^2 N/(log log N)^2).

It is not a theorem restricted to sorting networks, particular increment
families, monotone sequences, or O(log N) passes.

**Definition, Section 2, PDF page 3.** A Shellsort-type algorithm:

1. sorts by passes, each with an increment h, using compare-exchanges on
   positions i,i+h;
2. makes at least Omega(N) comparisons in every pass with h<N/2;
3. preserves any k-order present at the beginning of the pass.

The paragraph immediately following says the increment sequence need not
be decreasing, need not end in 1 provided sorting is accomplished, may
contain duplicates, and may depend on N. It must, however, be fixed before
looking at the input list. Thus input-adaptive increment choices are not
covered. Adaptive comparisons within a fixed-increment pass are covered.

**Proposition 2, Section 2, PDF page 4:**

> Shellsort and Shaker-sort are Shellsort-type algorithms.

Its proof explicitly says Shellsort needs N-h comparisons in an h-sort,
even just to check h-order, and proves the preservation property. The
paragraph after the proof says the same result holds if h-sort uses a
method other than insertion sort, provided conditions 1 and 2 hold.
Standard complete chain insertion passes are explicitly within the model.

Consequently **worst-case O(N log N) key comparisons for a fixed arbitrary
Shellsort increment sequence is already excluded by this classical theorem**.
This exclusion applies even when the pass count is unrestricted.

## 2. Short schedules have a much stronger classical lower

**Section 10, PDF page 14, immediately before Theorem 3:**

> Let c_2=1/432, and let m be the number of increments less than N/2.

**Theorem 3, PDF page 14, literal statement:**

> If N is sufficiently large, there is a list of length N on which the
> algorithm must perform at least N^(1+c_2/sqrt(m)) compare-exchange
> operations.

The paragraph immediately afterward explains that defining m as the total
number of increments would give a weaker result that still holds. This
statement is again for a Shellsort-type algorithm with arbitrary fixed
increment order, including repeated and nondecreasing schedules.

There are two proof branches, and they must be distinguished.

* PDF page 14: if N^(c_2/sqrt(m))<sqrt(log N), the desired statement
  follows from the information-theoretic comparison lower log(N!). This
  branch proves comparisons/compare-exchange operations, not successful
  swaps.
* PDF pages 15-16: otherwise, the proof constructs a list ordered for
  every scheduled gap at least a cutoff beta_i. By Lemma 1 those large
  gap passes do no exchanges. The list has many ordinary inversions;
  by Proposition 5, each smaller-gap exchange removes fewer than
  2 beta_i inversions. The final display on page 16 explicitly bounds
  the **number of exchanges needed** below by N^(1+c_2/sqrt(m)). These
  are successful exchanges, not unsuccessful comparisons.

For m<=C log N, the second branch's condition holds eventually, since

    log N/sqrt(m) = Omega(sqrt(log N)) >> log log N.

Thus short fixed schedules already have a successful-exchange lower

    N*exp(Omega(sqrt(log N))),

which is omega(N log N). All logarithms in the paper are base 2 unless
stated otherwise (Section 4, PDF page 5); changing bases only changes the
constants in this asymptotic form.

This directly closes the short-schedule N-log-N positive branch. It does
not constitute a new lower bound from this project.

## 3. Exact transfer to standard unit insertion moves

Let W_Q(x) count the sum of chain insertion displacements, equivalently
the input target-chain inversion count on every full pass. Let K_Q(x)
count key comparisons in the standard linear insertion implementation.
If there are p passes, then pointwise

    W_Q(x) <= K_Q(x)
           <= W_Q(x)+sum_j (N-h_j)_+
           <= W_Q(x)+Np.                              (PT1)

Reason: an insertion of displacement d makes d successful predecessor
comparisons and at most one unsuccessful key comparison. There are
(N-h)_+ insertion entries in the pass. Boundary checks are not key
comparisons. The usual shift implementation has the same d unit
chain-displacement count as its adjacent compare-exchange realization.
This statement does not concern binary-search insertion or a different
key-comparison implementation.

A conservative consequence of Theorem 3 is therefore

    max_x W_Q(x) >= N^(1+1/(432 sqrt(p)))-Np.             (PT2)

For p<=C ln N, sufficiently large N gives

    max_x W_Q(x)
      >= N exp(sqrt(ln N)/(432 sqrt(C)))-C N ln N
      = Omega(N exp(sqrt(ln N)/(432 sqrt(C)))).          (PT3)

The base-independent N-power version of Theorem 3 makes the displayed
constant conversion here direct; C is defined against natural log.

The stronger direct interpretation of the construction branch removes
the subtraction Np entirely: its counted successful exchanges are the
unit moves of the adjacent insertion realization, and any full insertion
pass has exactly that many moves. That argument requires only the small
m condition for the branch, not a bound on the total number of large
increments, because those large increment passes do nothing on the
constructed input.

**Distinct ranks.** The proof's constructed lists can have repeated
values. This does not obstruct the project model of permutations. Replace
each initial entry by its lexicographic rank (original value, initial
position). Every initial h-order used by the construction remains strict:
unequal values retain their order, and equal values at increasing physical
positions are ranked increasingly. Every original strict inversion
remains an inversion. Lemma 1 still makes all large-gap passes inert,
and Proposition 5's per-successful-exchange inversion-removal bound still
holds. Applying that inversion argument to the refined permutation gives
the same successful-move lower. No assertion is made that the complete
refined execution equals the execution with ties.

**Important unrestricted-pass boundary.** Theorem 4 does not by itself
prove Omega(N(log N/log log N)^2) successful moves for arbitrary p. Its
large-m branch counts unavoidable comparisons per pass, which can happen
without any successful swaps. For unrestricted p, PT1 has an Np overhead
that may swamp the claimed move lower. The unrestricted-comparison result
and the short-schedule-move result must therefore remain separate.

## 4. Why the stronger single-log-log denominator is a network result

PDF page 2 discusses Cypher's bound

    Omega(N log^2 N/log log N).

The text explicitly restricts it to Shellsort sorting networks based on
monotonically decreasing increments. Its bullet comparison emphasizes
that the full comparison sequence in a network is fixed in advance,
whereas ordinary insertion Shellsort chooses subsequent comparisons from
previous comparison outcomes. The final bullet contrasts Cypher's
single log-log denominator with Poonen's squared denominator.

Therefore this paper does not justify importing
Omega(N log^2 N/log log N) into standard full insertion Shellsort. The
universal ordinary-algorithm statement audited here is Theorem 4's
Omega(N log^2 N/(log log N)^2).

## 5. Other lower statements and their scope

* Introduction, PDF page 2: Pratt's Omega(N^(3/2)) concerns sequences
  within a constant of a geometric sequence with integer ratio. It is
  not an arbitrary-increment universal theorem.
* Proposition 4, Section 4, PDF page 5: full decreasing Pratt increments
  2^a 3^b<N have Theta(N log^2 N) worst- and average-case running time.
  The lower in its proof is the Omega(N) comparison overhead on
  Theta(log^2 N) passes; do not recast it as a successful-move lower.
* Theorem 5, Section 10, PDF pages 16-17: increments h_j=Theta(alpha^j)
  for fixed alpha>1, taken in any order in **Shaker-sort**, require
  Omega(N^2) steps in the worst case. This is not a Shellsort theorem.
* Section 11, PDF page 17: the paper explicitly reports the unrestricted
  Shellsort comparison bracket Omega(N(log N/log log N)^2) versus
  O(N log^2 N), and asks for the actual complexity. It conjectures the
  latter order and explains its techniques seem unable to close the gap.
* The final Section 11 paragraph explicitly says none of these results
  rules out O(N log N) **average-case** Shellsort or Shaker-sort. This
  average-case opening must not be mistaken for a worst-case opening.

For pass-budget calibration, Theorem 2 (Section 4, PDF page 6) gives
an upper N^(1+c_1/sqrt(m)) for some absolute c_1, uniformly for
m<=(log N/log log N)^2 and sufficiently large N. Together with Theorem 3,
this already establishes the N^(1+Theta(1/sqrt(m))) shape in that regime,
with constants unresolved. In particular the O(log N)-pass regime has
optimal worst-case shape N exp(Theta(sqrt(log N))), not N log N.

## 6. Consequences for the project's objective and citation hygiene

For standard comparison/running-time complexity, the worst-case N-log-N
positive branch is closed by Theorem 4 for all fixed schedules. For the
project's full insertion move count under p=O(log N), it is closed by
Theorem 3 plus the verified transfer above, even more strongly.

The unresolved comparison matching question described in this primary
source is the log-log gap

    N log^2 N/(log log N)^2  <= optimal worst complexity
                              <= N log^2 N.

This audit certifies what the 1993 source proves, and the model transfer.
It is not a comprehensive search for post-1993 improvements, so it should
not alone be cited as proof that no later stronger universal lower exists.

Any roadmap claiming the arbitrary fixed-schedule worst-case N-log-N
branch is still open needs correction. Existing semigroup, Green, band
coding, and compatible-history work may still be useful for strengthening
or making constructive the classical lower, or for matching the remaining
comparison bracket. Their finite formulas do not invalidate Poonen's
universal theorem. The unrestricted successful-move optimum remains a
separate objective unless a pass-overhead argument is supplied.
