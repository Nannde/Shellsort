# Continuation checkpoint through286

2026-10-11. Long-term goal ACTIVE, unresolved for all fixed standard insertion Shellsort words, arbitrary order/repetitions/passcount. Previous goal work is PROGRESS: new exact certificates, analytic equivalences, and cubic potential have changed authoritative sources. No outstanding shell sessions. Do not mark complete/blocked. Comparisons baseline Poonen Theorem4 Omega(N(logN/loglogN)^2) versus Pratt O(Nlog²N); O(NlogN) comparisons already ruled out. Section187 gives full arbitrary-word move Omega(NlogN), but its source is NOT two-sorted. No new Lean verification, and user prohibits concrete Lean/high-school guide reads.

Current registration: main through286; ledger137; README and long-term-roadmap synced. Audit scratch-root-sections-174-286-audit.json reports391 display pairs/unique tags,418 matching source rows,zero controls. Registered proof/verifier/audit files immutable. New corrections use independent notes, not edits to frozen sources.

Sections283–284 (from prior active work, now registered):

* For any complete odd terminalword w=[q]+v, q2r+1, exact all-integer fee A_w(e)=|d|+B(e-qd), with d centered quotient. The pair(q,A(0..r)) determines all fees; q recovered from slope1/q. Equal pairs give equal fee under any prepended commonword, i.e. terminalmove LEFT-context congruence, NOT intermediate-array equality, comparison equivalence, or general partialword rightcongruence. Positivefees have A(e+q)=A(e)+1; rational edge partition denominator1-tz^q.
* Reverse construction: first overbudget edgef cannot be fixed by prepending any q>=2f+1, since it and all earlierlarger gaps are inert atf. Together with proven terminaldomination q=2R-1, reversefeasibility searches normal words with differences>=4 (last1 exception). No unprovedcapacity used in this pruning.
* Capacity5 now COMPLETE: P5<=121 universal overallwords. Rawreverse18,267,324nodes and canonicalmemo1,163,093nodes independently nofeasible atM122/K5; pure3attain121. Hence P_h<=c_h for0<=h<=5. Capacity6 remains UNKNOWN; a limitedM365/K6 run notnegativecertificate.
* For anyfixedheightH, universalcapacityP_H<=C iff universallastmax2r-T<=C: prependgap2r+1 to tail and exactP_H=2r-T. This also transfers verifiedheight5 tobothnegative-half suffixgates. Does not closeallheightinduction; thosegates are equivalent aspects ofsameproblem.
* NormalcriticalcurveM121/peak5 is uniquelybalancedternary(area405) among normalizedwords, with504accepted/18,266,820nodes. This implies RAW A>=T pointwise underpeak5 aftercostdomination, NOT rawA=T. Earlierh<=4 rawrigidity fromindependentallsubsetaudit still holds.
* Firstrecord6 at eveni6..122: completereverse59cases maxdeficit321. Fullcostnormalization is onactualm; croppinggaps>=2i+1 is inert, but gap2i-1 RETAINED inrecordsearch since smaller-radiusdomination could affectactualm. Lower6m-321 validallrawwords via globallydominatednormalword. Pure3envelope matches throughm769/N1539. Newrange230<=m<=769:6m-321. Atm770 lower4299, upper4300, unknownopt. NoallNpure3optimalityclaim.
* Audit verify_root_backward_quotient_capacity_five.py / scratch-root-backward-quotient-capacity-five-audit.json fullypassed. It recompilesfiveC++ sources, independentlychecksquotient/cropping,raw+memo capacities,criticalnormalprofiles,59recordcases,unmergedendpoint,769sizes and18literalattainers. Do notrerunabsentnewneed.

Section285 newgeneral analyticfamily:

* k>=2,N=kt,t>=k-1, X_(ak+r)=ka-(k-1)r is distinct andexactk/(k+1)-sorted. Gap1 W=N(k²-1)/6-k(k²-1)(k-2)/24, fromdirect finitepaircount. HenceOmega(Nk²); orderedtail transfers everyN>=2k². Retainedsemigroupmissinggaps numberk(k-1)/2 givesmatchingO(Nk²). Thus localtwo-generatorgrowth hasgenuinequadraticarityloss, notmerebadbound. Scaleintoqchainsforretainedkq/(k+1)q actualqpass.
* Staticpotentials prove sharpW<=floor(N(k²-1)/6) forfixedk2..7,4000ishstates,notallk. All-k exactleading1/6 is onlycandidate. verify_root_consecutive_gap_quadratic_congestion.py passed156allkactualfamilies,78tails,21scaled,22100semigroup,4080states/15590edges,420actualpaths. Source andstaticJSONregistered/frozen.

Section286 newpotentialresult:

* 3/4sorted15state30edgegraph. Arbitraryrealcoefficient translation-invariantquadratic in(a0,a1,a2) plusarbitraryF(sum a mod3) cannotproveperrankrate<3/2. Sixspecificlegalrankedges withtotalcost9 havezero aggregatepotentialchange forallfivequadratic/linearfeatures andphase; exactdual gives9<=6lambda. Noassumptionterminalzero needed. Explicitquadratic achieves3/2.
* Cubic DOES achieve true4/3. Letx=a0-a2,y=a1-a2,S=sum a mod3:
  18Psi=4x³+2y³-3x²y-12x²-15y²+15xy-6x-7y+g(S),g=(0,-4,-2).
  All30edges18G<=24+18DeltaPsi; origin0,terminalnumerators(0,-18,-24),soW<=4N/3-epsilon_Nmod3. Existingactualperiodicattainerproves4/3 sharp. Withintranslation-invariantpolynomials+threephaseclass minimumdegreeis3. Does NOT meannonpolynomialnecessary orcubicuniversallysufficientforgrowingk/history.
* Proofscratch-root-quadratic-potential-separation.md, verifierverify_root_quadratic_potential_separation.py,auditscratch-root-quadratic-potential-separation-audit.json arefrozen. Verifierusesexactintegers/nofloatingLP. FloatingLPwasdiscoveryonly.

Exploratoryunregisteredfiles/currentnextdirections:

1. scratch_root_polynomial_degree_probe.py finds floatingLPdegree3 reachescandidateexactrates forconsecutivek2..7,whiledegree2 ratek(k-1)/4. Onlyk3hasanalyticdualandexplicitcubicregistered. Do nottreatfloatLPasprooffork4..7.
2. scratch_root_cyclic_cubic_probe.py averagesphysicaltranslationinvariantfeatures onb_r=k a_r+r. Featurespairlagquadratic,cubic,andZ_r=k b_r-sum b cubedsum. FiniteLP reachesrates fork3..7. Coefficient ofsumZ³ appears1/[6(k-1)k^5]; someothersdegenerate. Noallkformulaorcertificateyet. Could derivegeneralcubicenergyandproveallksharpleading, potentiallyusefulformultichainpotential.
3. Need still solveallheighttwochaincapacity/deficits OR constructcriticalarityuniformmergerwords tocloseglobalPoonengap. Mergeraloneisrestrictedfamily, notglobalobjective. Staticlocalcubicdoesnotautomaticallypaytemporalregeneration/rankcongestion.
4. Prioragentsgpt-6.1-sol/high quota403; no knownavailabilitychange, soRootdidnotretry. Ifeventuallydelegating, useuserrequested6.1-sol/high. Do notmarkgoalblockedbecauseagentquotaorsearchcomplexity;Rootcanresearch.

Earliercheckpoints280/282 giveotherfrozenresults andsourcepaths. Keyglobalpositivebaseline:Fix4directpowers3comparisonupper(7/3)Nlog3N versusactualtwo-columnstrip3Nlog3N, withfullsameinputaffineattainerandfiniteboundarypaid.
