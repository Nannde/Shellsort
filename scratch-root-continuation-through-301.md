# Continuation through301: arbitrary residues with a separation gate

2026-10-11. Root only; no spawning/resuming subagents. User explicitly
requires independent work. No running jobs. Long-term goal ACTIVE;
unrestricted worst moves/comparisons optimality remains unresolved.
Poonen lower vs Pratt upper is the comparison baseline. New results
not Lean-verified; no Lean sources/high-school guides should be read.

Previous turn PROGRESS: general cycle reverse construction, finite
envelope lemma, actual histories and registration301.
Main301,ledger152,allthreeindexes synced. Aggregate174-301:
447 displaypairs/unique tags,469 matching hashes,zero controls.
Registeredproofsourcesimmutable;correctionsnewnotesonly.

New files scratch-root-mixed-residue-inverse-blocks.md,
verify_root_mixed_residue_inverse_blocks.py,
scratch-root-mixed-residue-inverse-blocks-audit.json.

Theorem: arbitraryperiodr>=2,increasingeffectivegapsqj,
mj=r/gcd(r,qj)>1,Dj=sum_i<j(mi−1)qi. Ifqj>2DjforEVERYstage,
thenoneactualr-sorted(andthereforer²-sorted)sourcegiveseachstage
atleastN(mj−1)/4 whenN>=16L D_L. Entireworddescending.
Fixedwordsourceasymptoticdensityexactlysum(mj−1)/2;notclaimedworstsharp.

Inversemapforq: g=gcd(q,r),m=r/g,h=q/g,u=i modg,
s=h^(-1)((i−u)/g) modm,
Tq(i)=i+q(m−1−2s). Reversesm-siteqchainblocks, involution,
commutestranslationr. X0identity,Xnext=Xprevious composedTq;
sup|Xj−id|<=Dj. qj>2Dj makesreferenceXj qjsorted, soforwardqpass
restoresXj. Worksanyarbitraryresidues andnoncoprimecycles.

Finitelemma: initialnumericaldisplacementenvelope|x_i−i|<=D preserved
byEVERYcompletegappass (orderstatisticsmonotone, sandwichi±D).
Thusinversionspan<2D,actualtokenpassdisplacement<=2D. Ifreferenceand
finiteagreeon[B,N−B),outputagreeon[B+4D,N−B−4D). B<=4D(k−1).
Fullreverseblocksinsideoldcoregiveperpasslower;N>=16LDpaysboundary.
Anyextra rmultipleinertbyretention;extra gap>2D inertbyenvelope.
OtherinsertedpassesNOTallowedwithoutproof.

Sufficientseparationqnext>=2r q (sumgeometric). Ifallgapsunitmodr
(coprime,NOTnecessarilyresidue1) andratiosin[2r,Cr] fixedC>2,
L~logQ/logr,D<2rQ. ForN>=32LrQ lowerOmega(NrlogQ/logr).
ChooseQ~N/(large*rlogN)forpolylogr toretainlogQ~logN;
thenstilltoolargeforthecriticallocalmergertargetr²~logN/loglogN.
IMPORTANT:ENTIREeffectivewordmustsatisfyseparation. Cannotextractsparse
subsequencefromarbitrarywordanddiscardinterveningeffectivegaps.

Audit702windowstages(477coprime225noncoprime),6finitehistories,
18activepasses,36inertinsertions,360768coreequalities,
530784envelopesites,1311555actualmoves. Oneinitialtestgap405atperiod9
wasineffective(rmultiple);correctedto408beforeregistration.
Nochangeinconditionsordiscardedcounterexample.

Next truegap: densearbitraryresiduehistories. Thesupdisplacementbound
doesnotcertifyreversepreimageswhenqnextisconstanttimesqandrgrows.
Couldlookfornewuppercontrolorcompatibleadversarythroughallactual
interveningpasses. Prior301notall-wordlower. Avoidjustrepeatinganother
scopedno-goascompletion;goalstillfullmatchingbounds.

Possibleunprovedanalyticdirection: forcoprimeq, Tqreflectiononphysical
residuesisi -> -q−i modr; allinversewindowdisplacementsare sums
of cyclic sawtooths evaluatedat±i+shifts. Cantrackexact differences
instead ofsupnorm. Onidentity afterone reversal, qnextsortedness
requiresqnext>2q*(q^(-1)qnext modr) fornonzeroresidue; arithmetic
mayenabledensercompatiblehistories. Notyetwrittenorverifiedasnewtheorem.

Do notrerunone-shotregistrationhelpers;continueRootalone.
