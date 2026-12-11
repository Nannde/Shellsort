# A strict valuation row has costly explicit preimages of every held endpoint

2026-10-28. An exact periodic inverse-fiber theorem for a descending
valuation row. It extends WF's explicit reversed-block source to an
ARBITRARY numerical endpoint holding the current table. The basic
one-pass chain-fiber principle is classical and already used in project
section271; the specialization here is a commuting family of bounded
digit-block reflections for a NONdivisor row.

This does NOT preserve arbitrary earlier held gaps automatically. It is
not a uniform full-prefix cost/output factorization, a multirow lower,
or a small-fiber-risk claim.

## RF1. The row and the actual physical inverse permutations

Let H=2^h, B=2^t, M a dyadic divisor of B, and c odd modulo H. The
actual current gaps are H followed by

    g_j=H+(c B^j mod H), B^j<H,

in descending j. Let J be ANY subset of FULL radix-B digits. For
j in J put z_j(i)=(c^(-1)i mod H)_j mod M and define

    pi_j(i)=i+g_j(M-1-2z_j(i)).                  RF1

Adding g_j changes its digit coordinate by one. The map pi_j reverses
each consecutive M-key block of EVERY bi-infinite physical g_j-runner,
where the block boundaries are the phases z_j=0. It is an involution
of the integer line, has affine period H, and mean displacement zero
per H-period. In the mixed-radix coordinate it changes only

    z_j -> M-1-z_j,

without changing its upper M-block, any lower digit, or any higher digit.

For distinct j,k these permutations commute. Each changes only its own
subdigit, and its displacement coefficient is a fixed actual g_j.
Write Pi for their composition; explicitly

    Pi(i)=i+sum_(j in J)g_j(M-1-2z_j(i)).        RF2

## RF2. Every current-table-held endpoint has this exact actual preimage

Let Y be ANY distinct affine-periodic raw array of period H and slope
one, holding H and every current g_j. Its height can be arbitrary and
nonlinear. Define the one original prestate

    X(i)=Y(Pi(i)).                               RF3

The true complete current row sends X to Y. Its exact move fee per
H-period is

    W_row(X)=H |J|(M-1)/2.                       RF4

To prove it, reconstruct backwards from Y, undoing selected offsets
in ASCENDING j. At the step for j, every lower inverse pi_k already
used has k<j. Since g_j is divisible by B^j, it fixes the full lower
digit k and

    pi_k(i+g_j)=pi_k(i)+g_j.

Thus composing those lower inverses preserves the genuine g_j-order.
The current endpoint is g_j-sorted, and reversing its consecutive
M-key blocks is a valid exact g_j-preimage. Every block contributes
binom(M,2) true entry inversions, and no inversion crosses between
blocks. With H/M blocks per period this is H(M-1)/2 successful shifts.

For an unselected j, the same argument shows its endpoint is already
g_j-sorted, so its actual forward pass is inert. The H-order is also
preserved because every pi_k commutes with translation by H. This
accounts for ALL actual row requests and proves RF3--RF4 by reversing
the entire actual chronology. No intermediate input is substituted
without an exact compatible adjacent checkpoint.

The endpoint Y can in particular be rank-separated H-block copies of
ANY ordinary length-H permutation. Such a Y holds all gaps at least H.
RF3 then supplies a costly current-row preimage for every such endpoint,
while its actual later word still sees that chosen endpoint.

## RF3. The earlier-prefix condition remains a real restriction

For an old actual held gap G, the prestate condition is exactly

    Y(Pi(i+G))>Y(Pi(i)) for every i.             RF5

It does not follow from Y holding G: Pi need not commute with an old
gap in the rotated lower digit frame. Nor does the explicit cost RF4
prove that every old-held endpoint has an old-held costly preimage.
WP's original min-plus patch can impose those old orders, but then
its current endpoint is only coupled to Y, with a genuine conserved
defect. Quantitative future-cost transfer still requires its own bank.

For a rank-separated-block endpoint, |Y(i)-i|<H. RF2's displacement
can be as large as O(H|J|M). A trivial hard-envelope old-order guarantee
therefore needs |J|M=O(R) when the preceding anchor is RH. Taking
M=Theta(R) then permits only O(1) selected digits. Using all m digits
requires a sharper actual compatibility argument, not a silently free
uniform fiber theorem. Likewise the whole-word numeric-rank Lipschitz
bound can overpay a patch by a factor comparable to H.

## RF4. Finite meaning and its boundary

H is a saved SOURCE PERIOD, not the input length. Restrict the original
RF3 to a sufficiently long finite interval and rank it once. Its real
complete passes agree with the stated periodic history away from the
usual O(DT) physical boundary, with D the original height range and T
the actual pass count. Every key comparison and root scan remains paid.

An arbitrary finite endpoint at length N does not automatically admit
the globally defined pi_j without crossing its boundary. The theorem
is therefore stated for the exact affine-periodic inverse family and
its protected finite interior, not as an unproved all-N exact fiber
factorization. The companion audit separately executes a genuine finite
original and verifies that boundary-aware scope before a real final1.

The fresh independent audit constructs 60 arbitrary held endpoints,
including both arbitrary rank-separated blocks and nontrivial actual
row images. Their explicit inverse fibers execute 204 true complete
passes, verify 6,336 endpoint values and pay 10,032 successful shifts.
One literal finite N=8,192 source is ranked once, executes its real
row and final gap one, pays 69,463 shifts, 102,139 comparisons and
32,704 scans, and verifies 6,144 exact common-bulk endpoint values.
All checks completed with exit code zero. No full-prefix membership
or cost-to-go consequence is inferred merely from these current-row
fibers; RF5 remains the required earlier-order condition.

## RF5. Fixing the block endpoints gives an exact full-prefix fiber on all block endpoints

There is a stronger inverse family which DOES keep the entire true
rotating prefix on an important endpoint class. Let the physical ratio
be fixed dyadic R>=1024, choose M=R/256>=4 with M|B, and let the odd
unit recurrence be c_old=(rho-B)c at each smaller modulus, with
1<rho<B. No small physical gap or reduced old acquisition price is used.

Replace the full reversal of z by the endpoint-fixed permutation

    p(0)=0, p(M-1)=M-1,
    p(z)=M-1-z,   1<=z<=M-2.                   RF6

It fixes the two endpoints and reverses the whole interior. It has
Inv(p)=(M-2)(M-3)/2. Use the physical inverse maps

    pi_j(i)=i+g_j[p(z_j(i))-z_j(i)],
    Pi(i)=i+tau(u(i)),
    tau(u)=sum_(j in J)g_j[p(u_j modM)-(u_j modM)]. RF7

The same backward proof RF2 applies: this is a permutation inside each
consecutive M-key g_j-runner block, it changes only its own subdigit,
and distinct selected pi_j commute. Thus for every current-table-held
Y, the exact row preimage X=Y o Pi has fee

    W_row_per_H=H |J| Inv(p)/M >=H |J| M/16.     RF8

All selected digits are FULL B-digits. Every unselected digit, including
the possible partial top, has zero contribution to tau.

The endpoint-fixed choice changes the old-order geometry. At a full
digit's two outer endpoints u_j=0 and u_j=B-1, its contribution to
tau is ZERO. Consider adding or subtracting ONE nonzero base-B digit
term b B^l, 1<=b<B. The current digit's contribution changes by at
most 4HM because g_j<2H and |p(z)-z|<M. A possible higher carry/borrow
resets a string of maximal/zero digits to zero/maximal: EACH reset
changes tau by zero, because its endpoints both contribute zero.
Only the one final higher stopping digit can contribute, again at
most 4HM. Therefore for every phase, including top overflow,

    |tau(u +/- b B^l)-tau(u)|<=8HM.             RF9

For an actual old offset at depth k, its anchor is R^kH and its new
coordinate shift is (rho-B)^k B^l modulo H. Its signed magnitude
before modular truncation is less than B^k, so it has at most k
nonzero ordinary base-B digits. Apply RF9 to these digit terms with
their ONE common sign. For its genuine physical gap G>=R^kH,

    Pi(i+G)-Pi(i)
       >=G-8HM k
       =G-RH k/32
       >=31G/32>=H.                            RF10

Here R^(k-1)>=k for all k>=1, R>=2. Old anchors and old places B^l>=H
have zero coordinate shift, so RF10 also holds directly for them.
This includes the ENTIRE actual old prefix, however many frames it
contains; it is not a last-table-only assertion or a small-mass patch.
The same proof permits preselected varying odd multipliers lambda_l,
with |lambda_l|<B: their depth-k product has signed magnitude below
B^k and therefore the SAME at-most-k nonzero-digit property. No
constant-rho or common low-bit congruence is required by RF9--RF10.

Now take Y to be rank-separated H-block copies of ANY ordinary
length-H permutation y. If b-a>=H, Y(b)>Y(a), independently of y's
internal order. RF10 consequently proves

    X(i+G)=Y(Pi(i+G))>Y(Pi(i))=X(i)

for EVERY genuine earlier G. Thus the exact inverse source X holds
the ENTIRE earlier prefix, and that real prefix is inert on it while
retaining all its comparisons and scans. Its actual current row ends
at the specified arbitrary block endpoint Y and pays RF8.

The endpoint array Y is an integer bijection of Z, and Pi is a
bijection, so X is a genuine integer bijection as well. Any original
finite consecutive restriction can be ranked once without ties and
preserves all these strict earlier orders. Its current numerical row
agrees with the exact endpoint in its bounded-dependency interior.

This is a uniform FULL-PREFIX-compatible fiber for the class of
rank-separated H-block endpoints. It does not assert this compatibility
for arbitrary held nonlinear endpoints outside that class. Nor is the
finite whole-array endpoint automatically exactly Y at its boundaries.
The finite rank-separated central-block stitching and any recursive
whole-word consequence must explicitly retain those real boundaries.

Fresh RF5 audit:18,016 exact full-prefix phase orders,21,184 one-digit
carry/borrow-stop bounds, four full-prefix endpoint fibers and14 genuine
current passes, with1,256 moves. A B=4,096,R=1,024,M=4,rho=4,095
case uses the concrete parent-compatible P8 parameters and verifies all
4,096 prescribed endpoint values. Separate exact encoded-exponent
checks cover432 long carry/borrow phase bounds and672 old-depth
displacement inequalities without materializing their giant periods.

One literal finite N=262,144,H64,B8,M4,R1024 original executes its
entire nonvacuous last old table INERTLY, its real current row, and final
gap one. It pays137,235 moves,2,215,406 comparisons and2,078,207 scans.
At its actual row endpoint196,608 central raw values agree exactly
with the arbitrary prescribed block permutation;3,072 complete central
H-blocks have the exact consecutive raw rank sets, every outside left
key is smaller than all those blocks, and every outside right key is
larger. This verifies genuine global rank separation in the numerical
finite endpoint. All checks complete with exit0. These checks validate
the construction and its boundary interface; a recursive asymptotic
lower still needs the separate finite stitching/level-count proof.

There is a sharper optional finite guard. For RF6, let
A_p=max_z|p(z)-z|=M-3. The proof of RF9 gives the stronger bound
8H A_p per nonzero digit term. Thus ANY dyadic R>=16(M-3), with
M>=4 dividing B, already gives

    Pi(i+G)-Pi(i)>=G/2>=H.

The asymptotic M=R/256 choice above is a safe special case. This
sharper guard permits small exact recursive audits such as R16,M4.
The inverse-fiber theorem does not require P8's parent inequality
rho>=2R+3; if an audit also claims those actual parent certificates,
it must choose B,rho accordingly (e.g.B64,rho63 forR16). Choosing
B32,rho31 is a valid numerical inverse-family test but would not
certify that larger physical-parent premise.

## RF6. The inverse and carry-stop construction permits arbitrary units within the row

The current row need not have a common residue unit. Fix ANY gaps
g_j in [H,2H), one per selected valuation v_2(g_j)=jt, in descending
j, with the real H-anchor retained. Fix ONE odd reference frame c.
For a selected full digit d_j=B^j define the odd residue

    v_j=(c^(-1)g_j/d_j) mod M,
    z_j(i)=v_j^(-1)*floor((c^(-1)i mod H)/d_j) mod M.

The first expression means reduce c^(-1)g_j modulo H, divide by d_j,
then reduce modulo M; equivalently use its well-defined odd unit modulo
M. Along the actual g_j-runner, z_j increases by one modulo M.
Choose p_j fixing both residues0 and -v_j^(-1) mod M, and reversing
the ordered list of ALL remaining M-2 residues. This gives

    Inv(p_j)>=binom(M-2,2).

The physical map pi_j(i)=i+g_j[p_j(z_j(i))-z_j(i)] still permutes
consecutive M-key blocks in each actual g_j-runner. Its low-current
digit map need not fix higher coordinates, and the different pi_j
need NOT commute. The backward ascending-j proof of RF2 nevertheless
works unchanged: every already undone lower pi_k depends only on
the coordinate modulo M d_k, which a higher g_j translation fixes.
Thus every selected inverse is valid and contributes its true Inv(p_j)
per runner block.

The ordered total composition applies HIGHER pi_j first. Those higher
maps leave every lower z_k unchanged, so its total physical map still
has the exact SUM form

    Pi(i)=i+sum_j g_j[p_j(z_j(i))-z_j(i)].        RF11

Each summand is zero when its reference full base-B digit equals0 or
B-1, by the two deliberately fixed residues of p_j. Therefore RF9's
current-plus-one-stopping-digit bound, with the safe constant8HM,
still applies to the SAME total tau in RF11. The full-prefix guarantee
follows whenever every old depth-k generator's reference-coordinate
shift has at most Ak nonzero base-B digits, with one overall sign:
choose a dyadic M<=R/[256(A+1)] to retain the uniform old positive
distance bound. An integer update magnitude bound |lambda_l|<B^A
is one sufficient way to supply that support condition.

This corollary retains descending valuations but allows arbitrary
current odd residues at those valuations. It does not supply the
required bounded-complexity reference frame for an arbitrary historical
gap word, and does not permit arbitrary extra helper valuations or
within-row reorderings. RF5 and the root's GI proof can use their
original simpler common-unit construction without modification.

The updated fresh audit checks32 arbitrary-unit row fibers and3,712
prescribed endpoint values, with1,984 real shifts. It separately checks
17,920 reference-digit carry-stop variations and the EXACT equality of
the ordered physical composition with RF11's displacement sum. Different
pi_j need not commute in these tests; that stronger claim is never used.
All updated checks complete with exit0. The original RF5 source and GI's
common-unit word remain unchanged by this optional corollary.
