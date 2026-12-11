# Continuation through312: nondivisor risk matrices and sharp three-level loss

2026-10-11. Root alone; no agents spawned/resumed. No Lean-source/high-school
guide reads. All NEW results NOT Lean verified. Registered proof/verifier/
audit bytes frozen. Final unrestricted all-word optimum UNRESOLVED; retain
Poonen comparison lower Omega(N(logN/loglogN)^2), Pratt O(Nlog^2N), registered
arbitrary-word moves lower Omega(NlogN)187. Goal remains active, no status
update tool called. Last turns substantive PROGRESS, no impasse.

This turn completed310/311/312. All tests terminal; no processwatch pending.
Exploratory inline DP session10115 finished. Verifier sessions24675,54795,
11404 all finished (last11404 is final312 audit including maxcomparisons).
No unfinished jobs need restarting. No further agents allowed.

## 310: fixed-output nondivisor cycle transfer and its boundaries

Frozen files scratch-root-nondivisor-cycle-risk-transfer.md,
verify_root_nondivisor_cycle_risk_transfer.py,
scratch-root-nondivisor-cycle-risk-transfer-audit.json.

Prior: Report29 explicitly proposed G_(h,q,y) transfermatrix,271 has scalar
divisor/gcd-barrier closure and nondivisor output nonuniformity. New310
implements arbitrary single nondivisor transition from TRUE scalar density
A on Fix(h). Newq-chain inversepermutations are states, sizeD_r=l_r!<=L!,
L=ceil(N/q). For fixedq-sortedoutputy, oldh arcs only coupleqresidues
r to r+h modq; all finitephysicalarcs included. B_r(s,t) checkscompatibility,
K_r=X^w(s)Y^c(s) B_r, with ACTUAL insertion comparisons. Then
R_(prefix,q)(y)=A * product_cycles trace(product_r K_r).
Cycle decompositiongcd(h,q). Selfcycle DIAGONAL same state; two-cycle keep
BOTH directional factors. q>=N identityseparately. q|h recovers271 E.

Arithmetic constructionO(ND²), matrixproductsO(qD³); fixedL polynomial even
ifh large. Coefficientpolynomial costs/bitlength still count. Max-plus version
givesexactprefixmax CONDITIONAL ON SAME y (uniformprefixA degree plus local
max). Positive vectors u_r with K_r u_next<=b_r u_r certify G<=prod_C
(D_start product_r b_r); maxplus additiveprices telescope. No useful
smalluniformbudget established by merely taking maxrowratios.

Amplifyold271N4: N4d,h3d,q2d, scaledmodd outputs localhigh(0,2,1,3),
locallow(1,0,3,2). Full riskhigh Y^(3d)(1+X)^(3d), low Y^(3d)(1+X)^d.
Ratio(1+X)^(2d), rawratio4^d, extra fixedmove-tilt expThetaN.
EVERY input's comparisoncost here isconstant3d; doNOT claim Ytilt adds
newdensity distortion. ConditionalprefixmaxW high3d,lowd. ShortL2 doesn't
makeuniformrisk close. This doesn't rule out payingThetaN logratio globally.

Extraoldgapsbreakcycle: q=s²,N3q,h1=q+1,h2=q+s =>syntacticlocalfactorgraph
contains s×s grid, chainlength3 fixed, treewidth>=s-1. Row/columncross
bramble proof; factorsnontrivial onidentityoutput. Only limits directbounded
width strategy; doesn't proveeverycompressionhard orallowedstates can't
simplify. Actualoldprefixh2,h1legal, but scalarinputrisk notassumedthere.

Audit199prefixes,N2..7 alloriginalperms362874,56892outputjointlaws;
52482cyclesincl31765self/3068two. 24scaledfamilies,200exactrationalpositive
messagebounds,29growinggrids. Allpassed.

## 311: top two-gap exact PATH risk and explicit joint deficiency

Frozen files scratch-root-top-band-path-risk.md,
verify_root_top_band_path_risk.py,
scratch-root-top-band-path-risk-audit.json.

ceil(N/2)<=q<h<N. m=N-q,b=N-h,a=h-q=m-b>0. Fixedy h/qsorted:
qchainpairs(L_r,H_r),r<m, inversebit e_r. Oldarcsonly r->q+(r+a),r<b.
00 validbyysorted,10 iffH_r<H_t,01 iffL_r<L_t,11 iffH_r<L_t,t=r+a.
Exactly forcedzeroe_r ifH_r>H_t; forcedzeroe_t ifL_r>L_t; forbid11 if
H_r>L_t. PruneforcedZ_y, retainconflictedges => step-a PATH FOREST.
Componentlengthsell_i. This is exactalloldconstraints, notunproved
pairwise=>globalclaim. P_ell(X)=sum_k binom(ell+1-k,k)X^k,
P0=1,P1=1+X,Pell=Pell-1+X Pell-2.
Fullprefix risk R_y=Y^B(1+X)^b prod_iP_ell_i, B=b+m.
Allprefixcomparisons CONSTANT B (twoelementspernontrivialchain).

Explicit conditional maxWprefix B-D_y, D_y=|forcedZ|+sum floor(ell_i/2).
Maximumindependentsetconstructqpreimage andreversehsource attainSAME y.
Foranyfixedsuffixcost Dtau(y), alpha,beta>=0,
max_x[alpha Wprefix+beta Cprefix+Dtau(output)]
=(alpha+beta)B+max_(y h/qsorted)[Dtau(y)-alpha D_y].
Deficit isexplicitO(N) graphstats, notmaxprefixoracle; maxoverystillopen.
Purecomparisonprefixalpha0 hasnodeficitbecauseCconstant.

Unavoidable isolatedvariablesu=max(0,2a-m). Coefficientbounds
(1+X)^u<=prodPell<=(1+X)^m bothattained.
Highoutputpairs(L,H)=(2r,2r+1),singletons atpositionr>=m rankm+r =>allfree.
Lowpairs=(m-1-r,N-1-r),singletons rankr =>allincidentvariablesforced0,
onlyu isolatesfree. Validordinaryh/qsortedoutputs. Sharprisk max/min
=(1+X)^(m-u)=(1+X)^min(N-q,2(N-h)),X>=0,Y>0. No finalasymptoticclaim.

Audit14toppairsN3..8,259344originalinputs,23569outputlaws,
36231pathcomponents/25184forcedsites,20540sharpconstructparametersN<=80,
smallinversebitexhaustionN<=16,200largergraphsN<=4096. Allpassed.

## 312: sharp THREE-level pass loss and SAME W/C attainer

Frozen files scratch-root-three-level-cycle-deficiency.md,
verify_root_three_level_cycle_deficiency.py,
scratch-root-three-level-cycle-deficiency-audit.json.

THEOREM N=3q,q<h<2q,g=gcd(h,q): max_(Fixh) Wq=3q-2g,
max_(Fixh) Cq=3q, simultaneous attainer. Full TWO-PASS PREFIX fromarbitrary
input: A_h=3q-h+(3q-2h)+, maxW=A_h+3q-2g,maxC=A_h+3q,
SAMEsourceviaold271 reversefirsth. This is NOT finalsortedword/no1included.

Uppercoprimeproof: 3qreversecandidatesE (allpairs ofthree-siteqchains).
OldhDAG+E minus ANY ONE candidate edge still cyclic. Hence mustomit>=2.
P=h+q, gcd(h,P)=1, intervaldelta+[0,P),0<=delta<=2q-h. Rotation
t<q ->t+h,else->t-q is fullsimplecycle (all+ h modP). Physicalarcsvalid.
Ifdeletedlong2qreverse, delta0cycleonlyusesadjacentreverseq, avoidsit.
Ifdeletedu->u-q: choosez=u+q ifu<2q,elsez=u (2q<=z<3q),
delta=max(0,z-P+1)<=min(2q-h,z-2q). CyclecontainsCONSECUTIVE
z,z-q,z-2q; shortcuttworeverseedges withlongcandidatez->z-2q, dropmiddle,
still simplecycleavoidingdeletededge. Allcandidatepossibilitiescovered.
Scalephysicalmodgclasses yields2gminloss. Comparisons3qtriviallength3upper.

Sharpclockcoprime: P=h+q,v=2q-h (1<=v<q),
score_i=((i-v)*inverse(h modP)) modP. Assign ranks by(score_i,i).
Old+h incrementsscore1 exceptwrapsourcec=3q-h, firstout-of-rangeoldsource,
soinputhsorted. q=-h modP =>score decreases1; uniquescore0 atpositionv,
nextrepeatv+P=3qoutside. Allqchainsreverse3 exceptr=v hasrelative(0,2,1),
soW3q-2; exceptionalchainALSOC3, allothersC3 =>sameattainerforC3q.
ScoretiescanoccurphysicaldistanceP,butnoactualh/q/2qcomparedpairtie.
g copies scaledclassesdisjointrankintervals =>W3q-2g,C3q.
Reverseeachhchainofthissource tooriginal =>firstW=C=A_h simultaneously.

Audit316164explicitone-edge-deletioncycles q<=80,coprimeh/q;
3160actualclockattainers/511920positions, firstreverseh andactualq W/C
allchecked. Independenth-listrankDP q<=8,28cases,4811994statesconfirmsmaxW.
ExploratoryinlineDP10115 beforeproofalsofinished, notanadditionalfrozen
result. Finalverifier11404includesassertcomparisons==3qandfullprefixCmax.

Limits: 312 minfixedoutputmaxplusfibermovedeficiency=2g, actualoutputattains,
butdoesNOTcomputeeveryfixedoutputdeficiency. Otheroldgapsmayinvalidatesource;
cannotaddlocalextremesalongarbitrarylonghistory. L3topregionlinearbudget
doesNOTimproveglobalasymptoticsalone.

## Registry and next substantive direction

Main312,ledger163,README/roadmapsynced. Aggregate174–312:485pairedunique
tags,503matchinghashes,zerocontrols. DoNOT rerun310/311/312registrations.
Lastturn309checkpointcoversearlier306wholewordmarkedrankpath,307curl,
308conditionalfirstpassmaxcompression,309coefficientlaw; allstillvalid.

Nextgoodtarget: extend312'sactualcycledeficiency+clocksource to arbitrary
finiteN/longerqchains, OR refinefixed-outputfiberdeficiency forL3 into a
compactmessageformula thatcanbe pairedwithSAMEsuffix, thenaddressmultiple
oldanchors. CandidateN=(Lq) h betweenq,2q mayhaveEuclidean/modularclock
structure, butdoNOT extrapolate3q-2gblindly. Rotationintervalshortcut proof
usesN3q andtheclock hasonezeroonly; longerN hasrepeats andchangesqchains.
Uniformalloutputrisk/momentcertificateatusefulthetafor270 remainsmissing.
NeedanalyticentrybudgetnotanotherDPrenaming, andactualsamewordallinputs.
No subagents.
