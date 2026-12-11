# Root continuation through section394

2026-10-14. Latest authoritative checkpoint. Supersedes through392 and
through390. Goal ACTIVE. Main/secondary both OPEN. Work ALONE, no agents
spawned/resumed. New results NOT Lean-verified. No concrete Lean sources
or high-school guides read.

Main remains matching worst-case moves/comparisons over ALL legal fixed
gap words, arbitrary order/repeats/pass counts. Secondary USER extension:
fixed gap family with uniform-INPUT expected TOTAL O(NlogN), recorded in
scratch-root-goal-average-case-addendum.md and frontREADME/roadmap. Goal
API lacks objective editing; existing goal remains active unchanged.

## Authoritative state

- Main through394, ledger245, README/roadmap synchronized.
- Safe aggregate scratch-root-sections-174-394-audit.json:
  750 paired unique tags,810 matching hashes,zero controls/mismatches.
- Safe check: python verify_registered_sections_root.py.
- Registrations391/392/393/394 SUCCEEDED. NEVER rerun registrations.
- Registered source/notes/verifiers/audits FROZEN. Their standalone
  verifier/driver entrypoints rewrite audits: do not routinely rerun.
  Safe import of392 algorithm does not run its mutating __main__.
- No395 exists. No live process. All verification/registration terminal
  commands completed exit0. Old3173/95166 jobs remain terminated.
- Unregistered local-search probe script/JSON are diagnostics only:
  scratch-root-rank-credit-constant-probe.py/json. Never use local maxima
  as global bounds. One H18 trial was UNKNOWN; no value assigned.

## Earlier core boundaries

See through392 checkpoint for details391/392 and through390 for385–390.
385 initial-held-large-gap static certificate has ALL-input fullsupport
ceilingN; Report13 permits fullsupport optimal movement words. Need
actual order/history, not only static support.
387 general fullband conditional WORD expectation O(Nlog²N), fullsupport
comparison scanN(N−1)/2.386 fixed-lambda risk can be quadratic, so cannot
derandomize mean to one word for all inputs for free.
388 H7 exceeds sorted-half exact maximum by1/840, but looser O(H) macro
mean remains open.389 signed rank-input correction path p+−p− telescopes;
negative NET amortized bound open.390 shared-word copies lift own-sorted-
halves excess linearly, not global-envelope gap.
391 joint alpha+U+b=b0/beta+U+c=c0 and alpha−beta=ell0−ell. Background
can be quadratic for linearW, cannot price separately. Freezing actual
background NOT pointwiseupper. Structured A<3/2 only sorted-half scope.
392 exact two threshold greedy matchings differ by ONE alternatingpath;
alpha/beta directional edge recourse. CurrentLOWmask+marker suffices for
uniform GLOBALactivecolor DP (not marker-only). Background retained.
Deterministicrecourse linear even matchingcardinalitydifference1.

IMPORTANT: through392's general constant marginal gate OPEN is now
superseded by393 FALSE. Do not continue trying to prove that gate.

##393: unbounded random-COLOR marginal, SAME-input linear total

Frozen main source scratch-root-unique-difference-harmonic-sensitivity.md,
independent C++reference/verifier/audit; plus frozen smaller3/2 boundary
note/C++counter/verifier/audit (8 hashes in393).

For m>=1,H>=m²+1, activeleftcoords0..m−1, activerightcoords m,2m,..,m².
Each activeedge has UNIQUEcolor m(j+1)−i, exactly1..m². All are legal
chain edges. NumericactivehighsH..H+m−1, activelowsH−m..H−1; dummyLEFT
all smaller, dummyRIGHT all larger, numerically permanently inert.
Thus uniform macroCOLORword restricts to genuine uniformEDGEword on
completeKmm. This is a PROVED law embedding, not unjustified import.

A(p,q):leftmarker amongp sources/q sinks; B(s,t):s sources/t ordinary
sinks plusrightmarker. Exact alpha recurrences, keeping sharedbackground:
A=[(p−1)A(p−1,q−1)+1+B(p−1,q−1)]/p;
B=[A(s,t)+tB(s−1,t−1)]/(t+1).
Boundary A(p,0)=B(0,t)=B(s,0)=0,A(1,q>=1)=1.
h_k harmonic,h0=0; induction:
A(p,q)=1+(h_q−h_(q−p+1))/2 for1<=p<=q;
B(s,t)=[h_t−h_(t−s+1)+(s+1)/(t+1)]/2 for1<=s<=t;
B(s,t)=(h_s−h_(s−t))/2 for0<=t<s (reflection andalpha−beta1).

CentralrankH has exactEalpha=(1+h_m)/2. EveryH choosefloor√(H−1),
so general marginal supremum >=(1/4)lnH+O(1): no uniformconstant!
But SAMEinput everyhighrankH+m−p costsA(p,m), lowH−m+t costsB(m,t),
dummy0. Actual E W=sumA+sumB=2m−h_m, usingONErankrevelationpath.
This is genuine compatibility/amortization, not independent maxima.

Audit393:6368rationalidentitychecks,362905ordinaryfullactivewords,
34allnumericrankchecks,18directrectangularcases/83761edgewords,
27exactDP/240geometrychecks. Centralm4/5/6 exact37/24,197/120,69/40.
Allsize proofs are symbolic induction/uniform restriction, not samples.

Smaller independentH10 counter code1202220000|2222200000,rank10,
input(10,11,0,12,13,14,1,2,3,4|15,16,17,18,19,5,6,7,8,9),
ALL10! alphatotal5459184/beta1830384, Ealpha12637/8400=3/2+37/8400.
Alphahist[0,1939356,1550268,137419,1750,7]. Wholemean9679/1400.
Inertembedding preserves distribution for allH>=10. H8 calibration
also checked, combined3669120ordinarywords/12embeddedDP/960routes.

##394: ANY rank-separable uniform bound necessarily loses a log

Frozen scratch-root-rank-separable-envelope-harmonic-barrier.md,
verify_root_rank_separable_envelope_harmonic_barrier.py and audit.

Translate activecoords393 byk,0<=k<=H−1−m². Rightcoords0..k−1 lie
strictly BEFORE everyactivesource so are genuinelyisolated LOWs.
Numericrealization:
activeleft H+k..H+k+m−1, activeright H−m+k..H+k−1,
dummyleft0..H−m−1, isolatedrightH−m..H−m+k−1,
remainingrightH+k+m..2H−1. Distinctranks exhaust0..2H−1.
Onlyactivecompletegraph moves. RankH+k still hasEalpha(1+h_m)/2,
wholeEW2m−h_m. Reversepositions+complementvalues preservescolors,
swapsalpha/beta, gives rankH−1−k withEalpha(h_m−1)/2.

For U_H(a)=sup_INPUTx E_WORD alpha_a(x), rankintervals
[m²,H−1] and[H,2H−1−m²] EACHsizeH−m² give
SUM_a U_H(a)>=(H−m²)h_m.
Choose m=floor√((H−1)/2) for EVERYH>=3: Omega(HlogH).
Thus allowing individualbounds to depend on globalrank does NOT repair
separableproof; sumofANYuniform perrankupper >=Omega(HlogH).

NEVER infer sup_x SUM_a Ealpha>=Omega(HlogH): DIFFERENTranks use
DIFFERENTinputs, each withwholecost2m−h_m=O(√H). Generalmacrolinear
mean remainsOPEN. Globalpoolimbalance can be changed byisolatedlows
without changingactivecompetition, so globalrankdistancealone fails.
Audit:73geometrycases,1752samenumerictranslated/reflectedhistories,
106exactDP,86allrankinstances,38fullsmallwords,998Hparameterchecks.

## Next work

Attack joint amortization along ONE actualrank-inputpath, preserving
the activegeometry/background feedback. The rank-separable method is
now rigorously excluded, not merely inconclusive. Use393 completegraph
E W=2m−h_m as positive calibration of any joint potential.389 signed
netcorrection and391 background cancellation are still valid handles.
Do not return to frozenothers or globalrank-distance marginalenvelope.

Even proving generalmacrolinear WORDmean still leaves387 fullband
embedding/crossbandcompatibility/deterministicALLinputwordchoice, and
386risk boundary. SecondaryuniformINPUT expectedTOTAL is distinct;
fullmacrocomparisons H(H+1)/2, densefullsupportquadratic. No conclusion
for secondary fromrandomWORD identities alone.

Baselines unchanged: Poonen comparisonOmega(N(logN/loglogN)^2),
PrattO(Nlog²N),187arbitrarywordmovesOmega(NlogN). Main finalmatching
remainsOPEN.367/368 false; balanced347moves excluded371/372,comparison
candidate stillunproved/unexcluded.
