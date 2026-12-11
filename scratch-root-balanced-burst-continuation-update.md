# Balanced spacing after the rejected burst architecture

2026-10-14. Unregistered continuation after§345. The old descending burst
candidate is rigorously rejected by a same-input finite lower. The full
fixed-word Shellsort optimum remains unresolved; goal active, work alone.
No new Lean verification. All jobs below finishedexit0.

## Actual new constructor, with the same target scan order

`scratch-root-balanced-burst-candidate.py:candidate` now exists separately.
H=ceil(log2N), KlargestpositiveintegerwithK2^K<=H (H1exceptionK1),
R=ceil(H/K), fixedseed345061. Keepall dyadic/m-minus-one anchors and
sampleonlyeveryKthband, as before. The ratio2^K/R is nowbounded rather
than growinglikeK. Neither the rejectedconstructor nor its frozenproof
files were changed.

`scratch-root-burst-spacing-count-budget.md` records the quantitative
necessary condition inherited from§345 for generalK>=4,H>=4K:

    actualW >=NH2^K/(1024K),
    W/B_N >=2^K/[3072(K+R)].

Thus uniformscanorderrequires2^K=O(K+R). Newparameters satisfy
2^K<=R<=5*2^K andK=log2H-log2log2H+O1. Scansremain
Theta(N(H/logH)^2). This is a scanproof and a necessary-condition repair,
not an all-input cost upper. For theknowncoherentramp, the lower is now
scanorder ratherthan aboveit; thatdoesnotboundother sources.

Independent `verify_root_balanced_burst_candidate.py` imports neither
constructor nor fastkernel:39942parameterchecks,5independentlargewords,
158distinct lower-boundburstbands,36605directperiodicpasses and33literal
finitehistories. Fullknowncoherentsource densitiesatH64/128/256/512/1024
are4/8/75/2/147/1095/2; alloriginalnew gaps execute. Datahash
35c2eb60d5e02ccdbed3755c137f027619b5f661fd012552cb8598b519ed592c.
Newall-inputW/Cunproved; fixedseeddoesnotsupplymixingcertificate.

## Changing order alone did not help the tested source

`scratch-root-preanchor-burst-candidate.py` uses the EXACToriginaloldgapSET
andseed332061, butexecutescurrent samplesBEFORE thenegativeanchor.
This is input-independent/nonmonotone/legal/final1; its scans are exactly
the oldscans, not merelysameorder. No claimthatnonmonotonewords arebad.

Fiveexactoriginal§345sources under thisneworderhaveperiodicmove densities
521/8,497/2,25477/32,150699/64,229565/32 instead of30,124,441,3175/2,5865.
Ratios areapproximately2.17/2.00/1.81/1.48/1.22, allworseon theseinputs.
This is not an asymptoticlower or an all-input comparison betweenthewords.
Independent `verify_root_preanchor_burst_coherent_probe.py`:5complete
periodicreplays/16520passes, exactdirectrank-span/energychecks,30literal
smallfinitehistories, nooldkernel/candidateimport. Datahash
3f56ee30a9682f0d8f8166a349b1bb3cae9a6bf6fced740d6f33bf0041cce7d5.
Wordordering remains a legitimateunrestrictedresearchdirection; this
specificlocalreorderinghasnotprovidedpositiveevidence.

## Seven finite all-input static budgets for the balanced word

The mutable oldstaticdriver/verifier gained `--balanced`, using a separate
dataset/audit path. Their original defaultsemantics remain; olddata/audits
notoverwritten. AlloldsemigroupsbelowN computedexactlybybitclosure and
independentlyverifiedwithbyteDP. Payperstagevia§304half-hole/intrinsiccap,
andtryordinaryreserveor§343tailfromeveryactualcut. SevenN256..1048576
all-inputupper/scansratiosareapproximately1.46/1.74/1.94/2.28/2.50/2.83/3.13.
ForN2^20 theoldwordratio9.80 becomes3.13, whileabsolutemoveupper
504031020 becomes367382623 andscans51420941 becomes117427539.
This is a finiteupper improvement, notboundedallNratio or trueworstcost.
Tailhybriddoesnotimproveoverallstageupperonthese7rows.

Independent byteDP:147478338updates/165186816statecoordinates/492stagecaps,
7words, exit0. Files`...balanced-burst-static-allprefix-budget-probe.json`
and`...balanced-burst-static-allprefix-budget-audit.json`; sourceentrypoints
are `scratch-root-burst-static-allprefix-budget-probe.py --balanced` and
`verify_root_burst_static_allprefix_budget.py --balanced`. Datahash
3d8391a10c4f5be7ea72a6e8daa8f0126d284d4d498c0cdc152de1d413f16d2e.

## Eight exact hugeN negative-anchor certificates

Newmutable `scratch-root-balanced-negative-anchor-apery-probe.py/json`
and independent `verify_root_balanced_negative_anchor_apery.py`/audit.
Attruepreburstq=m-1, oldm and2m-1 retained. Computealloldgap Apéry
valuesmodm. Exactquotientholesareell1..m-1 withellq<apery[−ellmodm].
Everyell>=m is alreadyorderedby<m,2m-1>: ellm..2m-1 have explicit
representations, hencegenerateall>=m. ThusG isexactquotientgenus;
§304givesactualWq<=floor(NG/2) onALLinputs tothesecheckpoints.

| H | b (m=2^b) | K | R | ExactG | Wq/N upper |
|---|---:|---:|---:|---:|---:|
|64|12|4|16|41|41/2|
|64|16|4|16|58|29|
|128|12|4|32|25|25/2|
|128|16|4|32|41|41/2|
|256|11|5|52|46|23|
|256|16|5|52|66|33|
|512|14|6|86|92|46|
|1024|16|7|147|178|89|

Independentprimalparent/dualcertificate, noDijkstra/candidate/kernelimport:
288768residuestates/288760parentedges/45932544dualinequalities/38916safe
discardedoldgaps/288760quotientmemberships/288768oldbasisrepresentations.
Datahash155eace36879c3becc4366dca33a1a63710cdb3d94a0a863918fedc401c8c85d.
Theseareone-passuppercertificatesat8specifichugeN/checkpoints, not exact
stageworstfees, an allNgenusformulafor thecandidate, orapaymentofearlier
prefix. Boundary/chains handledbyuniform§304; scans/records stillpaid
whencomparisonsareclaimed.

## Next actual obligation

Need a uniformpaidblockorwholewordbound for balancedcandidate onarbitrary
inputs, or a newhonestfullsourcecounterfamily. Sparsecountbalancing repairs
ONEknownfailure; neither exactsmallperiodobservations nor these8onepass
certificates prove an upper. In particularscalarinverse-spectral-gap stage
pricing remains subject to§330 at thedenseburstphases withcomparablecounts;
thebalancedparameter doesnotrepairthatproofmethod automatically. Preserve
realcommoninput,alloldconstraints,source labels,connectors,scansandrecords.
Registeredstate remains§345/ledger196; no§346. Globalgoal unchanged.
