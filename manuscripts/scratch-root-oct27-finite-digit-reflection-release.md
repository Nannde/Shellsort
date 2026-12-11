# A costly sparse-anchor block with a much smaller actual finite output

2026-10-27. Root finite-array completion of the global lane's exact
R=2 digit-reflection calculation. This is a positive same-history
cost/output identity on an explicit family, not an upper bound for all
inputs or an improved Shellsort asymptotic rate.

Use `scratch-agent-oct27b-global-r2-digit-reflection.md` (DR1--9), whose
complete inversion list and named-key destination formula root checked
directly. No independent rank or digit maxima are combined below.

## FD1. Exact periodic input and its paid transformation

Let B>=2, m>=1, H=B^m and D=Hm(B-1). For i=qH+r, with base-B digits
r=sum_j B^j u_j, define the integer bijection

    X_i=i+D-2H sum_j u_j.

Its displacement lies in [-D,D], has mean zero over a period, and
X_(i+H)=X_i+H. All H and2H+B^j orders hold. Execute H if requested
(it is inert), then g_j=H+B^j in decreasing j.

DR proves that the j-pass has exactly the positive-distance runner
inversions a=1,...,B-1-u_j for each current left key. Its count per
period is H(B-1)/2. A key moves by g_j(B-1-2u_j), reflecting this digit
and changing its displacement coefficient from2H to2B^j. All other
digits keep their current coefficient. The final periodic field is

    X_final(qH+r)=qH+H-1-r.

Thus the block costs mH(B-1)/2 shifts per period, while reducing
displacement variance from H^2 m(B^2-1)/3 to (H^2-1)/3.

## FD2. Why the calculation applies to one finite ordinary history

Restrict the ORIGINAL X to0,...,N-1, where N is a multiple of H, then
rank-standardize once. Every held-order statement is preserved. The
finite sort on raw keys and on their standardized ranks has exactly the
same comparisons, successful shifts, and named-key routes.

At every intermediate raw full-pass endpoint the displacement from the
physical index stays in [-D,D]. Indeed complete runner sorting is
coordinatewise monotone and fixes both increasing bounds i-D and i+D.
Hence a raw inversion has physical span less than2D, and a named key's
complete-pass destination differs from its old position by at most2D.
That destination is determined by its left/right inversion partners,
all within distance2D. To determine an output key at a given site, its
origin lies within2D and its partners lie a further2D away.

Consequently one full pass has dependency radius at most4D on these
actual bounded-envelope histories. If the finite and infinite entries
agree on an interval, their endpoints agree on its4D-shrunken interior.
Induction gives exact raw equality after k passes on

    [4Dk, N-4Dk).

This is a finite physical locality argument, not a substitution of
infinite average costs for finite insertion costs.

The zero-mean integer-bijection rank identity also holds: for integers
y in[D,N-D], the number of ORIGINAL finite raw keys below y is exactly
y. Here the residues X_r mod H are r, so this follows immediately by
summing the unclipped arithmetic-progression counts and using mean
displacement zero. Therefore at every current physical site in

    [4Dk+2D, N-4Dk-2D),

its standardized rank is precisely the same integer as its periodic raw
value. Both actual output fields and ordinary displacements agree there.

## FD3. Explicit finite move lower and output-energy upper

For each j, keep complete left-start periods whose entire DR inversion
range lies in the known central entry. Every such period supplies
H(B-1)/2 actual entry inversions and hence that many successful shifts
of the true complete pass. A common conservative sufficient condition is

    N>=16D(m+1)+4BH+4H,     H divides N.

It leaves at least N/2 eligible starts in complete periods at every
macro, giving

    W_block >= N m(B-1)/4.                         (FD1)

All original H and2H+B^j acquisition passes, if explicitly included,
are inert on this SAME input; their actual comparisons/scans are still
charged. No input is replaced between macros.

At the final endpoint, all but at most8Dm+4D sites agree with the exact
reversed-H-block field. Initially each standardized displacement is at
most2D (both the original and sorted raw values are within D of their
physical ranks); the same bound is preserved through actual complete
passes. Summing the periodic square field on the full N sites therefore
gives the safe upper

    Q_final <= N(H^2-1)/3 + 48(m+1)D^3.             (FD2)

The additional term bounds the two finite boundary regions by4D^2 per
site. For sufficiently large N at fixed B,m, this is O(NH^2), even
though the initial ordinary variance approaches H^2m(B^2-1)/3.

FD1 rules out a uniform O(Nm) price on this old-table class when B grows.
FD2 simultaneously shows why that price cannot be charged independently
at every later scale: this very input has released most of the stock
allowed by the generic mixed-radix output bound. A global proof must
follow its actual residual state instead of reinstalling the entry
tensor after each expensive block.

## FD4. Verification and scope

The independent finite checker
`verify_root_oct27_finite_digit_reflection.py/.json` constructs five
ordinary inputs, pays the inert original entry, and executes14 literal
block passes. It checks1849920 central positions against the exact
chronological fields and verifies the explicit finite inversion lower
at every pass. The actual block totals are2006868 moves,3225934
comparisons and1221801 scans; original entry TOTAL3121778 is separate.
All finite checks completed successfully. No old audit main is imported.

The dependency-radius proof, inversion enumeration and positive held
orders give the all-size statements. These examples do not prove an
upper for arbitrary inputs, do not sum different stages' hard inputs,
and do not close the main optimal-complexity objective.

## FD5. Partial digits and actual production-stage scope

For H=2^h with t not dividing h, use the genuine mixed radices
b_j=2^min(t,h-jt), d_j=2^(jt), and put D=H sum_j(b_j-1). DR's
current-digit formula uses b_j in place of B and is otherwise unchanged.
The exact periodic fee is H sum_j(b_j-1)/2, and the terminal field is
still H-1-2r. The finite proof FD2--3 applies unchanged, replacing m(B-1)
by sum_j(b_j-1) and keeping B as an upper bound on every radix. Thus

    W_block >= (N/4) sum_j(b_j-1).                 (FD3)

The input holds every older aligned gap K H+d_j with K>=2, since its
raw value increment is at least (K-2)H+d_j>0. It also holds every
H-multiple, including all older offsets d>=H. This puts it in the true
previous-block class even when the cooling scale ratio exceeds two.

There are infinitely many production checkpoints at which it lies in
the FULL previous image, not just a relaxed class. To see this, choose
N=2^h0 with h0 arbitrarily large and look at stages whose current h lies
in[h0/4,h0/2]. A stage decrement is O(log h0), so there are
Omega(h0/log h0) such stages. In this range t=floor(log_2 h/4) changes
at most once. Choose a checkpoint at least four stages from that change
or a range endpoint. HC's exact history compression makes the full
previous image equal to the latest completed block's class there, with
the same t as the current block. The previous/current physical ratio
is at least two. All earlier physical requests are therefore initially
held on this source and its entire real earlier prefix is inert.

At these stages H<=2^(h0/2), while D and the finite-margin requirement
in FD3 are only H times a polynomial in h0. Hence the ACTUAL original
length N=2^h0 satisfies that requirement for all sufficiently large h0.
No artificial enlargement of an already specified production input is
needed. Moreover sum_j(b_j-1)>= (m-1)(B-1), and B tends to infinity.
FD3 therefore contradicts every universal per-stage W_block<=C N m
on those genuine production images.

This disproves SC7's stage estimate, and the backtracking estimate SC10
that would imply it. It does not disprove SC's whole-word asymptotic
target: the adversarial input constructed here depends on the chosen
stage, and FD2/DR show that its expensive block leaves a much easier
actual state. Different stage witnesses cannot be added as if they were
one original input.
