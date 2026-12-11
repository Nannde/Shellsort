# Continuation through315: finite boundary closure and global risk geometry

2026-10-11. Root alone; no agent spawn/resume. User forbids furtheragents.
No Lean sources/high-school guides read. New proofs NOT Leanverified.
Registered proof/verifier/audit bytes FROZEN. Goal tool ACTIVE. Finalallword
optimalasymptotic UNSOLVED, retainPoonencomparisonslower
Omega(N(logN/loglogN)^2), PrattupperO(Nlog²N), moveslowerOmega(NlogN)187.
No update_goal used. Previousturn310–312 PROGRESS; THISturn313–315 PROGRESS.

All runs terminal, no watchedprocesspending. ExploratoryinlineDP all finished
withinexec, nojobsbackgrounded. Frozenverifiers313/314/315 complete.

## 313: all finiteN<=3q sharp same-source W/C

Files scratch-root-finite-three-level-deficiency.md,
verify_root_finite_three_level_deficiency.py,
scratch-root-finite-three-level-deficiency-audit.json.

q<h<2q,g=gcdh,q,0<=N<=3q. U=(N-q)+ +(N-2q)+,
D=min(g,(N-h-q+g)+)+(N-3q+g)+,A=(N-h)+ +(N-2h)+.
max_(Fixh)Wq=U-D,maxCq=U SAMEordinarysource. Fulltwo-passprefixmax
W=A+U-D,C=A+U SAMEoriginalsourceviaold271hchainreverse. Notlast1sortingword.

Scaleeachphysicalmodgclass: n_r unequal, localcoprimeq',h'. Classdeficit0
forn<h'+q',1forh'+q'<=n<3q',2forn=3q'. Secondstageupperbyfullrotation
P=h'+q' withinfinitearray; finalstageold312one-edgedeletionshortcut.
Classactivationcounts sum toD. FirstactivationN=h+q-g+1,second3q-g+1.

Attainercoprimescore_i=((i-v)*invh modP)modP, ranks by(score,i).
v=n-q whenn<P, v=n-2q whenP<=n<3q, v=2q-h whenn3q.
Shortregionallqchainsreverse. Middleexceptionaltwochain alreadycorrect,
loses1move butstill1comparison. Finalexceptionalrelative(0,2,1)loses2moves
butstill3comparisons. DO NOT extendmiddlev=q tofinal: (1,0,2) hasonly2C,
wouldnotattainbothmax. Oldhwrapsourcesoutofbounds, tiesonlydistanceP>
actualh/q/2q. gcdclassesdisjointrankintervals, mergeandreversefirstpass.

Audit27405finitecases,6648unequalgcdclasses,300largeq<=4096parameters,
1847390actualpositions;225independenth-listrankDP W/C/W+C maxima356874states.
Allpass. NoextensionN>3q claimed, extraoldgapsmaydestroysharpinput.

## 314: all-word rank-Lipschitz Mahonian risk correction

Files scratch-root-mahonian-risk-transfer.md,
verify_root_mahonian_risk_transfer.py,
scratch-root-mahonian-risk-transfer-audit.json.

Use307: ANYfixedword W,C differ<=1 whenswap adjacent NUMERICAL ranks.
InputCayleygraphdistancerank(x,y), NOT adjacentphysicalswaps. DistanceGF
aboutanycenterisMahonian M_N(s)=prod_j[j]_s. For L-LipschitzF,
Z_Q(theta)=sum_xexp(thetaF),K=maxF,
Z>=exp(thetaK)*M_N(exp(-thetaL)), K<=(logZ-logM_N)/theta.
W,C,proxyW+B L1; alphaW+betaC Lalpha+beta; fixedpassweights max_j(alpha_j+beta_j).

270ifE_wordZ<=exp(thetaB)Z0 thenexistsSAMEwordmax<=B+(logZ0-logM_N)/theta,
tailu extraexp(-u). InitialPhi<=A replaceoldlogN! term byH=logN!-logM_N.
Commonkernel mustnotdependonactualinput. No arbitrarynonuniforminputprior
volumeassumption. SharpWITHREALShellsortQ1moves: Inv(x)=K-dist(x,reverse),
M_N reciprocalidentitymakesequality. So onlyLipschitzgeometrycan'timproveit.

AtfixedN smallthetaH/theta->N(N-1)/4. Global bound
Nlog1/(1-e^-theta)-pi²/(6theta)<=logM_N(e^-theta)<=Nlog1/(1-e^-theta).
Atuseful270theta~(loglogN)²/logN subtraction~NloglogN vsNlogN crudeentropy,
LOWERORDER, noPoonen–Prattgapclosure/no smallmoment gate provided.

Audit940words,N<=6,323414actualinputs,1576652adjacentrankedges,7520integer
partitionbounds,10sharpQ1equalities,336Cayleyvolumes,24commonwordtailchecks.
Allpass.

## 315: sharp CHAIN-QUOTIENT Gaussian distance volume

Files scratch-root-chain-quotient-risk-volume.md,
verify_root_chain_quotient_risk_volume.py,
scratch-root-chain-quotient-risk-volume-audit.json.

Inputclass ONLYalllinear extensionsofDISJOINT knownincreasing lists lengths
m_r,totalM. Words colorsstable occurrence matching; intrinsiclegaledges swap
adjacentranksofdifferentlists. DistanceequalsfullKendallstablematching.
G_m(s)=M_M(s)/prod M_mr(s) Gaussianmultinomial, countS=M!/prodm_r!,
degreeKcross=(M²-sum m_r²)/2. For ANYlegalcenterx*,0<s<=1,
sum_(legal y)s^distance(x*,y)>=G_m(s). EqualityatcontiguousLISTBLOCKcenters.

Proofreindexpositionsbycenterranks, oldlistsstillincreasingpositions. Anyfull
assignmentz sorteachlisttolegaly. Everyactualinvertedlocalswapdropsordinary
centerInv>=1, hence dist(center,z)>=dist(center,y)+sumlocalInvz.
Sumspowers overallM!z, grouplegaloutputs: uniformlocalMahonianfiber factor
prodM_mr(s). Dividegivesbound. Blockcenterlocalswapsarephysicaladjacentin
centercoords, drops1 =>equality. Centerspheres NOT assumedidentical.

CRITICALGaussianhereDISTANCEVOLUME, NOTphysicalinterleavedcostE_(n,s)
from271! Alternatingtwo-listcenter volume1+3s+s²+s³,block1+s+2s²+s³+s⁴.
No Gaussian substitution foractualinversioncostpolynomial.

For fixedsuffixcostL-Lipschitz, F_Q=sumlegalinputs exp(theta cost),
maxcost<=(logF_Q-logG_m(e^-thetaL))/theta. Normalizedentropy
H_m=logS-logG=H_(M,L)-sumH_(m_r,L), eliminatesalreadyknowninternalorder
freevariables. Commonwordmoment existence/tail same314 withG. Extra
CROSSLISTARCSnotcovered: chain-sortoutputmayviolatearcs, can'tsmallerclass
retainGaussianboundunproved. Canrepartitiontotallistswhenappropriate.

309conditionalremainingcountpaths preciselyextensionsofremainingchainlengths
m_r; chosenlowrankcreditsunchangedbyremainingadjacentrank swaps, soremaining
suffixalsoLipschitz. Use308 actualfirstmax/suffixmax simultaneouscompatibility:
V_(h,Q)(I)<=H_h(I)+(logF_Q(a;theta)-logG_m(e^-theta))/theta forWorC.
Prefixcoststillpaid, buildingknownchainsNOTfree. hnearN/2 m_r2 quotient
logcorrectiondiffersbyhlog(1+s)=ThetaN, notleadinggapchangebyitself.
Stillno candidatesmallF_Q momentbound, nofixedwordmatchingtheorem.

Audit14lengthshapesinclunequal/empty,748centers/107388distancepairs,28sharp
blockequalities,2400actualsuffixriskbounds,80544directcenter-coordinatechain
sortinvdecrease checks. Allpass.

## Explorations THIS turn not registered / possible next direction

InlineDPcomparedmaxq-inversionsonFixhwithbestWHOLEhLISTBLOCKrankorder:
forN<=18,h2..6,q1..N-1allmatched; further50random N19..36,h2..6 matched.
Initialq<h<2q,N<=5q,h3..7 alsoallmatched. This hints at a weighted/runmerging
extensionofold138blockoptimality BUTNOTPROVED. Do not stateastheorem.
Unweightedglobalinv blockproof old138usesallpairs; hereonlysameqresidue
pairs weight, eachhlistvisitsqresidues, monotonicphysicalsign doesn't
automaticallygiveaveragedgain afterweightrestriction. Needanalyticproof or
COUNTEREXAMPLEbeforeusing. Possiblecompactmanylist maxplus route ifvalid.

Separatequotientvolumeexplorationcounts(2,2),(3,3),(2,2,2),(3,2,2),
(2,2,1,1) showedblockminimal at1/2; nowfullyPROVED315, notunfinishedsearch.

## Authoritative registration and next substantive task

Main315,ledger166,README/roadmapsynced. Aggregate174–315:493pairedunique
tags,512sourcehashesmatching,zerocontrols. DoNOT rerun313/314/315register
helpers. Nojobsrunning.

Nextglobalpositivegate remainscandidateHISTORY-SENSITIVE smallmoment or
analyticrank-surface/cyclemessageentrybudget thatPAYSprefixandusesONEword.
314/315transfercorrections are sharp atinformationlevelandloworderinrelevant
regime; don'titerate them asifalreadyanupperbreakthrough. Needextraactual
history/spatial/rankcoupling to controlF_Q. Or investigatelistblockweighted
property above for arbitrarylongnewchains, butavoidonlylocalconstantsasgoal
replacement. BaselinePoonenrequirescomparisonssuperNlogN; cannotrevive
O(NlogN)comparisonaspossible. Noagents,Rootcontinuealone.
