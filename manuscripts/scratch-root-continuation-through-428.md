# Root continuation through section428

2026-10-15. Supersedes through427. Previous goal turn PROGRESS: proved
an ALL-entry exact static block-rounding theorem for equal old chains,
with an all-N padding enclosure and a bounded exact ordering oracle.
Goal ACTIVE, main and secondary OPEN. Work ALONE; no agents. Do not
read concrete Lean source or high-school guides. New result not Lean-
verified; no world-priority claim.

## Authoritative frozen state

- Main through428, ledger279; README/roadmap synchronized.
- Safe aggregate scratch-root-sections-174-428-audit.json:848 paired
  unique formula tags,923 matching hashes,zero controls/mismatches.
- Registrations through428 all succeeded. NEVER rerun registrations.
- Registered notes/algorithms/verifiers/audits/labs frozen. Standalone
  verifiers can overwrite frozen audit JSON; do not routinely rerun.
  Safe aggregate: python verify_registered_sections_root.py.
- No429 drafted/registered, no live process. Final verifier428 session
  96135 completed terminal0. Earlier sessions50265/9428 also terminal0.
  An exploratory comparison search72938 finished terminal0. Registration
  and final safe aggregate terminal0.

## Preserve full goal and preceding model corrections

Main: matching worst-case moves/comparisons over ALL legal fixed input-
independent words, arbitrary ordering/repeats/pass counts. Poonen lower
and Prattupper still unmatched, arbitrary-pass move optimum separate.
Secondary USER direction: uniform-random-INPUT expected TOTAL O(NlogN),
including moves/comparisons/scans. Goal API cannot edit objective text;
persisted scope is goaladdendum/frontREADME/roadmap. Keep ACTIVE.

See through426 for the USER-requested423/424 audit. Their local formulas
valid; band closure is not full sorting.425 proves SAME growing source
reverses local acquisition loss after actual1suffix.426 proves two
complete words have both-sign input witnesses, so neither dominates.
423 correction of422 totalupper remains: must add actual acquisition
excess E_A; old scan/basis-only statements valid. No uniform-image
reset421; randomWORD!=randomINPUT.

427 valid actualcomparisoncompletion interface remains:
F=Inv+N-globalrecords=C1, actualcrossingbonus B, chainrecordsR_g:

    globalRpre-globalRpost <= B+R_g-g;
    K_g=2B+R_g-g+Rpost-Rpre>=B>=0;
    C_g+Fpost=Fpre+(N-g)-K_g;
    C_(P,1)=Finitial+scan(P)-sum_actualK.

This is not a cumulativecredit bound; Finitial can bequadratic. Need
ONEfixedword/ALLinput cancellation and scans, or a common lowcredit
source for a universal lower. Do not repackage the identity as a solution.

##428 exact static block extremizers on equal old chains

Frozen:
- scratch-root-equal-chain-synchronous-block-rounding.md
- scratch_root_equal_chain_block_oracle.py
- verify_root_equal_chain_synchronous_block_rounding.py
- scratch-root-equal-chain-synchronous-block-rounding-audit.json

N=hL,entry ALLhsorted. Increasing lists A_r(k)=x_(kh+r). Nonnegative
physicaldistanceweights lambda_d define STATIC E=sum_i<j lambda_(j-i)
1{x_i>x_j}. For each heightk, sort old lists by representatives A_r(k)
and give each whole list a consecutive rankblock of lengthL, forming
ordinaryhsorted b^(k). The sameheight average satisfies

    E(x)<=1/L sum_k E(b^(k)).

Thus max_ALLhsorted E equals max over h!blockorders. This proves the
equal-length case of the single-next-pass block question left open316/
317, using a new interval averaging proof instead of invalid runmerging.
No claim of worldfirst extremal method.

Key allsizeproof: for two increasing lengthL lists A/B, sameheight
orientation set S={u:A_u>B_u}. A shifted diagonal inverse A_i>B_(i+c)
forces everyu∈[i,i+c] intoS. Runs lengthsell_j then give

    n_c<=sum_j(ell_j-c)_+ <=(L-c)|S|/L.

In blockrounding that distance diagonal has L-c potentialpairs and
inverts with probability|S|/L. Apply bothphysicaldirections of each
oldchainpair, multiply nonnegative distanceweight, sum SAMEk. No
independent perrank/pair/gap extrema. Sameoldchain inversions arezero.

ONE actual targetgapg haslambda_d=1{g dividesd}, so exact conditional
nextpassMOVES maximum attained at blocks. Nonnegativeweighted sums
of W_g can use same theorem ONLY at SAME entry, not successiveoutputs.
Comparisons' record terms and exponentialrisk do not follow from this.

## Exact finite ordering oracle

M_rs=weightedphysicalpaircount firstoldlistr/secondoldlists, diagonal0.
Forr<s, M_rs=sum_c0..L-1(L-c)lambda_(ch+s-r),
M_sr=sum_c1..L-1(L-c)lambda_(ch-s+r). Low-to-high blockorderpi costs
sum_a<b M_(pi_b,pi_a). ExactALLentrymaximum:

    V(empty)=0;
    V(U)=max_r∈U[sum_s∈U-r M_sr+V(U-r)].

NEWsafe oracle optimize_equal_chain_energy(N,h,distance_weights,...)
uses NONNEGATIVE INTEGER weights, O(h²2^h)arithmetic/O(2^h+h²)memory,
matrixconstruction O(h*nonzeroweights),bitcostextra. Chain/state/addition/
matrix limits return UNKNOWN with NOvalue/claimingorder. No runtime
filewrites; safe toimport. It is exponentialinh, notefficientallNsolution.
Witness compactformula x[kh+r]=L*rankOfBlock(r)+k.

Forh<N/L>=2, reversal inside eachhchain of an attainingentry gives a
common actual original: firsthpass W=C=U_h=hbinom(L,2), outputattainer.
Thus exact max_original W_(h,g)=U_h+M_g. Safe comparisonenclosure is
U_h+M_g<=max C_(h,g)<=U_h+M_g+N-g, not exactC compression. This
uses271/317reversecompatibility only on the FIRSTpass, notlaterreset.

## All-N padding with explicit charged error

N>=h, N'=hceil(N/h),delta=N'-N<h. Append delta largest increasingkeys
to an actualhsortedentry, giving equalchains, no extra initialweighted
inversions. Extendweightsnonnegative (newdistanceszero allowed). Apply
rounding, remove appendedphysicalpositions andrankcompress. Trimmed
outputs are ordinaryNpositionblockentries of properunequaloldlengths.
Removedinversepairs all have SECONDendpointj>=N. IfT_N isoriginal
blockmaximum and M_N trueALLentrymaximum, then

    T_N<=M_N<=T_N+A_padding;
    A_padding=sum_j=N..N'-1 sum_i<j lambda_(j-i).

ForONEtargetg extenddivisibilityweights unchanged: A_padding=sum_jfloor(j/g)
<=delta floor((N'-1)/g). For g comparableh,errorO(N). Staticproofonly,
no dummyphysicalslots in actualalgorithm. Exact unequalchainblock
attainment remainsOPEN here; this only gives a safeadditiveenclosure.

## Verification and finite exact acquisition calibrations

Audit428:134142 complete two-listdiagonal inequalities,4386 ALLsmall
oldentries/36524roundingchecks,350 independentALLentryrankDPmaxima
with2342644states,250 allblockpermutationmaxima,260 SAME-originalpaid
two-passattainers,220largerweightedroundingcases,511unequalALLentry
enclosures/2024literalremovedpairbounds/60weightedpaddingcases,
4UNKNOWNchecks,3invalidmodelrejections,1oldsequentialcounterexample.
All pass. Allsizeproofintervalruns/padding, notfiniteextrapolation.

For retainedq,targetq+1,N=Lq, boundedexactoraclecertifies move maximum:
 (L,q): (2,3)2,(4,4)14,(4,5)20,(4,6)26,(6,6)55,(6,7)70,
        (8,8)140,(8,10)196,(10,12)375.
Attaining order isdescendingresidues, agrees424profile onthese9cases.
No analytic allq formula or generalcomparisonmaximality proved.

## Boundaries and next main work

Extra retainedconstraints: Fix(actualprefix)subsetFixh; blockrounding
still supplies a relaxedupper but witnessmayviolate extraorders. Do
not claim sharpness for strongerentryclass or free acquisition there.
Signed/location-dependentweights not covered. Worstinputextremizer
is NOTuniformINPUTlawor riskmass. Averaging overheightconstructs an
inputwitness, notrandomWORDalgorithm/deterministicwordselection.

The sequentialsuffix boundary316 survives EVENequalchains: N6,h2,
Q(3,1), blockmaxmoves4 but ordinaryentry(2,0,4,1,5,3)actual5. Never
compress a wholeQ tooldblockorders fromthisstatic theorem.343 says
evenexactstage maxima canoverpricecandidate; witnessescanchange.
Next realadvance must connectactualprefixacquisition/residualtraffic
acrossscales or prove analytic matrixordering bounds for growingh,
without summing independentstageextrema as onecost.

Unregistered in-memory comparisonsearch throughh2..6,L2..5,(L+1)^h<=60000
found no singlepasscomparisonblockcounterexample, but provesNOgeneral
comparisoncompression and isnot used as a theorem. Process72938 terminal0.
No needrestart. 428is a positive staticALLentryreduction, notfinalmatching.
Main andsecondaryunfinished, no blocker andno statusupdate appropriate.
