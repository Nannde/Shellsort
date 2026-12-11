# Heterogeneous bins strengthen the balanced actual-move lower to exponent3/2

2026-10-14. Root working alone. Analytic application of frozen §370,
retaining the exact full prefix and true suffix maximum. No Lean verification.
This is a stronger architecture-specific MOVE exclusion, not a rejection
of the comparison target or an unrestricted all-word matching theorem.

## Parameters and the certificate amplitude

For each K>=12 set B=2^K, H=KB, N=2^H, m=2^(H/2), d=m-1. The actual
balanced parameter is exactly K and its head count R=B. Let l=floor(K/2),
a=K+l-6 and choose

    A=2^a=B*2^l/64.                                      (1)

Then A>=32 and dA<=N. Take the actual cut AFTER gap d=m-1, retaining
every actual earlier gap. The prefix is exactly the word's gaps g>=d,
and the suffix maximum G is its TRUE largest remaining gap, with G<=d-1.
There are no prefix gaps below d. The single zero-allowance gap d is a
multiple of d, so the short-gap annihilation gcd in §370 is k=d.

Multiples of d require no bins because their phase is exactly zero.
This harmless sharpening of §370's conservative product is justified
in its proof: adding a coordinate whose phase is identically0 multiplies
the actual number of occupied boxes by1. All remaining active gaps use
b_g=ceil(A/c_g), c_g=floor((g-1)/d).

## All actual old sample groups are accounted

The immediately older sampled band lies in[Bm/2,Bm) and has B distinct
cell choices. Each such g has c_g>=B/2, so

    b_g<=ceil(2A/B)=2^(l-5).

This equality uses l>=6 and the power-of2 amplitude, so no ceiling error
is hidden. Its entire bin product is at most2^[B(l-5)]. Coincidence of
a sample with an anchor, or divisibility by d, only lowers the product;
we do not assume that coincidence occurs.

Every still older sampled band starts at scale at least B²m. Its gaps
are at least B²m/2, giving c_g>=B²/2>=A/2. Such gaps are free by the
triangle's height range. The new m-band choices below d are not in this
prefix; any choice equal to d is already the exact-zero constraint.
There are no other sampled levels between these bands. Thus ALL actual
older samples, however chosen in their fixed cells, have been included.

## Actual dyadic and negative anchors have a small total bin product

Every positive or negative old anchor is g=2^s m or2^s m-1 for integer
s>=0. Apart from g=d, which needs no bin, its allowance is at least2^s.
Only s<a-1 can be active since A/2=2^(a-1). There are at most2a such
active anchors, and each bin factor is at most A=2^a. Therefore their
joint product is at most2^(2a²).

This deliberately loose count already suffices; treating distinct gaps
once prevents duplicate anchor/sample constraints from inflating it.
There is no free exact anchor phase assumption or character chosen
separately for each band.

## The ONE-character certificate always exists

Combining the two old contributions gives

    L_A<=2^[B(l-5)+2a²].                                  (2)

For K>=12, a<=3K/2 and K²<=2^K=B; hence

    2a²+5<=9K²/2+5<=9B/2+5<=5B.

Also K/2-l>=0, so

    B(l-5)+2a² <=KB/2-5=log2m-5.

Thus16L_A<=m/2<d. The weighted-bin criterion of §370 holds for this
ENTIRE actual prefix, for every legal choice in its cells. It supplies
one finite ordinary input with all prefix moves zero and

    W_full>=N d A/[8192(2G-1)]>N A/16384.                  (3)

The source is an actual finite integer triangle from §370. Its earlier
and later constraints are on the same original input. Its input character
need not have the tiny phase on anchors required in §368; the anchor
bin factors above instead pay for their actual allowances. This is why
the stronger amplitude is justified without modifying old frozen proofs.

## Stronger actual movement conclusion

Since2^l>=sqrt(B)/sqrt2>=sqrt(B)/2, (1)–(3) imply

    W_full>=N B^(3/2)/2097152,
    W_full/(N log2N)>=2^floor(K/2)/(1048576 K)->infinity.   (4)

Along the explicit lengths N=2^(K2^K), therefore

    max_x W_full(x)
        =Omega(N (logN/loglogN)^(3/2)).                    (5)

This strengthens §369's exponent5/4. It is a substantive actual full-word
movement lower for the whole balanced architecture, not a larger
certificate price. An all-N version of(5) is NOT asserted: the explicit
subsequence already excludes a uniform NlogN-move upper.

The comparison/pass-count target is still Theta(NB²). Since B^(3/2)<B²,
this theorem does not reject that target or match Poonen's universal
comparison lower. Arbitrary other schedules and nonmonotone orders
remain outside this architecture-specific application, though §370's
certificate can separately test them. The final unrestricted move optimum
and matching comparison upper remain open.

## Verification

`verify_root_balanced_variable_bin_stronger_move_lower.py` independently
reconstructs several actual fixed-seed prefixes, computes every distinct
gap's allowance and integer bin product without importing any constructor
or old verifier, and checks all analytic parameter bounds and lower-bound
algebra. Actual enormous finite input existence is explicitly supplied
by the all-word theorem §370; the verifier does not pretend to materialize
those arrays or independently replay their full trajectories.

The completed audit checked4085 exact parameter choices K=12,...,4096,
four actual fixed-seed prefixes K=6,...,9 with182020 distinct prefix
gaps and28 active anchors. The smaller actual-prefix checks have no active
head bins at their conservative amplitudes and are labeled accordingly.
Separately253952 exact head allowances at K=14,...,18 check the active
head bound across its full integer range. The all-K guarantee follows
from the analytic product bound and explicitly reused §370 theorem.

Minor wording clarification to the frozen §370 density discussion:
at a separated cut with old gaps>=d, an old gap equal to d can have
zero allowance. It is annihilated exactly and leaves gcd k=d unchanged.
The density formula remains valid; "no zero-allowance gap occurs" there
should be read as "no zero-allowance gap changes k from d". The proof
and verifier here retain the actual gap d explicitly.
