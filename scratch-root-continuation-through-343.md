# Root continuation through §343

2026-10-14. Authoritative latest checkpoint. Supersedes through342 only
for new work and registration state; read that file for§338–342 and prior
experiments. The full worst-case fixed-word optimum remains unresolved.
Goal is active. Work alone, do not spawn/resume subagents. No Lean source
or high-school guide was read; new results are not Lean-verified.

## Frozen registration and safe audit

- Main manuscript through§343; ledger entry194; README/roadmap through343.
- `scratch-root-sections-174-343-audit.json`:609 paired unique tags,
  620 matching hashes, zero controls/mismatches. Aggregate audit exit0.
- New one-shot `scratch-root-register-343.py` already ran successfully.
  NEVER rerun it or earlier registration scripts. Registered source,
  certificate/table, verifier and audit bytes frozen. Standalone verifiers
  overwrite audits; do not casually rerun. Safe aggregate remains
  `python verify_registered_sections_root.py`.
- All processes launched in this continuation are terminal exit0; no live
  process to poll. No goal status mutation was made. No§344 exists.
- Baselines unchanged: Poonen comparison lowerOmega(N(logN/loglogN)^2),
  Pratt upperO(Nlog²N), §187 movesOmega(NlogN). Worst-caseO(NlogN)
  comparisons excluded; unrestricted move optimum separate and open.

## §343: uniform linear-arity dyadic tail and paid connectors

Frozen files:

- `scratch-root-dyadic-two-anchor-tail-budget.md`
- `scratch-root-dyadic-tail-candidate-table.py/json`
- `verify_root_dyadic_two_anchor_tail_budget.py`
- `scratch-root-dyadic-two-anchor-tail-budget-audit.json`

Arithmetic proof for anyh>=2: entryFix(2h-1,2h), firstgaph quotient is
exactly<2,2h-1>, genus h-1. After it oldh and2h-1 retained; nextgaph-1
quotient is{0}union[h,infinity), also genush-1. §304 half-hole bound gives
each actual stageW<=floor(N(h-1)/2), with all finite boundaries. No input
reset or common stage maximizer assumption.

For m=2^b,N>=m, the descending dyadic/minus-one suffixQ_m
(m/2,m/2-1,...,2,1), Q2 empty, on anyFix(m-1,m) entry:

    W <= 2sum_(j1..b-1)floor(N(2^j-1)/2) <=N(m-b-1),
    scans =2(b-1)N-(2m-b-3), C<=Wupper+scans.

Scaled entryFix((m-1)d,md),N>=md, worddQ_m same movebound, scans
2(b-1)N-d(2m-b-3), onlyendsd-sorted. Combining§340, forN>=2(m-1)²,
the restrictedconditionalminimax (gaps<=m-2 or in<m-1,m>) has
Theta(Nm) moves/comparisons. Does not cover biggernonsemigroupconnectors
or unrestrictedfixed-wordoptimality. Entry construction remains unpaid.

For anydistinctdescendingextrawordT belowm-1 containingQ_m, let s(q)
nextstrictlylarger2powerforextraq, c=(s-1)(s-2), L_q=floor((c-1)/q).
Retaineds-1/s bound every actualextraWq<=floor(NL_q/2). Paidtailupper

    U_N=2sum_jfloor(N(2^j-1)/2)+sum_extra floor(NL_q/2).

Every backbone fee remains valid with extras executed. Bound is uniform,
notsharpstageclaim; extras need not help. C addsactualtail scans.

For unchanged burstcandidate H/K/R, cut afterm-1 withm=2^b<N,
delta=leastnonnegative withH-b+delta=0modK:

    W_tail<=N[m-b-1+R*m*2^-delta/(1-2^-K)].

UniformallN analytic bound, notfivepointfit. Favorablephase H-b=1modK
gives W_tail<=Nm[1+2R/(2^K-1)]<=Nm[1+2/K+2/(H+1)]. Otherphases may
retaintheRfactor. Allconnectorfees included; noearlierprefixbudget.
Samecheckpointoldgenusbound may be intersected by takingminimum.

Across everydyadiccut of savedH32/64/128/256/512 candidatewords, largestm
withU_N<=wholewordscans:

| H | m | Prefixpasses | Tailpasses | U_N/N |
|---|---:|---:|---:|---:|
|32|64|83|10|57|
|64|128|205|12|120|
|128|128|498|12|120|
|256|1024|1305|24|2135/2|
|512|2048|3655|20|2036|

Optimizes this explicit budget only, nottruecost/allpossiblecuts. Previous
genusselectedH256anchor64 now1024; sameH64/128/512anchorsbudgetimproves
175.5/156/2868to120/120/2036. Earlier prefix unpaid throughout.

Independent verifier imports no candidate/discovery/affine/oldverifier;
66294 quotientmemberships/240 conductorpasscaps/20770literalcomplete
histories/83127passes/18scaledhistories/987candidatecuts/99nonpowercuts.
The initial verifier incorrectly classified finalgap1 asfirsthalvingpass;
fixed before anyaudit/registration, nowh2secondpasscapfloor(N/2).
Frozen dataSHA2565f3085c6392eae8f71c523f05f5ba66d0c077c11e8c2c98650d8cb7c44b01f78.
Analytic allarity proof is in note/main, not inferred from finiteaudit.

## New unregistered completed paid-source experiment

`scratch-root-burst-hierarchical-paid-source-update.md` lists files.
12centeredaffinebit-hierarchy sources, originalwholecandidateword, all
prefixmovespaid, noreset. H32/d64,H64/d1024,H96/d4096. Highestdensity
ratiosW/whole scans.282710/.692419/.587379; up to243activepasses on one
source. No candidatecounterexample orallinputupper.
Independent directpair/spanreplay of highestH32/H64 histories covers310
passes; all12 source laws/energyledgerstructuralchecks. H96 notindependent
fullreplay. Filesmutable; jobsfinished. Datahash
5a28ee147870c214449c3cf8e47a469d3588e5eb899b07acc769963c4839e264.

The terminalApérygenus labs and paiddelete-onecounterfactuals fromthrough342
remain unregistered/mutable, notincorporatedinto§343hashlist. Newthrough342
checkpoint and `scratch-root-burst-paid-prefix-terminal-update.md` were
written before§343 and accuratelydescribe their historicalstate.

## Continue the actual objective

Later same-day goal turn: PROGRESS via new independently verified evidence;
registered state still343/ledger194, no§344. All new jobs terminal exit0.
Read `scratch-root-burst-actual-band-occupation-update.md` and
`scratch-root-burst-prefix-source-frontier-update.md` for files and scopes.

- Exact jointperiod floor identity withg=gcd(m,d),L=lcm(m,d) computes
  original-label rowtraffic without hugeperiod enumeration. Six actual
  savedcandidate histories (hierarchical32/64/96, oddanchor64/128/256).
  Independent2300jointperiod identities/163185 rowcoords/THREE complete
  quadratic periodic histories/820passes;640bands structuralchecks.
  Largest testedO_m/(N*bandpasses)=263217/262016>1 atH128/d2047/m512,
  notgrowingratio/noOconstantrejection. Data5eef97c9fab63ce13c3f2beabb63e028b72e29366a1fdb6e78450dcb002259f2.
- Actual§343paidcuts split those SAME histories: five sources82–97percent
  costinunpaidprefix, sixth mostlytail. CompletebandO doesnotpartition a
  bandcutinside; report marks partialbands, perpassTV splits exactly.
-1024 integercosinefrequencyproposals,25 testedfulloldprefix-fixed
  spectral sourcesH64/d512,H128/d512,H256/d1024. BestperiodW/scans
  .535728/.611929/.709504. Independent6866944prefixcoords/25laws/THREE
  complete directperiodicreplays/2056passes; data
  dc212d574a6be4bfc2dc3c7d3a5c8367834e4d882b69e5f7134dcb1fed57a794.
  Floats proposeintegers only, legal/costclaims exact; noallinputupper.
- Arbitraryfiniteinputsearch atN512/1024/2048/4096,twoseeds/5000proposals,
  noaffine/dsortedrestriction. Bestsavedmoves5519/12952/32963/56515;
  scans9043/19071/46148/105095. All8savedarrays/212passes independently
  literallyreplayed,215190shifts/557881keycomparisons/4543772oldordercoords.
  Data0ca283319d566efe9778fe23754683b17abd2e0bc49e9c7b803ec54f4f0f52ef.
- Finiteoriginalrankoccupation replayssame8histories,441344rowcoords/
  274068explicitlabelboundarycrossings, coareaand§331identityexact.
  MaxO_m/(N*bandpasses)=9/16 onthese8 only.75–88percentcostbefore§343
  cuts. PrefixrankTV1.27–1.38timeswholeScans rejects exactcoefficient1,
  notO(scans)withlargerconstant. Noasymptoticlower/noallinputbound.
- Laterbackwardhistorysearch/beam: read
  `scratch-root-burst-backward-paid-history-update.md` for files/scopes.
  Prestatespermuteexactq-chainranksets andretainALLEarliergaporders;
  everyinverseisactual, fullforwardliteralreplaychecks5+5sources,110+110
  passes, oldordercoords800374each. GreedysavedmovesN128..2048:
  511/1130/2425/4811/8578;beam8/branch4 gives523/1118/2308/4078/6561.
  Neithersearchcomplete; noallinputbound. N1024greedyfinal1fee354/total4811
  versusknownforwardfinal1fee297/total12952, samefixedword. Largerterminal
  fee doesnotorderwholecost; cannotcallheuristiclocalstatesglobalmax.
  Needpaidcost-to-go/temporalpotential, notmorelatefee-onlybeamtruncation.
  Greedydata3771c206151da7da96455a7e9dfc4306350302da84ad4d0ec54a22525d63c007;
  beamdata6ea44dc7f4d4e277fef66cc3d9312481d813dd24ab67e2b0312f12f35d3466d6.
  BothcompiledmodesinmutableCPP/exe; previousauditsnotrewritten. Jobsterminal.

Needuniformactualcostpayment up tothesecheckpoints, or onehonestwholeword
adversary/strongeruniversal lower. ConditionalTheta(Nm) andfavorablephase
tail improve a component; they do notsolveunrestrictedmatching. Candidate
constructor unchanged, scanorderTheta(N(H/K)^2), fullinputmovesunproved.
Preserve alloldgapconstraints, originalranklabels, connectorcosts, scans,
records andfiniteboundaries. Do not addindependentdeletiongains or
stage/source maxima into a lower/sharpclaim. Cycleexclusion canincrease
paidcost; rank-spansavingscapacity isnecessaryonly. Finiteperiodic evidence
andfinitegraphmomentfits do notprovideuniformallinputbudgets. Keepgoalactive.
