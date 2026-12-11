# Continuation through298: arbitrary thinning does not rescue the old columns

2026-10-11. Work remains Root only; user explicitly prohibited new/resumed
subagents. No agents used this turn. No running shell jobs; exploratory
exec session37855 completed normally. Goal ACTIVE and unrestricted
optimality unresolved. Keep Poonen comparison lower and Pratt upper.

This goal turn is PROGRESS: new exact worst-density theorem, common-source
finite boundary proof, actual-history validation, and registration298.

Main through298; ledger149; README/roadmap/ledger synchronized. Aggregate
scratch-root-sections-174-298-audit.json:435 displaypairs/unique tags,
460 source hashes matching,zero controls. Registered proofs immutable.
No Lean verification; do not read Lean sources/high-school guides.

New files:
scratch-root-thinning-column-obstruction.md
verify_root_thinning_column_obstruction.py
scratch-root-thinning-column-obstruction-audit.json
Exploratory scratch_root_thinned_column_probe.py is not proof source.

## Exact nested-chain theorem

r>=2; q0<...<qL=P, gcd(q0,r)=1; Bj=qj+1/qj integers>1 congruent1 modr.
On Fix(r) intersect Fix(P), the word qL-1,...,q0 has exact asymptotic
worst move density Lambda=sum(Bj−1)(r²−1)/(6r). Uniform finite bounds:

    (N−5rP)Lambda <=maxW<=N Lambda.

For fixedchain, comparison density=Lambda+L. Eachqchain has<=r−1
nonrootminimumrecords, giving W+N−rq<=C<=W+N−q.

One actual inverse source: for phase s=q^(-1)i modr,
C=(B−1)(r−1)/2 integer, TqB(i)=i+q[C−(B−1)s]. It is an affine
bijection preservingqchains, periodr. Its later smaller count
Ls=t(r−1−s)(r−s)/2 and earlier larger countRs=t*s(s+1)/2, t=(B−1)/r.
Ls−Rs=C−(B−1)s, so actual qsort of X composedT restoresqsortedX.
T(i+Bq)−T(i) is q orq[1+r(B−1)], so inverse step isBqsorted.
Startidentity andcompose allinversepasses; everydensity attainedsameinput.

Finite boundary: F_j=(r−1)(Bj−1), everyqchaininversionlag<F_j.
sum F_j qj=(r−1)(P−q0) telescopes evenwithlargejumps. Agreementloss
<=2sumFq; periodicoutdegree counting yields statedN−5rP factor.
If r odd,q0=1, allpowerchainthinnings even share ONE closedsource
X(i)=i+(P−1)[(r−1)/2−(i modr)]. For evenr sourcecan dependonword.

## Thinning and arbitrary-order alphabet

b=r+1, selectedpowers qj=b^ej, e0=0,eL=M. Then Lambda>=M(r²−1)/6.
Deletingpowers strictlyincreasesmovesleadingcoefficient. It also never
improvescomparisonleadingcoefficient; onlynontrivialtie isr2 merging
twoconsecutivelevels. FixedP andN→infinity scope, nofiniteallN optimumclaim.

ANYword whosegaps are r-multiples orpowersb, arbitraryorder/repeats,
contains1: chooseP=b^M<=N/(10r). Onconstructedr-sortedsource allr-multiple
passesalwaysinert; nonrecordpurepowersaremultiplesprevioussmallestgap,
henceinert. Powers>=P initiallyinert. Remainingeffectivewordisdescending
thinnedpowerchain. Thus

    max_Fix(r²) W >=N(r²−1)M/12.

Everyuniversalprefixthatproducesb-sortedness similarlycosts
>=N(r²−1)(M−1)/12. Suchprefixmustcontainb or1: otherwisea mean-centered
r/b²-sortedaffinesource isfixedbyallallowedpassesbutnotb-sorted.

Criticalr²~logN/loglogN: this localmerger/prefix lower is
Omega(N(logN/loglogN)²), too muchforrequiredlocalNlogN/loglogN.
CompletedchildrecursionatthatK yieldsOmega(N(logN/loglogN)³).
GeneralK~log^aN givesglobalOmega(Nlog^(a+2)N/(loglogN)²).

IMPORTANT SCOPE: this loweratcriticalparameters merelyMATCHES standalone
globalPoonenscale. Do notclaimEVERYglobalalgorithminthealphabetfails;
theexcludedthingisthecheapmergerrouteanditsstatedbarrierrecursion.
Usefulnewgapsoutside(r-multiples unionpowers(r+1)) remainopen, asdo
allnonbarrierhistories andthefulloptimalityproblem.

Validation:1080exactphasecounts,380largeaffinelayers,24actualhistories,
48activepasses,264actualinertinsertions,421468coreequalities,
11577280actualmoves,2550comparisonthinningchecks. Allpassed.

Next: a truly new mixingincrement ornonbarrierconstruction isneeded;
mere deletion/reordering inoldcolumnalphabet isnowrigorouslyexcluded
forlocaltarget. The explicitaffinelift isalsoapotentialnewtoolfor
broaderlowerbounds, butdoNOTassumecompositionacrossarbitrarynondividing
ratios: proofusesintegerB=1modr andretainedqnext=Bq.

Do notrerunone-shotregistrationhelpers. ContinueRootalone.
