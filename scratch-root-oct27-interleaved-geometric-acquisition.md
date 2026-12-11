# First acquisition interleaved with geometric residue requests

2026-10-27. An explicit computable conditional prefix for EVERY ordinary
Fix(H,H+1) input, of every finite length. Its complete price is small
enough for the PST logarithmic budget. A uniform sufficiently strong
output-concentration bound has NOT been proved; hence this is not a new
complete sorting rate. Unregistered and not Lean verified.

## IGA1. Actual requests without a free first near-H table

Fix H=2^h,h>=3, 3<=t<=h, p=2^t-3, and L=ceil(log_p H). Initially
S=<H,H+1>, with exact Apéry entries w_r=r(H+1) moduloH. This is the
conditional ENTRY; an eventual global construction must really supply
both orders, for example through PST's actual coarse-parent grid.
The near-H gaps H+2^v are NOT assumed held.

For j=1,...,L put c_j=(-p)^(-j)modH. In descending v=h-1,...,0,
request residue r=c_j 2^v modH. On the CURRENT retained semigroup let

    b=max(1,ceil(w_(2r modH)/2),ceil(w_(3r modH)/3)),
    g=r+H*max(0,ceil((b-r)/H)).                         (IGA1)

If g>=w_r, it is already held and no pass is needed. Otherwise execute
ONE actual complete insertion pass of gapg and adjoin it toS. Compute
the exact updated Apéry vector before the next request. Every occurrence
of a residue is reconsidered: the same residue may acquire a smaller
physical representative on a later row. It is NOT skipped just because
some earlier representative of that residue exists.

IGA1 is the smallest positive integer in its requested residue for which
both2g and3g are already inS. Indeed membership in a residue ray is exactly
comparison with its current Apéry entry. Thus its parents are genuine
held orders at the moment of execution. The pass is matching, its success
fee at mostfloor(n/2), and its full TOTAL at most3n. Complete passes preserve
the actual old orders. Vacuous gaps at a particular finite length cost0
and are still legitimately held; they may be omitted without changing
the input-independent arithmetic construction.

There are at mosthL actual passes. The prefix therefore has the all-size
conditional certificate TOTAL<=3nhL, with every successful shift, key
comparison and scan counted. Its word depends only on h,t, not the input.
An exact output semigroup, its conductor and its MDR basis are all
computable from these ACTUALLY acquired requests. No claim that they
equal a cheap near-H geometric table is made.

## IGA2. A small paid high-valuation initialization

Optionally choose0<=k<=h and really acquire only H+2^v forv>=h-k.
This uses the restricted ST ternary rows at those valuations, descending
both ternary multiplier andv, starting below the initial true conductor
H(H-1). Every2parent is a current higher seed plus an H-multiple;
every3parent is the preceding ternary row or the INITIAL held tail.
No analytical projection is needed. The exact prefix has at most

    k*ceil(log_3 H)

passes, all matching. The companion implementation skips only truly held
requests and then performs IGA1 using the actual updated semigroup.
The entire conditional word therefore satisfies

    TOTAL<=3n[k ceil(log_3 H)+h ceil(log_p H)].          (IGA2)

Take k=O(log h), t=Theta(log h), so p is polynomial in h. Then
the complete bound is O(n h²/log h); the high-valuation initialization
cost O(nhlog h) is smaller asymptotically. This is the FULL conditional
prefix price, not just GC's after-first-table marginal renewal price.
Its missing PST premise is now output compression, not an omitted first
near-H-table fee.

For calibration the paid high-seed subsemigroup has, withd=2^(h-k),

    Apéry_(d s)=H popcount(s)+d s, 0<=s<2^k.

Its conductor within the d-subgrid is exactlykH. This does not make all
physical gaps>=kH held when d>1. Combining those high seeds with the
old low-valuation multiples2^v(H+1) gives the explicit MDR certificate

    V_pre=H(H+2)(d²-1)/12+kH²/4+H(H-d)/2.             (IGA3)

These formulas were supplied and proved by the algebra route. The
subsequent exact positive closure can improve them. The preseed formula
alone gives only sigma=O(H²/2^k+H sqrt(k)), so k=O(log h) does NOT by
itself achieve a fixed exponent below2.

## IGA3. Actual evidence and its asymptotic limits

The pure constructor is `scratch_root_oct27_interleaved_geometric_acquisition.py`.
Its arithmetic lab coversh3..14 without preseed. The separate
`scratch_root_oct27_partial_preseed_probe.py` coversh6,8,10,12,14,16 with
no preseed, roughlylog h preseed levels, and roughly2log h levels.
Both count every acquired gap and save exact integer semigroup data.

Forh16,t5,k5, the program has46 preseedpasses and101 totalpasses;
the exact final conductor is1290048 and the recorded dyadic basis has
4V=722011562880. Atk10 the total is149passes, conductor287376,
4V=24163816320. These are finite certificate values, not fitted exponents
or proof of a uniform q^a bound. In particulark10 at h16 is a substantial
fraction ofh and must not be treated as asymptotically negligible.

Literal checks really execute H,H+1 first on each tested original
permutation, record that entry-acquisition cost separately, execute every
compiled pass, test its two parents and actual matching, and test final
retained orders and the basis variance on the SAME output. The base lab
has36 actual histories; the preseed lab adds27, all throughN4099.
Those actual histories confirm the all-size constructor's semantics,
not an asymptotic upper beyond IGA2.

The simpler table-only upper witness analyzed in the algebra note
`scratch-agent-oct27-algebra-global-interleaved-witness-recurrence.md`
still leaves a representative of sizeH^(2-o(1)) at these parameters.
That does not lower-bound this exact-Apéry program: sums of several
actually acquired roots can yield representatives absent from that
witness. A valid next theorem must exploit those shared positive sums,
or modify this concrete word while retaining IGA2's complete fee budget.

The remaining precise PST obligation is a uniform actual output bound
sigma<=C H^a for some FIXEDa<sqrt2, or the weaker hinge condition ofPST5.
No such bound is asserted here. If this word fails to supply it, the
candidate must change; a good finite table is not a substitute.

Independent residue-Dijkstra replay completed on27 freshly constructed
words:796 actual arithmetic parent steps and479 minimal requested-residue
checks passed, and every final Apéry vector agrees with the incremental
constructor. This checker does not import any registered verifier. An
initial checker-only parameter list accidentally allowed t2 (p1) and
stalled its row-count loop; that process was identified and stopped. The
constructor now rejects t<3 immediately and the corrected checker ended
successfully. This validation fix changed no stated construction parameter
or saved valid candidate result. The mathematical scope remains IGA2,
with the output-exponent obligation open.
