# Continuation through309: conditional full-word compression and risk laws

2026-10-11. Root alone. No agents spawned/resumed. No Lean/high-school-guide
reads. New proofs NOT Lean verified. Registered proof/verifier/audit bytes
frozen. Goal ACTIVE at last tool read. Final ALL fixed legal word asymptotic
Shellsort optimum remains UNRESOLVED. Comparisons baseline Poonen
Omega(N(logN/loglogN)^2) to PrattO(Nlog^2N); full move lowerOmega(NlogN)187.

Previous turn PROGRESS306–307. This turn PROGRESS308–309, proof files and
verifiers actually added, all completed. No running Python job at completion.
No update_goal calls or final completion/blocked claims.

## 308: genuinely conditional FIRST-PASS compression

Frozen files:
- scratch-root-full-word-first-pass-compression.md
- scratch-root-boolean-curl-degree-and-branch-boundary.md
- verify_root_full_word_first_pass_compression.py
- scratch-root-full-word-first-pass-compression-audit.json

IMPORTANT PRIOR ART IN OUR OWN NOTES: firstpass output-independent risk/max
source lift ALREADY covered by271 general gcd-barrier. 308 source statement
is a special case, not new. This was caught during continuation and309
EXPLICITLY records attribution. Do not edit frozen308 to fix attribution.
New308 is CONDITIONAL arbitrary initial low-set I exact remaining values.

Wholeword(h,Q), no entranceconstraints. hchain lengthn_r, chosenlowcounta_r,
unknowncountm_r=n_r-a_r, earliest chosen siteell_r in LOCAL chain index;
if no chosen ell_r=n_r=m_r. 0<=ell<=m. Only costs of originally unknown
ranks on306marked edges are remaining. This is auxiliaryranktime, not physical
stoppingtime. Remainingfirstpass exactmax
H_h(I)=sum_r[(alpha0+beta0)binom(m_r,2)+beta0(m_r-ell_r)].

Proof comparison: m-ell unknown positions after earliest chosen must fail
once; unknownprefix extra failures inject into unknown noninversions, so
Crem<=binom(m,2)+m-ell. Choosing unknown sites from right toleft inside each
hchain simultaneously maximizesmoves/comparisons AND can be interleaved in
ANY prescribed chain-color rankarrival order. This is the key same-source
compatibility theorem. Posth binary masks onlydepend oncountsa, nextcolor
marker at r+h*a_r. Suffix wholeword edgecost via306 is gQ(a,r). Exact
V_(h,Q)(I)=H_h(I)+U_Q(a(I)), where U is countgridlongestpath.
Counts completely suffice for moves; ell is onlyexplicitfirstC correction.

Full arbitraryinput source max includes A_h=sum binom(chainlen,2), firstW=C
attain by reverse eachchain of ANYdesired hsortedoutput (old271). Fixedh
countgridnodesprod(n_r+1), timeO(|Q|N h prod(n_r+1)), polynomial fixedh.
BUT fixedh firstcostTheta(N²/h) is quadratic; useful largeh can stillhave
exponential countgrid. Do not claim global efficient optimization.

Closed positive test fullword(2,1): n0=ceilN/2,n1=floorN/2,a,b chosenparity
counts. Exactremainingmoves V=binom(n0-a,2)+binom(n1-b,2)+max(QA,QB),
QA=(n0-a)(n0+a-2b-1)/2,QB=(n1-b)(n1+b-2a+1)/2. Uses old138 two-list
maxbranch PLUS actual firstpassremaining (new308). Fullmaskedge firstW<=m_r-1,
binom term drops exactlym_r-1, suffix payscolorreward; choose rightmostunknown
and optimalcolor to attain. Closedform not oracledefinition. SourceW evenN2m
=(3m²-m)/2,odd2m+1=(3m²+m)/2. maxC=maxW+N-2 even, +N-1 odd.

Other face samewordN2k+2 markers0,1,lowsetfree onrest2kpositions. even/odd
lowcounts a,b; firstpass markerpositions2a,1+2b. 307rank-squaremoves curl
=2*1(a>b)-1. FullBoolean highestmonomial coefficient=-binom(2k,k) so exact
curl degreeN-2. Fixeddegree originalmask exactedge model impossible uniformly.
Does NOT exclude supersolution, maxbranches, countcoordinates. SAMEword has
twoquadraticbranch exactV above! Do not infer finalanswer must be highdegree
or incompressible. Activation/coordinates matter.

Audit2520firstsources,1776wholewordmaxchecks,224passweightedcases/16256all
conditionalmaskstates,131068closedformstates throughN16/983040edgeineqs,
allpermutationsN<=8 W/Csourceformula,80integerdegreechecks/21844colorcurls.

## 309: COMPLETE conditional risk coefficient factorization

Frozen files:
- scratch-root-conditional-rank-risk-factorization.md
- verify_root_conditional_rank_risk_factorization.py
- scratch-root-conditional-rank-risk-factorization-audit.json

For fixed initiallowsetI, enumerate ALL remainingrankcompletions (selected
internalorder canbe fixed arbitrarily). Z_I(X,Y)=sum X^Wrem Y^Crem, M!
terms. Remainingcosts only of original unknownranks, overALLactualpasses.
For eachinitialhchain unknownrelativepermutationpi has firstpass Wrem=Invpi,
Crem=Invpi+m-R_ell(pi); R_ell records onfirstell physicalunknowns including
root ifell>0. Afterearliestknown allunknowns havefixedonefailure.

Withz=XY, qinteger[j]_z, Gaussianbinomial, explicitnonnegativepolynomial
A_(m,ell)(X,Y)=Y^(m-ell)*[m chooseell]_z*[m-ell]_z!
              *prod_(j=1)^ell(z^(j-1)+Y[j-1]_z).
ell0=>Y^m[m]_z!, ellm=>usualfullinsertionInv/recordlaw.
StandardprefixInv/recordfactorprod_j(u*z^(j-1)+[j-1]_z) provedbyinserting
newmaxrank:leftinsertaddsrecordandj-1inv,otherpositionsadd0..j-2inv/no
recordchange. ChooseprefixranksetGaussian, suffixinternalsqfactorial.
No literaturepriorityclaim onstandardq-recordfactor itself.

F_Q(a;X,Y)=sumcolorpaths productedges X^gW(a,r)Y^gC(a,r); sink1.
Everycompletion uniquely=colorshuffle + independent internalunknownranks
perhchain. Suffixfeeonlydependsoncolors, firstfeeonlyinternals. Exact
Z_I=prod_r A_(m_r,ell_r)*F_Q(a). MULTIVARIATE perpass versionalso valid.
F_Q(a;1,1)=M!/prod m_r!, localA(1,1)=m_r!, normalizationM!.
Uniformcompletions: firstremainingcostvector independentofsuffixremaining
vector (NOT suffixpasses mutuallyindependent); firstchainvectorsindependent.
AtIempty old271alreadycoversindependence; new309 arbitraryI law+interface.
ExponentiateX/Y andnormalize givesexactconditional momentfactor for270.
Supportfunctionrecovers308; derivativeE W=binom(m,2)/2,
E C=binom(m,2)/2+m-H_ell (H0=0).

Comparisonell cannot bedropped: N5word(2,3,1), I={0}vs{2} samecounts
andentiremove law, but C-risk atX1Y2 46080vs23040 exactlyfactorY.
AllQ arbitrarynondivisor/ascending/repeats/gap>N. DoNOT claimriskdensity
uniformonoutputs afteranondivisorstage;271counterexamplesremainvalid.

Audit45partialrecordlaws/409113localpermutations;144arbitrarywords,
6048allconditionalmasks/385656actualrankcompletions coefficientwise agree;
927firstpassoutputfibers recheck271. All pass, exactintegers, no solvers.

## State, next task, and caution

Main309,ledger160,README/roadmap synced. Aggregate174-309 audit476paired
uniquetags,494matchinghashes,zerocontrols. Do not rerunregistration308/309.
All verifiers completed; no processwatches pending.

306wholeword markedrankpath and307firstcollisioncurl/actualtriplebridge
remain thepositivecore. 308–309 showexact compression/partitionelimination
forfirstpass, includingcomparisoncorrection, withoutmaking prefixfree.
Next usefulquestion: analytic compactenvelope forlargeh suffixU/F that
keepssamecolorpath andrealranktransport; control270risk at useful theta,
or compress308 maxbranches/activation acrossnondivisormixing. Merely
restatingcountDP, F=T, highBoolean degree, oranotherfiniteworstexample
is not a globalasymptotic advance. There is NO uniform small-entryV or
smallmomentbound forF yet. Need payfirstA_h too, allinputs samefixedword.
Check old271riskfactorization,270quantifiers,138maxbranches,272twosorted
globalreduction and273–286twosortedodd-fold research BEFORE rediscovering.
Otherknownspectral/coherentcoset/historyobstructions remain inforce.
Rootcontinuealone; no agents.
