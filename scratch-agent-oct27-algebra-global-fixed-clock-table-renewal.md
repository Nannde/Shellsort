# Fixed physical clock table renewal: real shared acquisition costs O(Nh)

2026-10-27. Constructive continuation ofMR/PT and globalST. This removes
an unnecessary changingq-clock from the real positive-parent identities.
It is an actual joint acquisition improvement AFTER a first table is
held. The first-table prefix is still paid; no new complete worst-case
asymptotic bound is claimed. No frozen files or registry are modified.

## FC1. Keep the SAME physical clock in every table update

LetH=2^h be truly held, and suppose old actual orders

    H+p_v, v=0,...,h-1,   v2(p_v)=v,

are genuinely held, with0<p_v<H. Choose a NEW predetermined table r of
one residue per valuation satisfying the old PT tests

    r_(h-1)=H/2;
    2r_v=p_(v+1) modH forv<h-1;                           (FC1)
    (3r_v-p_v)modH in{0} union{r_w:w>v}.                  (FC2)

Execute only the complete passes H+r_v in DESCENDINGv, skipping a gap
only when it is genuinely already held or vacuous. No projection is
needed for these updates. Each new gap is a SINGLE real matching pass.

Proof. Write2r_v=p_(v+1)+kH, k in{0,1}. Its true2parent is

    2(H+r_v)=(H+p_(v+1))+(1+k)H.                         (FC3)

At the top it is3H. ForFC2 let its current higher residue be r_w, using
r_w=0 and the heldH when the test returns0. Write3r_v-p_v-r_w=aH.
The residues lie in[0,H), so a>=-1. Thus the true3parent is

    3(H+r_v)=(H+p_v)+(H+r_w)+(1+a)H.                    (FC4)

Every term is ACTUALLY held: old table, already completed current higher
valuation, and a nonnegativeHmultiple. The carrya=-1 uses noHterm and
causes no problem. Complete insertion preserves all these orders.

The previous MR/PT q_previous=2q-1 clock was sufficient but unnecessary:
for fixedq>=1 the same calculation has2parent(q+k)H and3parent(q+a)H,
which are nonnegative. In particular q=1 already has enough physical
H-slack. This closes the chronology without any ambientoldtail or odd-
parenthelper acquisition.

## FC2. Common-coefficient branches also cost only h single passes

For a common old tablep_v=c_old2^v modH, pick anyt in{1,...,h} and define

    c_new=(3-2^t)^(-1)c_old modH,
    r_v=c_new2^v modH.

The new2parent comes from the current higher-v table, because doubling
r_v givesr_(v+1) plus0 orH. Its3parentFC4 uses the old same-v entry and
currentv+t entry, since3r_v-p_v=r_(v+t) modH. Forv+t>=h that residue is0.
Thus these common-coefficient branches are legal even when they do not
satisfyFC1 (which is only the sufficient arbitrary-table scheme).

Special cases areidentityt1,reflectiont2,inverse-minus-fivet3 and
inverse-threet=h. All coefficient multipliers are odd; negative values
occur only in the modular equation, never as negative physical gaps.
Each transition costs at mosth real matching passes, so

    W_change<=nh/2,
    TOTAL_change<=3nh, scans_change<=nh.                  (FC5)

This improves globalST's arbitrary-c acquisitionO(nhlogh) for THESE
parent-compatible changes. It does not grant the same fee for an
arbitrary independently chosen oddc_new. The full actual old/near-gap
orders remain retained across repeated changes on the same originalinput.

## FC3. Valid long programs, first-table bill and concentration

Choose any fixed sequence of compatible tables before input. A finite
transition-graph path can be chosen as inPT3; the unit self-loop guarantees
viability when usingFC1/FC2. The top common-coefficient branch formulation
FC2 supplies other explicit paths without graph search. Execute every
selected row in chronological order at physicalclockH.

Once m changes are made, the total ADDITIONAL actual upper is3nhm,
with all scans included. Original repeated gap requests can be removed
because completed orders persist; the fee then only improves. Every new
actual output has the DEC certificate from each completed table, and its
old moments continue to contract. The arithmetic union of ALL old tables
may give a better joint stock; no new copy of an initialworst state is
introduced at a change.

The first full table is NOT free. It may come from an earlier actualMR/PT
prefix, or globalST's paid shadow acquisition from a proved softentry.
If its original cost ishlog(N/H), choosingm~h/logh cheap changes does not
remove that original term. A sub-log-squared completeprefix would need a
new joint first-table acquisition, or a growingpartial-table construction
that pays its remaining initial generators across these changes.

Inside each rowRG5 suppliesklog_2k/2 on any fixed original-key subset,
with arbitrary external transport. Across rows those supports may overlap;
FC does not automatically carry that entropy bound across time. Likewise
having many possible compatible tables does not prove spectral expansion,
conditional root independence, or a joint ordinarymove fee.

## FC4. Concrete constructive use and remaining positive task

A complete fixedword can first execute its paidH-runner sort and first
seed table, then perform the chosenFC changes, then a fully chargedSP
suffix from an actual retainedGaussian/variance certificate. This is a
legal all-input sorter for everyN, and comparisons/scans are represented
inFC5 and the initial/suffix costs. Its safe known bound remainsbaseline.

The useful new package is a stream of many actual seed-table renewals at
O(nh) each, whose roots share real parents at the SAMEphysicalscale. This
can amortize true root changes among macroblocks, replacing the previous
O(nhlogh) arbitrary-table-change price when compatible choices suffice.
The active task is to choose a short growingtable program that improves
the joint softstock enough to repay the original acquisition and the
complete finalsuffix. A theorem merely counting freebranches is not that
missing fee proof.

## FC5. Exact real-part gap of the uniform free-branch coefficient walk

Forh>=3 letU be the odd-unitgroup modulo2^h. LetM average translations
by(3-2^t)^(-1),t=1,...,h, and consider the reversible symmetrization
(M+M*)/2. Its nontrivial real-character gap is EXACTLY2/h.

For a multiplicativecharacter of exactconductor2^k,k>=3, comparet=k-1
and t=k. The latter multiplier equals3^(-1) modulo2^k. The former differs
from it by the unique nontrivial element1+2^(k-1) in the final reduction
kernel, which a primitivecharacter maps to-1. Therefore those two
character values arez and-z, so their combined loss
(1-Rez)+(1+Rez) is2. Every other loss is nonnegative. A character of
conductor4 instead distinguishes the multipliers at t1 and t2 and has
the same bound. These cases cover every nontrivialcharacter ofU.

Sharpness: use the real mod8 character withchi(-1)=chi(5)=-1. The t2
multiplier is-1 and contributesloss2; t1 is1, while everyt>=3 has
3-2^t=3mod8 andchi(3)=1, so all otherlosses vanish. Thusgap=2/h.
The lazy version[I+(M+M*)/2]/2 has gap1/h. These are finite group
identities, not FFT estimates. This does NOT give the hoped-forh/logh
full mixingtime; the elementaryspectral bound costsO(h^2) to mix the
2^(h-1)-elementgroup to fixedvariationdistance.

A useful narrower positive target is high-conductor ADDITIVEcharacter
sampling along actualFCpaths. The additivefunctionexp(2piikc/H),
restricted to oddunits, has multiplicativeGauss expansion supported on
primitivecharacters at its additiveconductor (apart from the small
conductor cases). Therefore the worst low-modulus multiplicative mode
need not control that particular observable. No uniformprimitive gap or
shortpath Fourierselection theorem is proved here. General prime-power
character-sum papers found in a primary literature search address complete
polynomial/rational sums, not this lengthh dyadic exponential progression;
none is imported as a missing theorem.

Even proving that coefficientwalk mixes would not itself control the
normalized additivegap of the ENTIRE table support: the characterH/2
sees only each table's singleodd(v0)gap, so weighting everyvaluation
uniformly forces additivegap<=2/h. A valid joint variancepayer must
concentrate appropriate weights on selectedoddroots or condition through
the actual quotient hierarchy. Every highervaluationparentpass still
contributes its actual scan to the acquisition bill.

Fresh FC literal checker completed46,976 complete actualhistories with
434,222passes,680,644trueparentchecks,285,700dense-tailchecks and95,342
seedfinishes. It actually pays the firsttable3powerkernel, then each
fixed-clockcompatibleupdate, thenordinaryH+r andfinal1cleanup. Totals
2,096,564moves,7,982,158keycomparisons,6,097,617scans. The checker and
audit share this note's scratchprefix. No shared or frozen file changed.
