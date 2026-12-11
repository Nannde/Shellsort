# Root continuation through section384

2026-10-14. Latest authoritative checkpoint. Goal ACTIVE, no status
mutation. Previous379/380 and this381–384 turn are PROGRESS. Work
ALONE, no agents spawned/resumed. No concrete Lean/high-school guide
read. New results NOT Lean-verified.

Main scope: matching worst-case moves/comparisons over ALL legal
input-independent fixed gap words, arbitrary order/repeats/passcounts.
USER secondary: expected TOTAL O(NlogN) time on uniform random input
permutations. Keep both. Goal API cannot edit objective text; scope
extension frontREADME/roadmap and scratch-root-goal-average-case-addendum.md.
Never complete unfinished goal just to recreate objective text.

## Authoritative registration/process state

- Main through384, ledger235, README/roadmap synchronized.
- Safe aggregate scratch-root-sections-174-384-audit.json:
  723pairedunique tags,769matchinghashes,zero controls/mismatches.
- Safe check: python verify_registered_sections_root.py.
- ONE-SHOT registrations381/382/383/384 all SUCCEEDED. NEVER rerun
  them or earlier registrations. Registered sources/verifiers/audits
  and381 optimizer/output are FROZEN.
- Frozen standalone verifiers overwrite audits; do not routinely rerun.
- No385 exists. No process live. Solverdriver88482 terminalexit0,
  although its LAST d12case is unknown/timeout, notoptimal evidence.
- New UNREGISTERED real-support selector lab19341 completed16rows,
  terminalexit0. No process to resume. All finalproofchecks terminalexit0.
- Old amplitude3173/95166 remainterminated; do not restart old handles.
- Through380/378/376/374/371/369 checkpoints retain preceding results.

## Main baselines and candidate scope retained

Classic Poonen comparisonsOmega(N(logN/loglogN)²), PrattO(Nlog²N),
187unrestrictedmovesOmega(NlogN); matchingallwords stillOPEN.
WorstcaseNlogNcomparisons excluded, move-only allpassoptimum separate.
Balanced347support NlogNmoves excluded by371/372 evenreordered,
comparisonNB²targetstillunexcluded/noallinputupper. Original345/350/
353designsrejected; scalar367/368pricegatesBOTHfalse.

372 fullENTIRElargegaporders initiallyheld and preserved throughALL
completepasses =>ANYorder/repeats wholeW>=Inv/(2M-1), actualearly
smallfeespaid, largepassesW0/Cscanspaid. Differentinitialwitnesses
onlyMAX, NEVER SUMactualcostlowerbounds.
373support/scannecessary inventory notupper.374narrowclusters/375
midpointbands rejected bysameinput phasecorrelations.376genuinely
proves fixedscancriticalsupport canescape ALLbigtrianglefamily;
NOTactualupper/allsourcesafety/noaverageinputtheorem.

377 commonconeF exactfiniteInv=qG-B withexplicitboundary, ALLN
truncationbounds, nestedcuts/flowduals retainsimultaneouscompatibility.
ONEcentersallcyclicshift/Gsame, nooptimalityclaimed.
378 arbitrarymovingnumericp/L exactALLlength pairinventory, actual
periodicclassclosed butcommonFnotclosed. Finite/infinitehistory
restrictionsNOTidentical; keep345/348 boundarytransfer separate.
379 genericSTATICfull-large-orders sourcecertificate≤2commoncone
certificate+5N forM>=d-1, viaONEsharedhalfrounding; notactualhistory
simulation/zeroallowancesmallgcoverage oruniformrandominputlaw.
380 distinctliftgaps capceilN/d yieldsEXACTsamefinite rankarray/ALLword
fees andALLinitialpositivegapfullorders, range<N+d evendisconnected.
Completefiniteheightbound, NOTinfiniteGini bound or efficientoptimizer.

##381: jointfinite optimizer and set-distance constant approximation

Frozen scratch-root-joint-cone-optimizer-set-distance-approximation.md,
scratch_root_joint_finite_cone_optimizer.py,
scratch-root-joint-finite-cone-optimizer-lab.json,
verify_root_joint_cone_optimizer_set_distance_approximation.py, audit.

Optimizer encodes boundedintegerF/min0/ALLconstraints andEXACTfinite
pairthresholdobjective using378 periodcounts; thresholdsthat exceed
provedheightcapomitted. Strongconnect givesdiametercap, otherwise380.
Onlysat AND integerobjectivelower==upper reports are exact.10exact
reports independentlyverified (9smallfullenumerations/binaryfamily and
hugeN10^12/d8 diam1); ONEd12unknown retained/excluded. Noallinput
wordcostoracle/noefficientgeneraloptimizationclaim.

AnalyticfamilyE={d+1,..,2d-1} cone binaryrange1, Nqd actuallegalityq>=2:
finiteoptqfloor(d²/4), attainedonesFIRST; bestsinglecenterq(d-1).
ONEcenter canloseTheta(d), evenafterbestcenterboundary. Thisfamily's
M=d-1movementcertificateonlyO(N), notuniversalmovelowerimprovement.

Forstrongconnect directedmetric, P_A=dist(r,A), Q_A=-dist(A,r)
BOTHfeasible; negativeFROMorientationessential. ANYFmedianmu lowsA/
highsB bothsize>=d/2, oneofP_A/Q_B givesG>=G(F)/4. Fullfamily2(2^d-1)
sources approximatescompleteGini tofactor4, stillexponential. Nqd/
q>=D+1 alsofiniteInv≥fullopt/8 with377boundarypaid. Shortarrayor
disconnectedcase notcoveredbythat381finitecondition, see382.

Audit381:9connectedcones/8300ALLnormalizedFs/8300medianchecks/
3678setdistancevectors/16600literalInv. Disconnectedd8/19741finite
cases optN32=180.10exactsolverreportsALLindependentlyoptimum,1unknown
excluded.3actualhistories/74passes/56inertlarge/1606heldchecks/
2688moves/14007C.

##382: truncatedsets approximate EVERY finitecommoncone, constant factor

Frozen scratch-root-truncated-set-distance-all-cone-finite-approximation.md,
verify_root_truncated_set_distance_all_cone_finite_approximation.py, audit.

ANYcommonCayleycone costs>=0 includingzero/disconnected, N>=2d,
qfloorN/d>=2/mceilN/d. P_A=min(q,dist(r,A)); Q_A=-min(q,dist(A,r)),
∞cappedq. ALLconstraintsheld, originalFheightunrestricted. Truncated
GqΣmin(|Fdiff|,q), originalInv_N<=m²Gq/q. Candidatesheight<=q and
truefirstqd pair>= (q-1)*heightdiff/2, medianzero-sets count gives
ONEof2candidatesInv_N>=q(q-1)Inv_N(F)/(8m²)>=Inv_N(F)/36.
Wholeperiodfactor16. Completefamily2(2^d-1) givesfinitecapacityconstant
approximation WITHOUTdiameter/connectivity/heightmargin. SameM
Inv/(2M-1)certificatesretainfactor, allconstraintsincludingg<dkept.
IfM>=d-1 combine379 genericSTATIC≤72besttruncatedset+5N.
Stillexponential; samplingfewsetsnotguaranteed. Notalgorithmupper.

Audit382:63completefinitecones/5706feasibleFs/2754allsubsetcandidates/
23886constraints/5706median/5706allNratios.3realdisconnectedhistories/
30passes/12inertlarge/90heldchecks/574moves/1825C.

##383: exact Bernoulli-set inventory and deterministic mean attainment

Frozen scratch-root-distance-ball-expectation-deterministic-source.md,
scratch_root_distance_ball_source_selection.py,
verify_root_distance_ball_expectation_deterministic_source.py, audit.

IndependentpseedsetA, cappedheightH=min(q,dist(r,A)) orreverseFROM,
emptyAconstantq/noInv allowedexactlaw. Shared directedballsB_r(h)
giveE G=sumh/pairs[a^|Br|+a^|Bs|-2a^|BrunionBs|], a1-p. Actual
finiteEInv usesjointtails PrHr>=x/Hs>=y=a^|Br(x)unionBs(y)|, double
heightbreakpointdifferences and378realfinitepairfees. Eachresidue
<=d+1possiblelevels evenhugeq. ExactFraction implementation no2^d
sets/noqloopforfiniteobjective, polynomialarithops/explicitbitcost.

ConditionallyincludeI/excludeZ: avoidance0ifballhitsI elsea^|B\(IunionZ)|.
Nextchoicecurrentmean=pmeanYES+(1-p)meanNO; choosehigher branch.
dchoicesdeterministicONEsourceInv>=ENSEMBLEmean, allconstraints
held. This itselfNOTratio tobestsubset/fullcone; densityfixedmayfail.

DensebinaryE alldnonzero cost1: mean=(2q-1)binomd2 p(1-p), p1/2
good. Butzero-costshift2/d2k two sizekcomponents mean=b(1-b)(I+ +I-)
b(1-p)^k, bestsubsetmaxI. Fixedp1/2 mean/opt<=2^(1-k)→0; p1/k
repairsfamily>=3/16opt. Thiszero-costexample requiresactualimposedg2
(M<2 ifusing372), not379largegcounterexample. Randomsetdistribution
isdesignedSOURCElaw, neveruniformsortinginputexpectation.

Audit383:126ALLsubsetunconditional/126conditional/54ALLsmallternary
conditioning/126deterministicselections/1134orders,18densecalibrations
includinghugeN8*10^12,8densityfailures/8scalerepairs.3realhistories/
40passes/22inertlarge/366heldchecks/346moves/1959C. Verifier imports
ONLYNEWselectorundertest, referencescompleteALLsets+literalarrays.

##384: polynomial O(logd)-approx to COMPLETE commoncone finitecapacity

Frozen scratch-root-cayley-density-grid-finite-source-approximation.md,
scratch_root_cayley_density_grid_source_selector.py,
verify_root_cayley_density_grid_finite_source_approximation.py, audit.

ANYpositivefullperiodE givesCAYLEYcommoncone costs>=0, zero/disconn
allowed. N>=2d/qfloorN/d>=2/mceilN/d, t1+ceillog2d. Testdensities
p_j1/(2*2^j)/j0..ceillog2d; compute383EXACTfiniteensemblemeans, pick
maxmean andconditionaldeterministicchoiceONCE. Selectedsource has

    COMPLETEcommoncone optimum J*/(192t)<=Invselected<=J*,
    wholeperioddenominator128t.

This isTRUEfullsourceapproximation unlike383 arbitrarygraph/pchoice
guarantee. Polynomial arithoperations/bitslogN/gdata, noexpsubsets,
no efficientShellsortcostupper orallinputalgorithmclaim. Slow naive
implementation atlargeperiods mustbeacknowledged.

Proof halfcoverradiusL=#h1..q ballsizeb_h<=d/2; getdistanceorderstat
(floor(d/2)+1)thsmallestfrom0 cappedq,∞allowed, nohugeqiteration.
Eachlevelbelongs todyadicsizeB withB/2<b<=B, pickp1/(2B). Translated
balls allsameb, k_rs=|Bs\Br|<=b; a^b>=1/2/1-a^k>=k/(4B), exact
levelpair>=k/(4B). TranslatedmembershipSUMk=d b(d-b)/2 =>levelEG
>=d²/32. ONEof≤tclasseshas≥L/tlevels underONEdensity =>maxE G
>=d²L/(32t). Actualcandidatefirstqd finiteInv>=qG/4 =>maxmeanInv
>=q d²L/(128t), conditionalselectionattainsmean. NO SUMdifferentp
sourcecosts; selectONEclass/densitysharedoveralllevels/pairs.

L0zero-costreachable subgroup>half impliesALL/Fconstant/J*0.
0<L<q ballcost<=L withsize>half yieldsB+Bgroup, directedD<=2L,
ALLFheight<=2L, J*<=m d²L<=1.5q d²L. Lqpossibleunbounded
disconn usesphysicalJ*<=N(N-1)/2<=9q²d²/8. Comparemeans gives
192t universalfinitefactor;128t ifd|N. KeyCayleytranslationpremise,
NOTautomaticallyarbitraryresidue-dependentgenericgraphs.

SameENTIREE g>M certificateInv/(2M-1) approximatesbestcommonstatic
certificate192t. IfM>=d-1,379genericstaticcertificate<=384t selected
certificate+5N. A loguncertaintystillremainsforNlogNvsbiggerpolylogs;
M<d-1/periodthresholdchoice/non-inertprefix/actualtrafficoutside
initialheldlargeordermechanism stillreal. Smallselectedinventory
upperboundsTHISsourceclasscapacity192t, not algorithmactualcost.

Audit384:72completefinitecones/5715ALLfeasibleFs/5616fullseedsetprob
checks/1485translatedballpairs/126dyadiclevels/33halfcoverdiameters/
9zero-costcollapses.2hugeNbinarycases exactclosedcheck.3realhistories/
40passes/22inertlarge/366heldchecks/401moves/2020C. Newwrapper
explicitlyreusesfrozen383; referencesindependentALLFs/ALLsets/literal
arrays, nooldoptimizer/lab imports. Allparameterproofanalytic.

## Newly completed UNREGISTERED real-support setselector diagnostic

Readscratch-root-selected-set-real-support-laboratory-update.md,
driver/JSON sameprefix.19341 COMPLETE16rows/exit0. N256^6/saved376
experiment0supportDATA, periods8/12/16/24,densities1/d and1/2,both
orientations. EveryONEselectedsourceALLg>=dconstraintschecked,
exactfiniteinventory/trace/rationalMlower stored, giantarraynotbuilt.
Besttested vsbestONEcenter certificateW/N:
d8 11.0673076922989 vs11.0673076922990;
d12 4.88095238094946 vs4.88095238094946;
d16 9.66379310343381 vs9.66379310343392;
d24 3.21481481481230 vs3.10740740740504.
Tiny8/16differencesboundarynotfloatproof.24actualimprovement.
Differentperiods/inputsONLYMAX. Thislabran BEFORE384 fullgrid and
DIDNOTexecuteitsallO(logd)densities; do NOTattach384guaranteeto
these2densitydiagnostics. Saved376support notindependentlyALLperiod
good, noallNexponent/allinputupper/optimalsetclaim.

EarliernontriangleONEcenterlab9periodsN256^6 COMPLETE80727exit0;
d131072lower62.9349N etc notoptimalcone/allsourcetheorem. Earlier
spreadband21words/126histories/4230passes/427398397moves/
2190375511C+198periods/59592chars allCOMPLETE; scopes through380/376.

## Next meaningful action toward FULL objective

Actualcapacity search progressed fromONEcenters (canloseTheta(d)),
throughcompletejointfiniteoracle, tostructuredconstantfactor subsets
andnowPOLYNOMIALlogfactor selectorforALLcommonCayleycones. Do not
keepconfusingstaticcapacityapproximation withalgorithmupper. A true
upperneedsallactualinputs/prefixfees/historyranktraffic/boundaryterms,
oruniversallowerneedscommoninitialsource overALLlegalwords beyond
theknowninitialheldlargeorderescapes. Finalmatchingnotachieved.

SpecificNEXTcandidatework (NOTperformedyet): apply384fullgrid to
actualphase-diversesupports atappropriatelargerperiods/thresholds,
orprove support-specific ballgrowth/control globalactualtraffic.
Current naive383distance-tailquery O(d^5) anddconditionalqueries
tooheavy forgiantperiods; optimizewithprovedaggregation ratherthan
startunboundedruns. Cayleyballtranslation cancompressunconditional
means, butfixedinclude/excludebreaksymmetry; paythatstate.
No385exists, no newfastimplementationstarted orclaimed.

379 genericstaticcompression+384 permits approxcompletecertification
up tologlossforM>=d-1; doesNOTeraseactualmovingresiduep/finite-infinite
historyboundary378. Zero-cost/smallg constraintskeepfullE, nofree
divisor removal. 357jointpaidpotential/reprice and306+rankinterfaces
remainavailable; false367/368scalar gates notopenagain.

SecondaryaverageTOTALNlogNremainsOPEN. DesignedBernoullisource law
orcanonicalparameterlawisnotuniformpermutations; needcorrectinput
masses/conditionalexpectationactualstatepotential. Knownfirsth
Omega(N/logN), laterarraysnotfreshuniform. Scancriticalmain supports
withsuperNlogNscans cannotanswersecondaryTOTALtime question.

No completion/blocker audit passed. FullgoalACTIVE.
