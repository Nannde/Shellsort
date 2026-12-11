# Root continuation through319

2026-10-11. Previous goal turn PROGRESS: registered317/318. This turn PROGRESS:
registered319, new all-arity merger comparison theorem and exact finite bridge.
GoalACTIVE, final unrestricted Poonen–Pratt matching NOTSOLVED. Workalone,
no spawn/resume agents. Chinese commentary. No new Lean verification.
Frozen notes/verifiers/audits remain immutable; corrections append new notes.

Read through318 checkpoint for316/317/318; new319 authoritative below.
IMPORTANT319 extends318, not new unrestricted strongercomparisonlower.
All-fixed-word standard comparisonbaseline Omega(N(logN/loglogN)^2) and
Pratt O(Nlog²N), unrestricted moveOmega(NlogN) already187. Averagequestion
wasansweredbrieflyand DIDNOT changeworst-casegoal.

## Corrected prior-state lookup: don't repeat first-hit experiments

Through318 checkpoint's freshM<=17 search is redundant with MUCHSTRONGER
old results that summary omitted. Consultmain278,281–284 if pursuingmoves:
278exactfirst-exceedance P_k([q]+v)=(k-H+1)q-T-1 plus twohard D1suffixinequalities.
281max-plus retained history envelope H(s), terminal movedomination deletesp−2
nonterminalpasses, proven fixedlevel capacities0..4 viacompletecertificates.
282criticalprofile rigidity and recorddeficits1..5.
283/284completebackwardcertificate capacity5, firstrecord6deficit321, allword
two-sorted moveoptimum EXACT forN<=1539 (m<=769); atN1540 stillunknown.
No universalallheightcapacity or move-optimumasymptotic proved.
DO NOTrerun lowM brute forceasprogress. No relation firsthit(k+1)<=3firsthit(k)-1:
actualword(13,5,1) iscounter. Gateis278specificsuffixinequalities, notvagueprofile.

## 319 NEW: all-k uniform Omega(NlogN) comparison merger lower

Files:
- scratch-root-periodic-merger-signed-transport.md
- verify_root_periodic_merger_signed_transport.py
- scratch-root-periodic-merger-signed-transport-audit.json

TheoremforALLk>=2, sufficientlylargeN, uniformabsoluteconstants:
beta_(k,C)(N)>=cNlnN. For FIXEDk, upperviaold287 andpowers(k+1)
O_k(NlogN) =>Theta_k(NlogN). GrowingkupperNOT asserted; k>=N isallinputs
andstillhasstrongerPoonenlower. Moves-only/averageNOT solved.

Proofusesaffineintegerbijections and numericalkeyidentities, notchainlabels:
inversepositionsp_(a+k)=p_a+k, distinctp_a modk, D=max|p_a-a|.
Rawkeyarrayx_(i+k)=x_i+k, actualq inverted swaps preserve |key−position|<=D,
q>=2D inert. Standardizefinitearray onlyAFTERproof; raw D needn'tbe
standardizedrankdisplacement.

Intrinsicinfiniteqsort via odd-even q-adjacent layers R=2ceil(2D/q)+4.
Everybinarythresholdmixedwindowlength<=ceil(2D/q)+2, surrounding bits0/1
prevents crossing, R layers sort allthresholds. Foractiveq<2D dependency
radiusRq<=16D. Finite chain same comparatorlayers output/moves equal insertion.
Intrinsicoutputunique viafinite thresholdcharge:
c_r(t)=sum_(i≡rmodq)(1{x_i<t}−1{i<t}), nonzeroonly[t−D,t+D].
keya'soldp_a hasr=p_amodq, p'_a=r+q[floor((a−1−r)/q)+c_r(a)+1].
Translationequivariance restoreskperiodicity atcompletepass (intermediatelayers
periodL=lcm(k,2q), not necessarilyk). Sum_(a<k)(p_a−a) preservedviaLperiod
net charge0. Ifinitialcharge0, finalgap1 outputidentity.

Wq^infty=sum_(i0..k−1)sum_(j>=1)1{x_i>x_(i+jq)} integerperperiod inversion
density. Fullsortingnetwork perLperiod swaps=(L/k)Wq∞; eachkeynetdisplacement
d_a=(p'_a−p_a)/q integer, sum_(a<k)|d_a|<=2Wq∞. Neverequatenetgross.

Fixedword p=#passesq<=N/2, D=floorN/[128(p+1)], assumek<=D.
Finite restriction and SAMEinfinite orbitagreeinneraftereachpass; activepass
expands boundaryA by16D, atmostpactivepasses. Deepinversionpairspan<2D,
completekperiodleftendpointcore[A+2D,N−A−2D) allrealfiniteinversions.
Wqfinite>=((N−2A−4D−k)/k)Wq∞>=N/(2k)Wq∞, since2A+4D+k<=N/4.
WholeSAMEsource Wwfinite>=N/(2k)K, K=sumqWq∞. No source switching.

M=floorD/k,J=floork/2, p_a=a+kz_a withpairedz_(2r)=−z_(2r+1) in[−M,M],
oddlast0, charge0. B=(2M+1)^J distinctINFINITEwindows. RawrestrictionsFixk.
Alllegalfinitewordscontain1(singleadjacentinversionfixedallq>=2), so
infinitewordendsidentity. Retainnumericalkeya'snetdigitsallstages,
p_initial,a=a−sumq_i d_ia uniquely reconstructs window. Largeq>=2D allzero,
dimension<=kp, l1<=2K*. ThusB<=D_(kp)(2K*)<=2^(2K*)3^(kp).
TakeK*maxwindow ACTUALfiniteinput: C>=NK*/(2k) andC>=Np/2 SAMEsource.
=>C>=N J/(2kln12)ln(2M+1)>=N/(6ln12)ln(2M+1).
InfiniteBcount NOT wronglytreatedfiniteinputentropy; finite payment bridges
eachinput'srestriction, evenif standardizedinputs weren't distinct.

Uniformcases: k<=sqrtN, p>=lnN scanOmegaNlnN;
k<=sqrtN,p<lnN ->M>=sqrtN/[128(lnN+1)]−2, logM~.5logN, boundOmegaNlnN.
k>sqrtN genuineFINITE ordinarypermutations(k!)^floorN/k from independently
permutingconsecutivephysical/rankblocks, everykchainincreases; decisiontree
entropyOmega(Nlnk)=OmegaNlnN. k>N N! inputs. UniformN0independentk,word.

Fixedkupper old287: q descendingpowersb=k+1, eachqchainretainedlocalk from
originalksorted, localb frompreviousbq (topvacuous). Wq<=N(k²−1)/6,
Cq<=N(k²+5)/6, O(log_bN)passes. Explicitgrowthinkkept.

## 319 completes odd/ragged-barrier consequence

Purecompletedbarrier recursion nodearity2<=k<=n, prefixONLYkgaps andtruly
sortallkchildren, thenmergerFixk. Childsizesfloor/ceil n/k; leavesindividualkeys.
271cost/outputindependence gives ACTUALmax Bnode=sumchildrenB+bnode,
bnode>=c nlnn from319. Allchildrenlift parentranksets simultaneously.
Delta_N=maxln(2k_v) overnodesn_v>=sqrtN. Eachpathlogsize drops<=ln(2k_v),
so>=lnN/(2Delta_N)topnodes eachlogsize>=.5lnN. Doublecount Nleafpaths:
sumv n_vlnn_v=sumleaves sumancestorslnn_v, =>BrootOmega(Nln²N/Delta_N).
No actualrandomizedalgorithm, weightingonlycounting.

Thuspolylogarity oddOREVEN lowerOmega(Nln²N/lnlnN), uniformlnk(n)=
o((lnlnn)²) alsoomega Poonen matching. Someverylargearity necessarywithin
purefamily, not everylayer and not sufficiency. Nonmultiplemixingbefore
barrier violateshypothesis; §277stillcandidateevidenceofbenefit.

## Verification / authoritative registration

16380allbinarywindows/phaseslength1..12;1680intrinsicpasses;
240independentparallel/insertionchecks;1680finiteinteriorwhole-historychecks;
1464actualcoredensitychecks;240actualfixedwords arbitraryorder/repeats/even;
60signedcodefamilies/1940distinctwindows incloddk3/5/7/9/11 passed.
Proof is generalbinarylocality+transport+code, finitechecksvalidateinterfaces.
Main319,ledger170,README/roadmapsynced.174–319audit509paireduniquetags,
524hashesmatching,zerocontrols. No tools/jobsrunning.
scratch-root-register-319.py ONE-SHOT nonidempotent, DO NOTRERUN.
Allfrozen319sources nowimmutabletoo.

## Next meaningful work

Generalperiodicnettransportcoding yieldslogNlower butalonecannotmake
Poonenlog²: dimensionkp paysscan/move tradeoff, differentperiods/sources can't
beaddedwithoutactualcompatibility. Toimproveglobal matching needmulti-scale
sameinputperiod/rankoccupation oractualprefixrisk/deficiency potential.
318/319eliminate entirepurebarrierpolylogaritytarget, includingoddescape.
Viablepositivesareactualnonmultiplemixingbeforecompletebarrier orlargearity
withpaiduniformbudget. 306markedrankpaths/309conditionalrisk stillexact,
315distancevolumeonlydisjointchains,316whole-suffixblocksloseThetaNlogN.
Do not turnmorelocalsharpconstants orrepeatedsmallcapacities intofinalgoal.
