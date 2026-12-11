# Continuation through289: uniform cubic all-arity proof

2026-10-11. Previous active work made substantive progress. Goal remains ACTIVE and final arbitrary-fixed-word Shellsort matching complexity remains unresolved. No running shell jobs or agents. User subagent preference remains gpt-6.1-sol/high; earlier quota403 has not been retried. Do not read specific Lean sources or high-school guide. New theorems are not Lean-verified.

Current main registration through289, ledger140, README and roadmap synced. Total audit scratch-root-sections-174-289-audit.json:400 matched displaypairs/unique tags,429 matching hash rows,zero controls. Registered proofs/verifiers/audits immutable. Main/indexappend allowed, corrections via new sources.

Big new theorem287:

For every integer k>=2 and every array both k-sorted and(k+1)-sorted, actual inversion/move count satisfies W1<=floor(N(k²-1)/6). This was previously proved only fixedk2..7; it is now an all-k symbolic theorem with one cubic formula.

Use b_i=k*a_i+i, Z_i=k*b_i-sum b. U2=sum_d d(k-d)sum_i(b_i-b_(i+d))²; U3=sum_d(k-2d)sum_i(b_i-b_(i+d))³; V3=sumZ³. The same potential Phi=-U2/(2k4)-U3/[12k4(k+1)]+V3/[6(k-1)k5] satisfies G_r<=lambda+DeltaPhi, lambda=(k²-1)/6. It is invariant under spatial shift ofb(cyclicrotation+common1); actual origin/terminalpotentials cancel exactly.

Proof is NOT finite-extrapolation. Reduce a legalcolor0edge by n_i=a_i-a0,n0=nk0; legal iff n_(i+1)<=n_i+1. Then y_i=i-n_i is monotone in[0,k]. D=k(k²-1), S=sum n; exactscaledslack is
Dlambda+(k+1)S²-sum[k²-(k-1)i]n_i²+sum[k²+(2k²-3k-1)i-2(k-1)i²]n_i-Dsum(n_i)+.
Atfixedsumy this isconcave. Vertices ofmonotonefixedsum polytope have threeplateaus0^a c^b k^d. Splitc lower/interior/upper; substitute nonnegativeparameters andt[0,1]. The resulting Q has Bernsteincoefficients whose monomials are allnonnegative. Exact JSON has415positive terms across3cases. Independentchecker derivesfromclosedFaulhaber formulas, reconstructsall3symbolic identities andverifiescoefficients. This provesrealmonotoneQ>=0, hence allintegeractualedges/allk.

Sources:
* scratch-root-uniform-cubic-consecutive-potential.md (completewrittenproof)
* build_root_uniform_cubic_symbolic_certificate.py (generation)
* scratch-root-uniform-cubic-symbolic-certificate.json (exactnonnegativecoefficients)
* verify_root_uniform_cubic_consecutive_potential.py (independentreconstruction/generalcoefficientcheck)
* scratch-root-uniform-cubic-consecutive-potential-audit.json.
Auditpasses3symboliccases,415monomials,3edgecoefficientidentities,8787integerbridges,160largerarityedges,1274terminalcancellations,87actualinsertions. Old285/286 sourcehashes unchanged. Allksharpness comesfrom285exactaffinesource N(k²-1)/6-k(k²-1)(k-2)/24.

New288 scopedno-go:
EntryarityK, baseb=K±1. If ALL nonterminalgaps beforefirst1 arebmultiples, old285source is bothK/b sorted andeveryprefixpass isactualinert;first1 pays>=N(min(K,b)²-1)/16 whenNlargeenough. For completedbarrierrecursion withK(n)≈(logn)^a,power2arities/equalchildren, a>=1/2 givesactualcostlower N H^(2a+1)/logH, strictly abovePoonentarget NH²/(logH)². This excludesONLYspecifiedsinglecolumnfamily,notmulticolumn/intertwining,and0<a<1/2notexcludedbythisbound. Proof/audits scratch-root-single-column-arity-obstruction.* / verify_root_single_column_arity_obstruction.py;46inputs598passes.

New289 actualtemporaltransfer:
CubicPhi is a rank-clocklocalpotential. Do NOT claimitselftelescopesacrossdifferentqcoordinates. Instead standardordinaryInv monotonicity givesforANYfuturewordv fromactualentryy:
W_v<=Inv(y)-Inv(output)<=floor(N(k²-1)/6)-Inv(output).
Comparisonsaddsum(N-q)+ scan. Thus entire suffix hasonebudget,notperpassNlambda payments. A single final1 costs<=floor(N(k²-1)/6)+N-1 comparisons. A fixedprefixforcingconsecutiveentrywithcostB_N would yieldfullupperB_N+Nlambda+N-1. Poonenmatching sufficient B_N=O(N(logN/loglogN)²), k_N=O(logN/loglogN); SUCHPREFIXNOTCONSTRUCTED. Proof scratch-root-consecutive-entry-suffix-budget.md;verifierand audit passed1200exchangeidentities,280actualhistories3640passes.

Next real research:
1. Seek a cheap commonprefix producinga usefulconsecutive/multigeneratorentry; do notmerelysumlocalpassbounds. Fullproblemremainsbeforeentryrouting/regenerationandcomparisoncost.
2. Generalizeuniformcubicto nonconsecutivecoprimeconstraints or genuinehistorycoupling. Our proof usesmonotonebridgefromk/k+1; forp=tk+1 a similarlyscaledbridgeexists but firingstep changes, so naivepotentialrescaling is NOT proved.
3. Keepallheighttwo-sortedcapacityopenbeyond5 andexactmergeroptopenbeyondN1539, aspriorcheckpoint286explains. We deliberatelymadeanalyticallkprogressratherthaninfinitefinite-levelsearch.
4. GoalcomparisonsbaselinesremainPoonenTheorem4Omega(N(logN/loglogN)²), PrattO(Nlog²N); O(NlogN)comparisonstargetalreadyimpossible. FullmoveOmega(NlogN)from187exists,separatefromtwo-sortedmergers.

No newsupposedfinalmatchingbound. Allresults are consistentwithanunknownremaininglogloggap. Do notmarkgoalcompleteorblocked; meaningfulresearchremains.
