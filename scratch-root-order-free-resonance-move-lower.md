# Order-free actual movement certificates and the balanced support obstruction

2026-10-14. Root working alone. Analytic whole-input statement, not
Lean-verified. This combines the finite resonance source theorem §370
with classical preservation of all initially held gap orders. The
preservation/payment mechanism is already used in §340 for semigroup
sources; the new conclusion applies it to the heterogeneous resonance
source and the entire balanced gap support.

## Any order and any number of small passes are covered

Let S subset{1,...,N-1} be the support of ANY legal fixed sorting word,
so1 in S. The word may execute gaps in any input-independent order and
repeat them any number of times. Choose a physical success threshold
M>=1. Let E={g in S:g>M} be ALL the larger gaps, wherever they occur
in the real word. Choose d>=2, A>=32, dA<=N. For each g in E set
c_g=floor((g-1)/d), and define

    k=gcd(d,{g in E:c_g=0}), empty value d;
    active H_A={g in E:1<=c_g<floor(A/2)};
    b_g=ceil(A/c_g), L_A=product_(g in H_A) b_g.            (1)

If k>=16L_A, §370's finite variable-box argument produces ONE finite
ordinary input x with ALL E-orders held initially and

    Inv(x)>=N d A/8192.                                  (2)

The source existence proof in §370 does not depend on the order in
which those constraints were listed; use precisely the list E in it.
Gaps whose phase is exact0 can be omitted from the occupied-box product,
as its proof explains. No future gap in E has been omitted merely
because it appears after an initially small pass.

Every complete standard insertion pass preserves every gap order that
already holds on its entry. Therefore ALL gaps in E remain sorted at
EVERY complete checkpoint of this input's actual full trajectory.
Whenever the word actually executes any g in E, its move cost is0.
This conclusion holds even if small active gaps came first. It is an
inductive property of the SAME source, not a claim that early small
passes cost0 or that their output is unchanged.

Every successful shift in the actual word consequently has gap<=M.
Ordinary inversion drop per such shift is <=2M-1, on arbitrary current
microstates. Since the full word finishes sorted,

    max_x W_Q(x)>=W_Q(x)>=N d A/[8192(2M-1)].              (3)

ALL early/small/late pass move fees are included. No prefix/suffix cut
or descending-order hypothesis remains. Repetition can add comparison
scans but cannot evade the stated movement lower. The comparison lower
C>=W also holds, but should not be mistaken for the entire scan cost.

The general theorem's certificate can fail for a rich E, or k=1; that
remains a genuine limitation. It is not a universal matching lower for
all supports. What it closes is the ORDER escape for a support whose
entire large-gap set has a common initially sorted resonant source.

## Paid small-gap additions do not repair a passing support certificate

Once(1)–(3) hold for S and threshold M, ANY additional fixed gaps<=M,
inserted ANYWHERE with ANY repetitions, leave E and the source unchanged.
They may act on x and destroy its reserve, but EVERY such successful
shift is paid and can remove at most2M-1 ordinary inversions. Thus the
same lower(3) remains. One cannot neutralize this adversary merely by
adding an early small gap and then treating its work as free.

Adding a larger gap>M changes E and may invalidate the common-source
certificate. Such larger useful connectors are a real escape, requiring
new analysis; they are not excluded by this result. Different threshold
certificates use potentially different original sources, so only their
MAX lower is available, not an unproved sum across scales.

## Reordering the balanced architecture cannot yield NlogN moves

Take the entire support of §347 at the lengths of §371:

    K>=12, B=2^K, H=KB, N=2^H,
    m=2^(H/2), d=m-1, M=d-1,
    A=B*2^floor(K/2)/64.

The larger-gap set E is exactly the support's gaps>=d. §371 already
proves a common finite source sorted by ALL those gaps, with a valid
heterogeneous-box product, for every fixed choice in the sampling cells.
Apply(3) with M=d-1 to obtain

    W_Q>=N B^(3/2)/2097152,
    W_Q/(Nlog2N)>=2^floor(K/2)/(1048576K)->infinity.       (4)

This holds for EVERY fixed reordering and ANY repetitions of the SAME
balanced support, including nonmonotone schedules and schedules putting
small gaps first. Any additional fixed gaps<=d-1 are also covered at
each stated N. The bound is an actual same-input move lower, not a
cost-profile, independent-stage or potential-price estimate.

Thus changing the order alone cannot repair this architecture's move
target. To seek an NlogN-move construction one must alter its larger
effective connector set, or use a genuinely different support. This
does NOT exclude the possible O(NB²) comparison bound of the original
descending candidate or its other orderings: NB^(3/2)<NB². Nor does it
prove the universal move optimum or a stronger comparison baseline.

## Relation to the previous zero-allowance warning

At an arbitrary actual cut in §370, already-executed small gaps must be
imposed as entry constraints if the source is required to be PREFIX
fixed. The new theorem uses a different, stronger accounting choice:
it requires ALL larger gaps in the entire support to be initially held,
and allows EVERY smaller pass to act with its actual fee. The small
gap constraints are not erased from a purported unchanged prefix;
they are moved into the real paid success budget.

The step is valid specifically because old larger-gap orders are
preserved through those paid passes. A source initially sorted only
at some older gaps would not suffice to quarantine a later omitted
large connector. For an arbitrary word E must include its FULL set
of gaps>M. This check prevents an unjustified universal lower.

## Independent verification

`verify_root_order_free_resonance_move_lower.py` imports no constructor,
affine kernel, laboratory or earlier verifier. It independently computes
finite variable-box collisions and genuine sources, then runs multiple
nonmonotone/repeated reorderings with deliberately early small passes,
checks ALL larger-gap orders at EVERY completed checkpoint, counts
actual W/C, checks that every large pass has zero moves, and verifies
the full movement-payment bound. It also adds many paid small gaps.
The all-size balanced corollary explicitly reuses frozen §371's source
existence/product bound; smaller literal tests are not claimed to
materialize its astronomical all-K adversarial input.

The completed independent run passed24 true finite histories,504 complete
passes,132 genuinely inert large passes,2274 held-large-order checkpoint
checks,11429476 actual moves and14186014 key comparisons. Every history
starts with a genuinely active paid small pass, and12 also include extra
dense small gaps. These literal tests supplement the all-order proof.
