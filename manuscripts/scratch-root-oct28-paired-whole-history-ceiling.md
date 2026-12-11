# Paying the paired construction on arbitrary inputs: a deterministic ceiling

2026-10-28. Complete all-input accounting for EVERY word in the new paired
narrow support. This determines a valid upper for this construction, not
its sharp order, and does NOT improve the known Pratt global upper.

## PW1. The two actually acquired orders give a quadratic conductor

After a real pair p,p-2, p odd, both orders hold. Their numerical semigroup
has conductor

    C_p=(p-1)(p-3).                                 (PW1)

For a direct proof put a=p-2. The a residues of multiples0,p,...,(a-1)p
are distinct because gcd(a,p)=1. These are the minimal nonnegative
representatives in their residues for <a,p>. The maximum representative
is(a-1)p, so the conductor is(a-1)p-a+1=(p-1)(p-3). This argument also
shows C_p-1 is a hole. The sharpness is of the semigroup statement; it
does not claim a sorting-cost lower for a whole word.

Every positive physical distance at least C_p is now ordered. Since
complete passes preserve old orders, that remains true until and through
the next complete checkpoints. Therefore all actual input inversions
for either pass in the NEXT pair have physical span<C_p.

If the previous temperature was h_old and the next is h, the PN cooling
bound gives h_old<h/alpha<2h, and p<2h_old<4h. Thus

    C_p<16h².                                      (PW2)

No initial small-d sortedness is assumed. These orders were really
acquired by the preceding pair, whose moves and scans are included below.

## PW2. Two simultaneous entry bounds pay each whole pair

For ANY N-key input, a complete gap-g pass has no more inversions than
there are physical g-runner pairs. Hence

    W_g<=sum_(j>=1)(N-jg)_+<=N²/(2g).

For the current q,q-2, q>=h and q-2>=h/2. The two passes' TOTAL therefore
satisfies the safe all-entry bound

    TOTAL_pair<=4N²/h+4N.                           (PW3)

For a pair AFTER the first, PW2 provides another bound. Each insertion
key has at most C_p/g earlier inverted runner partners. All of them
belong to that pass's ACTUAL entry list; W_g equals its inversion count.
The bound does not require old orders to hold at every interior swap.
The companion's entry retains the old orders by the complete-pass
preservation theorem. Each pass therefore has W<=32Nh, giving

    TOTAL_pair<=128Nh+4N.                           (PW4)

Combining both bounds, for every pair after the first,

    TOTAL_pair<=128N min{h,N/h}+4N.                  (PW5)

The first pair is paid by PW3 without a free predecessor. In the actual
production high branch N>=2H+1 and h0=floor((N-1)/2)>=sqrt N. Thus its
minimum in PW5 is N/h0, and PW3 proves PW5 for it as well.

## PW3. Whole-scale summation has its largest contribution near sqrt N

The temperature recurrence satisfies h_(j+1)<=beta h_j, beta=K/(K+1).
Split its entries at sqrt N. The reciprocals of entries above sqrt N
sum backwards as a geometric series, and entries below sqrt N sum
forwards as a geometric series. Consequently

    sum_j min{h_j,N/h_j}<=2(K+1)sqrt N.              (PW6)

This sums one ACTUAL common schedule's costs. It does not require the
different per-pair inequalities to be simultaneously sharp.
PW5/6 yield for its acquired prefix

    TOTAL_prefix<=256(K+1)N^(3/2)+4NL,
    L<=2^17 bitlength(N).                           (PW7)

Before final1, the last pair temperature is below2H and its larger gap
p is below4H. PW1 bounds every remaining inversion span by16H², so
the real final insertion satisfies

    W_final<=16NH²,
    TOTAL_final<=32NH²+2N.                          (PW8)

If no pair occurs, N<=2H and the actual single insertion costs at most
N(N+1); this is also bounded by a fixed constant times N^(3/2).
Combining all cases, for every N, every original permutation x and
every supported paired word w, a safe explicit bound is

    TOTAL(w,x)<=2^550 N^(3/2).                       (PW9)

The huge constant is independent of N and x. Moves and comparisons
separately obey PW9. Scans have the sharper Theta(NlogN) bound already
proved for this support. PW9 is an upper, not a matching lower.

## PW4. Consequences and the precise unresolved boundary

The new paired support simultaneously has:

* Arbitrary-original-input WORD mean TOTAL O(NlogN), by PN.
* Deterministic TOTAL O(dNlogN) on every originally d-sorted input,
  for every word in the support, by PN.
* Deterministic TOTAL O(N^(3/2)) on ALL originals and ALL support words,
  including actual acquisition and final cleanup, by PW1--9.

In particular its finite uniform-INPUT mean minimizing fixed word has
average Theta(NlogN) and worst TOTAL O(N^(3/2)). This does not assert
efficient offline synthesis. All claims concern ordinary complete passes
at the original finite positions; no block stitching or rank-cut reset
is hidden in the ceiling.

Pratt's already established O(Nlog²N) deterministic worst upper is
asymptotically BETTER than PW9. The main all-schedule upper/lower window
therefore has NOT improved. It would be incorrect to describe eliminating
the constant-divisor event as having closed the remaining worst-case
problem. The pair's universally guaranteed inversion-span scale is h²;
PW3 and PW4 meet near h=sqrt N, and this proof pays that middle range.

There may be much stronger joint constraints from the ENTIRE older
prefix. Ignoring them in PW2 is safe for an upper but can be very loose.
PW9 does not prove that the paired family actually needs N^(3/2), nor
that a more refined whole-history analysis cannot improve it. Any such
improvement must provide and pay those additional constraints for the
same original input. The unrestricted matching objective stays active.

## PW5. Verification

The independent verifier checks58 exact conductor certificates,72
unrestricted ordinary histories (random, reverse and half rotations),
600 actual pair blocks,540 retained-span entry checks,72 geometric sums
and all72 final sorting passes. All pass. Small physical runs use a toy
cutoff solely to exercise the structural proof; no SN drift claim is
inferred from them. Production-law arithmetic was separately verified
in the PN audit and remains unchanged.

These finite tests audit PW1--8. The deterministic all-size upper follows
from their displayed analytic inequalities, not sampled worst-case costs.
