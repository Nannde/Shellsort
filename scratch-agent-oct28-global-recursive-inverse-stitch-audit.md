# Independent audit of the guarded inverse-fiber recursion

2026-10-28. This audits the proposed WHOLE-word lower for the specific
rotating P86/P87/P88 architecture. It is conditional only on RF5's
endpoint-fixed inverse-fiber theorem, whose exact old-prefix proof was
read independently. The finite-stitching and quantifier deductions
below do not add independently maximizing row inputs.

No lower for ALL fixed Shellsort words is claimed. A successful result
here would refute the proposed total bound for this candidate family.

## RS1. The exact input and one uniform raw envelope

Fix the ORIGINAL N-dependent word, its B,R,M, all odd units and every
physical gap. Let one selected real checkpoint have modulus H and
m=ceil(log_B H), and select all its full radix-B digits. Let y_H be ANY
ordinary length-H permutation, and define its infinite separated copies

    Y(qH+r)=qH+y_H(r), 0<=r<H.

Use the endpoint-fixed p and Pi from RF5, and the ONE original

    X(i)=Y(Pi(i)).

Both Y and Pi are integer bijections, hence X is an integer bijection.
It has affine period H and slope one. The RF5 pointwise estimate makes
every real earlier gap ordered on X, so every actual earlier finite
prefix request is inert. The current H-anchor is held as well.

Let T<=m+1 count the current requests. Every exact infinite intermediate
is Y composed with a subset of the commuting inverse maps. Therefore
the SAME raw envelope

    |raw_key_at_i-i|<=D,
    D=H+2HmM<=3HmM,                            RS1

holds throughout that entire infinite current row.

Restrict X to physical sites0,...,L-1 and rank it ONCE. The actual
ordinary algorithm has exactly the raw comparison outcomes. Every
inverted exchange at sites a<b replaces raw displacements x-a,y-b by
y-a,x-b; both new values lie between the two old displacements.
Consequently the finite raw +-D envelope is preserved by every actual
complete insertion pass as well. No ordinary rank-displacement bound
is substituted for this raw-envelope statement.

## RS2. A direct 4D-per-pass locality proof

Under the raw +-D envelope, any inverted pair has physical separation
less than2D. Any one key's displacement during one complete pass is at
most2D, because its before and after raw displacements both lie in
[-D,D].

For a key at site i, its exact destination is

    i+g(number of right smaller partners-number of left larger partners).

All those partners lie within2D of i. Thus if finite and infinite inputs
agree on an interval, their output keys and carried original identities
agree at every site at least4D inside that interval: the originating key
is within2D and all of its inversion partners within a further2D.
This includes the missing finite-boundary partners, which cannot be
inversions beyond that radius. Applying this to T genuine passes gives
exact endpoint agreement on

    [w,L-w), w=4DT.                             RS2

The infinite endpoint there is exactly Y. This is a same-input,
same-request coupling, not an executed repair or relabeling.

## RS3. Why endpoint agreement alone needs an extra numeric guard

Retain only complete physical H-blocks inside

    [Gamma,L-Gamma),
    Gamma=w+2D+4H.                             RS3

For positions i<w the actual finite raw output is at most w+D, below
the raw range of every retained block. For positions i>=L-w it is at
least L-w-D, above every retained block range. Between those boundary
regions and a retained block, the endpoint is the EXACT Y, whose
H-blocks are already globally value-separated.

It follows that EVERY value physically left of a retained block is
smaller than EVERY value in that block; every value physically right
is larger. In particular, after the original once-ranking, a retained
block beginning at qH has the EXACT ordinary endpoint

    qH+y_H(0),...,qH+y_H(H-1).                  RS4

There is no unknown numeric offset and no external intrusion later.
Indeed all cross-boundary pairs are ordered, and the first hypothetical
cross-boundary exchange would therefore not be an inverted exchange.
Every later complete gap-sort acts independently inside each retained
block, with exactly the SAME original N-fixed numeric gap suffix.

This numeric guard is essential. Protected raw endpoint agreement by
itself would not prevent large boundary values on the wrong physical
side from entering a central block later.

## RS4. Row cost and the retained length use the same source

Each selected inverse p-block contributes Inv(p) successful shifts, with
H/M such runner-block starts per H-period. A selected p-block spans
less than2HM<=D physically. Thus the retained complete H-periods and
their whole p-block inversions lie inside the real finite/infinite
agreement region at the relevant pass. The row therefore pays its
RF5 fee on those retained periods, on the SAME original used in RS1.

The retained total length is at least

    L-2Gamma-2H.

Using RS1, T<=2m and RS3 bounds its lost fraction by

    epsilon <=70 H m^2 M/L.                    RS5

Constants are deliberately conservative. They include whole-block
rounding, current-row dependency, and the extra global numeric guard.
For M>=4, Inv(p)/M>=M/16. If only m-1 full digits are guaranteed, the
uniform row lower is at least mM/32 per retained key when m>=2; one
must not claim mM/16 uniformly at M=4 with a partial top digit.

## RS5. Recursion keeps the ORIGINAL N-word parameters

Put h0=ceil(log_2N). At length L choose the next REAL global checkpoint
H<=L/h0^K, with a sufficiently large fixed K, for example K=8 in P87.
Define y_H recursively using this SAME original N-word: B,R,M and all
units are NOT recomputed from H. The recursively constructed ordinary
y_H holds all the global gaps earlier than its chosen inner checkpoint,
so the skipped real stages are inert inside each retained outer block.

The RF5 fiber is uniform in the choice of y_H, so this recursive choice
defines ONE finite ordinary original. Any inner rank-normalizations are
part of the STATIC definition of those ordinary child permutations;
they are not relabeling operations executed between Shellsort passes.

For P87, M=h0^(0.01+o(1)), m<=h0, and RS5 gives epsilon<=h0^(-2)
eventually. The selected sparse checkpoints skip only a constant number
of physical R-stages, because log_2R=(0.01+o(1))log_2h0.

It suffices to recurse only while every selected log_2H>=h0/2. There
are Theta(h0/logh0) such sparse levels, and at every one the number
of full digits is at least c h0/logh0. The product of retained fractions
is at least1-sum epsilon>=1-O(1/h0), hence at least1/2 eventually.
Summing the DISTINCT current-row requests at those levels yields

    W_N >=c N M h0^2/(logh0)^2
         =Omega(N R h0^2/(logh0)^2).           RS6

Thus, if RF5 and the guarded recursion are adopted, P87's R=h0^0.01
candidate has a worst input larger than N h0^2 by a growing factor.
It cannot furnish the proposed total upper. This says nothing adverse
about Pratt's independent N h0^2 upper for its own word.

## RS6. Varying C does not remove the audited obstruction

The old-depth RF5 bound does not use constant rho: it uses that its
coordinate multiplier is a signed integer of magnitude less than B^k,
so has at most k ordinary base-B digits with one common sign. A product
of k predetermined negative multipliers lambda_a=rho_a-B, each with
|lambda_a|<B, has exactly that property. Hence the same RF5-to-RS6
audit applies to P88's varying-C extension under those same guards.

Independent audit conclusion: no finite stitching or parameter-quantifier
flaw was found in this route after explicitly adding RS3's global numeric
guard. The new whole-family lower remains scoped to this architecture;
it is not a main-goal matching theorem for arbitrary fixed words.

## RS7. Independent check of GI8's uniform physical-ratio consequence

The added GI8 joint-cost consequence is valid on its stated architecture.
Fix one constant0<theta<1, B=h0^(theta+o(1)), t=log2B,
L0=log2h0, and ANY dyadic2<=R<B/2 fixed for the original N-word.
Write q=log2R. Uniformly q=O(L0) and t=Theta(L0).

The actual rows at exponents in [h0/4,h0/2] number Omega(h0/q),
each with Omega(h0/t) actual offsets. Their gaps are below2sqrt(2N),
hence belowN/2 eventually. Every such request makes at leastN/2
root scans AND at least that many actual key comparisons. Thus

    actual comparisons>=scans>=c N h0^2/(tq).

For R>=1024, M=R/256 is dyadic, at least4 and dividesB. Also M<=h0
eventually because theta<1 is fixed. In the guarded recursive calendar,
8L0<=kq<=8L0+q<=9L0 eventually, uniformly in R. It therefore retains
Omega(h0/L0) levels, each with at leastc h0/t full digits. The same
lost-mass bound is at most70h0^(-5) per level, uniformly in R. Hence

    worst_moves>=c' N R h0^2/(tL0).

If q<=log2L0, the scan lower is at leastcN h0^2/(tlog2L0).
Otherwise R>L0, and eventually L0>=1024, so the guarded move lower
is applicable and is at leastc'N h0^2/t, stronger than the required
bound. Therefore

    worst_comparisons,worst_TOTAL
       =Omega(N h0^2/[logh0 loglogh0])

for EVERY fixed-per-N choice of R in this architecture. Constants are
uniform over these R; asymptotic thresholds may depend on the fixed
theta and its prescribed o(1) radix rounding. This rules out the target
N h0^2/log^2h0 joint budget here. It neither establishes a matching upper
nor gives the same moves-only lower for small R, and does not extend to
other row structures or all fixed Shellsort schedules.

## RS8. Independent check of the variable-ratio binning extension

The proposed GI9 extension also survives independent audit, provided
the stated bounded dyadic ratios and original-word convention remain
explicit. Write L0=ceil(log2h0), t<=L0 and q_s=log2R_s in[1,t-1].
At a selected current row s, choose M_s=R_s/256. An actual depth-k
older gap has

    G>=R_s 2^(k-1)H,
    8HM_s k=R_sHk/32<=G/32.

The inequality k<=2^(k-1) holds for every k>=1. Thus RF's old-prefix
proof needs only the IMMEDIATE ratio R_s; no lower bound on other
ratios is silently introduced. The multiplier product still has signed
magnitude belowB^k, independently of those physical ratios.

Let p count all actual rows ending in the interior exponent band.
Each has Omega(h0/t) offsets and makes Omega(Nh0/t) comparisons/scans.
If p>=h0/(256log2L0), the target joint lower follows directly.

Otherwise use complete HALF-OPEN exponent bins(a,a+32L0], lying in
[ceil(h0/4),floor(h0/2)]. There are at least h0/(128L0)-2 such bins.
For the rows whose ending exponents lie in one bin, their q_s telescope:
the first previous exponent is above the upper edge, while the last
ending exponent is at mosta+t, since the next step has size at mostt.
Therefore their total q_s exceeds32L0-t and is at least31L0.

Call a bin bad if it has more thanL0/log2L0 ending rows. Disjointness
and the assumed p bound give fewer thanh0/(256L0) bad bins. Thus at
leasth0/(256L0)-2 bins are good. Every good bin contains a row with

    q_s>=31log2L0,
    R_s>=L0^31.

Choose the more numerous INDEX parity of good bins. Chosen rows from
two bins of that parity have exponents separated by at least32L0,
regardless of where within their bins the selected rows lie. There
remain Omega(h0/L0) selected checkpoints, each withOmega(h0/t) full
digits. Eventually their M_s are at least4, divideB and are at mosth0.
Their consecutive physical scales differ by at leasth0^32, which is
more than sufficient for the existing guarded recursive loss budget.

Apply the same uniform-in-endpoint inverse construction recursively,
with each row's OWN M_s but all data taken from the SAME original
N-word. This is a static choice of one original permutation. Its
move lower is at least

    c N (h0/L0)(h0/t)(L0^31/256),

stronger thanN h0^2/(tlog2L0). In the many-row branch only the scan
lower was needed. Together they extend GI16's actual comparison/TOTAL
lower to arbitrary preselected varying dyadic ratios in the stated
row architecture. No stage reset, intermediate relabeling or repeated
choice of a hard input enters this deduction. No lower for unrelated
gap words, small-ratio moves alone, or a matching upper is implied.
