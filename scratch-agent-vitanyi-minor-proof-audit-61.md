# Independent proof audit of Vitanyi arXiv:1501.06461v4, Theorem 1 dependencies

2026-10-11. Independent primary-source audit; main manuscript unchanged.
Local source: references/papers/vitanyi-2017-average-case-shellsort.pdf,
13-page arXiv:1501.06461v4, dated February 8, 2017. The associated journal
reference is Random Structures & Algorithms 52(2), 354-363, 2018,
DOI 10.1002/rsa.20737. This audit directly checks the local v4 text; it
does not assume the journal typesetting is word-for-word identical.

Extraction: tmp/pdfs/vitanyi-2018-extracted-61.txt. PDF pages 7-10 were
rendered and visually checked, including Definition 1, Claims 2 and 3,
the replacement arithmetic, and the description-length equations.

## 1. Exact claimed scope and cost

PDF page 1 says:

> We present an average-case lower bound on the number of inversions
> for a p-pass Shellsort with increments h_1,...,h_p for every number
> of passes and increment sequences.

It defines n>h_1>...>h_p=1 and straightforward insertion sorting of each
chain. PDF page 5, Section 3, explicitly says it counts data movements
(inversions), which are successful swaps, and gives the result a fortiori
for comparisons.

**Theorem 1, PDF page 5:** the average number of inversions is

    Omega(n sum_(k=1)^p h_(k-1)/h_k),  h_0=n.

Its parenthesis says the proof gives that lower for all permutations
with probability tending to one. Neither this theorem nor the preceding
scope statement restricts p to O(log n), fixed p, divisible increments,
or ratios separated from one. Thus a full strictly descending word of
length n-1 is within its stated scope.

This is different from importing comparison overhead into successful
moves. The asserted theorem itself concerns actual inversions. However,
its proof must be validated before it can serve as an accepted
move-only baseline. The counterexamples below concern that proof's
auxiliary claims, not a demonstrated failure of the theorem's actual
average-move conclusion.

## 2. Minor sequence and a concrete Claim 2(ii) counterexample

Definition 1, PDF pages 6-7, defines the minor coefficients for key i
from its displacement p(i)-i. If the displacement is positive, coefficients
are all nonnegative, satisfy

    sum_k n_(i,k) h_k=p(i)-i,

and minimize sum_k n_(i,k). Negative displacements use all nonpositive
coefficients and minimize their absolute sum. Zero displacement uses
all zero coefficients. Thus this is minimum **same-sign coin count**,
not arbitrary signed paths and not greedy mixed-radix expansion.

Claim 2(ii), PDF page 7, says

    |n_(i,k)|<h_(k-1)/h_k for every i,k.                 (VA1)

Take n>=9, gaps (5,4,1), and displacement 8. The unique two-coin
representation is

    8=4+4,  coefficients (0,2,0).

No one-coin representation exists. Enumerating all unordered two-coin
sums gives 10,9,6,8,5,2, so this representation is the unique minimum.
For k=2, VA1 would require

    2<5/4,

which is false. The displacement is legitimate: put key 1 initially at
position 9, and complete the remaining positions by the other distinct
keys. Its displacement is 8.

The replacement on PDF page 8 is not value-preserving. It adds one
copy of h_(k-1) and removes ceil(h_(k-1)/h_k) copies of h_k. In this
example it replaces 4+4 by 5, changing the displacement by -3. In
general the change equals

    h_(k-1)-ceil(h_(k-1)/h_k)h_k,

which is zero only when the ratio is an integer. The negative case has
the same issue with the sign reversed.

A valid elementary bound for minimum same-sign coin representations is

    |n_(i,k)|<h_(k-1)/gcd(h_(k-1),h_k), k>=2.          (VA2)

Indeed, that many copies of the smaller coin can be replaced by
h_k/gcd copies of the larger coin, preserving value and reducing coin
count. This bound is much weaker in general and its products do not
telescope to n. Divisible adjacent increments make the published
replacement valid for Claim 2(ii), but do not by themselves validate
all the remaining encoding steps.

A greedy expansion also has digits below the published adjacent ratio:
a remainder below h_(k-1) gives its next quotient below h_(k-1)/h_k.
It is generally not minimum coin count. At displacement 8 with gaps
(5,4,1), greedy uses 5+1+1+1 (four coins) while minimum uses 4+4 (two).
Changing the Definition 1 representation to greedy therefore requires
re-proving its cost comparison, rather than silently using minimality.

## 3. Claim 3 is independently impossible on full descending words

This counterexample does not rely on Claim 2(ii) failing.
Take the legal family

    h=(n-1,n-2,...,1), p=n-1.

For every key i, its displacement magnitude is in [0,n-1]. Every nonzero
magnitude is itself an available coin. Thus its minimum same-sign coin
count equals exactly one if the key is misplaced, and zero otherwise.
For every permutation, not just a compressible example,

    N_minor:=sum_(i,k)|n_(i,k)|=#misplaced keys<=n.       (VA3)

In this family Claim 2(ii) actually holds: all coefficients are 0 or 1,
and each adjacent ratio is strictly greater than 1.

Claim 3, PDF page 9, requires for the chosen high-complexity input

    N_minor=Omega(n sum_k h_(k-1)/h_k).

For this word the ratio sum is exactly

    sum_(j=1)^(n-1)(j+1)/j=(n-1)+H_(n-1)=Theta(n).

Its required right side is therefore Theta(n^2), contradicting VA3
for **every** permutation, including all incompressible permutations.
This is an asymptotic family within the stated unrestricted-p scope.
A hidden choice of an incompressible input cannot repair it.

Consequently merely correcting Claim 2(ii) is insufficient to recover
the printed proof. An additional independent issue occurs in its
compression step.

## 4. Zero coefficients carry positional information

Equation (3), PDF page 8, uses

    description length=sum_(i,k) log|n_(i,k)|+D.

At zero coefficients log 0 is undefined. If one instead omits zero
coefficients or substitutes log max(1,|n|), the main sum on the full
word is zero: every coefficient has magnitude 0 or 1. Yet the position
of the nonzero coefficient in each key's vector identifies the absolute
displacement. Those positions cannot be recovered from a constant
number of bits per key.

Claim 1 correctly makes the minor vectors injective on permutations:
their signed gap sums recover every key's initial position. Hence any
prefix-decodable/computable descriptions distinguishing all n! possible
minor arrays require about log(n!) bits for most inputs. Page 10 asserts
D<=2n log log n+O(n)=o(n log n). On this full word that is incompatible
with injectivity and the vanishing main sum. Missing coefficient-index,
zero-run, and parsing information cannot be declared negligible.

The issue is not fixed by treating a zero digit's numerical value as
free information: the coefficient **locations** remain the permutation
encoding. Different arrays containing only magnitudes 0 and 1 can be
completely different inputs.

For exact counting, if all those arrays had descriptions of length
at most b, fewer than 2^(b+1) binary strings would be available. Once
n!>2^(b+1), no such universal injection is possible. The particular
program-length constants are irrelevant to the asymptotic contradiction.

## 5. Consequences and limits of this audit

Two auxiliary mathematical statements in the local v4 proof are
independently invalid as universally stated:

1. Claim 2(ii)'s minimum-coin ratio bound fails at (5,4,1), displacement 8.
2. Claim 3's minimum-coin total lower fails on every input for the full
   descending family, even though Claim 2(ii) holds in that family.

The latter also identifies a concrete missing-information problem in
Equation (3) and the asserted small D bound. No simple replacement of
one coefficient inequality validates the original universal argument.

This audit does **not** show that actual average Shellsort inversions
violate Theorem 1's claimed numerical lower. The minor auxiliary process
may be far cheaper than actual complete-pass sorting. The full descending
actual worst moves are floor(n^2/4), and a small minor total is consistent
with expensive actual histories. A conclusion independently proved by
another method remains valid despite this proof defect.

In particular, an independently verified three-pass theorem or a Lean
module is not refuted by these examples. The fixed-(5,4,1) coin example
refutes an exact intermediate claim, not a three-pass asymptotic actual
sorting bound. Restricting p might avoid VA3's full-word family but would
still require a new valid proof and explicit scope; the local theorem
does not state such a restriction. This audit does not determine the
minimal sufficient repair or assert a retraction/correction exists.

For full Pratt's Theta(log^2 n) passes, naively applying the universal
published-form formula would predict Omega(n log^2 n) actual moves.
Because the supplied universal proof is invalid, that cannot be treated
as a verified move-only baseline solely on the strength of this proof.
Nor does this audit disprove the Pratt-specific conclusion: it requires
its own independent proof or validated source.

The local introduction's discussion of Poonen also treats per-pass
comparison overhead as an inversions lower. The earlier Poonen audit
already separates that model issue. It does not supply a repair of the
minor-sequence argument reviewed here.

## 6. Exact small verifier

Run `python verify_agent_vitanyi_minor_claims_61.py`.
It enumerates same-sign positive coin vectors for (5,4,1), verifies
uniqueness at 8, computes the published replacement's changed value,
and checks the sharp gcd-based valid bound. It enumerates all permutation
minor arrays through n=7 for full descending words, verifies injectivity,
checks their at-most-n minor sum and all Claim 2(ii) bounds, and compares
exact factorial and ratio-sum counts. The asymptotic contradiction is
proved above; it is not inferred from a finite ratio table.


## 7. Jiang--Li--Vitanyi v2 primary-source cost-scope cross-check

This additional source was downloaded and directly read during the audit:
https://arxiv.org/pdf/cs/9906008v2 . Local PDF:
`tmp/pdfs/jiang-li-vitanyi-cs9906008v2.pdf`; text cache has the same stem
and `.txt`. The 5-page PDF identifies arXiv:cs/9906008v2 (January 28,
2015) and its typeset date is June 7, 2021. PDF pages 3 and 4 were
rendered and visually checked. No claim is made that these page numbers
are the journal pagination.

Theorem 2, PDF page 3, literal cost/parameter parenthesis:

> number of inversions, for p=o(log n), and comparisons, for
> n/2 >= p=Omega(log n)

The lower stated there is Omega(p n^(1+1/p)). Its proof's last sentence
explicitly uses the trivial pn **comparisons** lower for the large-p
branch. PDF page 4 cases 5 and 6 likewise label p=log n and larger p
as comparisons. PDF page 1 describes Pratt average Theta(n log^2 n)
as runtime, based on the fact that every pass takes at least n steps.
Those passages do not prove a many-pass successful-inversion lower.

Theorem 1 on PDF page 2 separately has an actual-inversion assertion
under p<=(epsilon log n)/log e, 0<epsilon<1, with exponent
1+(1-epsilon)/p. That precise small-constant-logarithmic regime should
not be erased; it still does not cover p=Theta(log^2 n). This audit does
not endorse additional conclusions by extrapolating beyond its bound.

Thus this source cannot repair the 2018 universal Claim 3 proof or
independently justify full-Pratt average moves Omega(n log^2 n) merely
from its many-pass comparison branch. The p=o(log n) versus large-p
cost distinction was independently confirmed from primary text, rather
than accepted from an abstract or secondary summary.
