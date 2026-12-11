# Root continuation checkpoint through 318

2026-10-11. Long-term goal ACTIVE. Final all-fixed-word worst-case moves/comparisons
optimum UNSOLVED. Work alone; do not spawn/resume agents. Chinese commentary.
Workspace F:\code\java\optics-java\docs\shell-sort-monoid, PowerShell.
No new proofs Lean-verified. User permits technical-note prose, excludes specific
Lean source and high-school guide. Frozen registered notes/verifiers/audits unchanged.

## User question answered, original goal preserved

User asked whether current task is average-case O(n log n). Answered briefly:
No, goal is fixed schedules' optimal WORST case. Uniform-permutation average is
separate; worst lower alone does not rule out average O(n log n).
Question did not change the goal. Continue independently.

Comparison baselines remain Poonen Omega(N(logN/loglogN)^2), Pratt O(Nlog^2N).
Unrestricted moves Omega(NlogN) proved187, optimal still unresolved.

## 316 (registered before this continuation): entire-suffix blocks fail

See scratch-root-whole-list-block-compression-boundary.md and verifier/audit.
N6/Fix2 suffix(3,1): two blocks3/4, true worst5, actual input(2,0,4,1,5,3).
Residue-weighted local runmerging fails N9,h3,q2 actual7->6 in BOTH directions;
does not disprove global single-entry-pass block optimality.
Pure-three whole-suffix true K vs block T: K/T->3/2, missedTheta(NlogN).
At usefultheta=(lnlnN)^2/lnN, normalizedlogrisk difference
N(lnlnN)^2/(6ln3)+O(N). Need retain rank occupation, not just blocks.

## 317: all finite N,h,q single-entry sandwich, sharp fixed-gap leading

Files scratch-root-arbitrary-gap-pair-sandwich.md,
verify_root_arbitrary_gap_pair_sandwich.py,
scratch-root-arbitrary-gap-pair-sandwich-audit.json.

U_t=sum_(j>=1)(N-jt)_+, g=gcd(h,q), k=h/g, l=kq=lcm.
V=U_q-U_l counts same-q/different-h eligible pairs.
q-chain lengthL=ka+t, local lists firstt lengtha+1 elsea.
B=sum[(a+1)binom(t,2)+a binom(k-t,2)]. CAUTION verifier variable
bonus_twice IS B, not2B. Pair-relaxed ordinary local upper via138 exactly
(V+B)/2. Local reverse-residue rankblocks attain RELAXED upper; not necessarily
jointly obey cross-q oldh arcs. B<=N(k-1)/2.

TRUE old-h wholelistblock random order inverts each eligiblepair probability1/2,
so ceil(V/2)<=max_(Fixh)Wq<=(V+B)/2. Construct nextlowest block maximizing
remaining row sumM[r][s]-M[s][r]; scores sum0, conditionalexpectation nondecreases.
All finite gaps inclk1/gaps>=N/empty. Firstpass reversal lifts each target y
with firstmoves=firstC=U_h, so fulltwo-pass actual maxW=U_h+Phi (old271).

U_t=N²/(2t)-N/2+R_t, R_t=(Nmodt)(t-Nmodt)/(2t) in[0,t/8].
V/2=(h-g)N²/(4hq)+(R_q-R_l)/2. For FIXEDh,q,
max_(Fixh)Wq=(h-g)N²/(4hq)+O_(h,q)(N); fulltwo-pass addsN²/(2h).
Comparisons sameleading viaW<=C<=W+(N-q)_+. If gaps scaleN use explicitfinite
formula, O_(h,q)(N) notuniformloworder. No adddifferentstagesources.
6200formula,2869actualblock/paidprefix,180largeractual,1518exactDP/1466319states,
24largeintegerleadingchecks passed. Registered317 ledger168.

## 318: NEW strong positive result — two-sorted comparison minimax CLOSED

Files scratch-root-two-sorted-signed-ball-scan.md,
verify_root_two_sorted_signed_ball_scan.py,
scratch-root-two-sorted-signed-ball-scan-audit.json.

Improves coarse old274 digitcode, no changes to frozen274. Keep exact273 fold,
normalform descendingoddending1, signedinverse injection. m=floorN/2,M=floorm/2,
p numbergaps<=m, K=max_(e1..M)A_w(e). Larger gaps allinert ontheseedges.
Mdistinctsignedquotientvectors in Z^p l1<=K. TRUEballsize
D_p(K)=sum_(j<=minpK)2^j binom(p,j)binom(K,j)
<=z^-K[(1+z)/(1-z)]^p, z1/2 =>2^K3^p.
Old(2p+1)^K boundlegal but too weak, canonicalcode hascoordinateorder.

ONEactual template B^j(AB)^(m-j)A^(j+epsilon), feeKedgej<=M givesC>=W>=(m-M)K
and EVERYpaidpass onthisSAMEsource Cq>=N-q>=m =>C>=mp.
ThusM<=2^K3^p<=12^(C/m), C>=m lnM/ln12=Omega(NlogN).
Allrawfixedwords normalizeonlydecreasingC, so universal.
Oldpure-threeupper O(NlogN) => beta_(2,C)(N)=THETA(NlogN), allintegerN.
Not move-only: ppaidbycomparisons, beta2W lowernotclosed. Notaveragetheorem.
No literaturepriority claim, not unrestricted strongerlower.

Completed evenbarriers: n2^h,arityk2^d, truly sortkchildren usingkgaps,
thenmerger. Fix2subsetFixk => b_h>=c2^h h,271 guaranteesprefixmax/output
independence, actualB(h)=2^d B(h-d)+b_h exactsame-source.
ForHtop, Delta_H=maxvisitedd overh∈[H/2,H], topvisitedcount>=H/(2Delta_H),
B(H)=Omega(2^H H²/Delta_H).
Boundedevenarity familyoptimalTheta(Nlog²N) (binarypurethreeupper).
Polylogevenarity lowerOmega(Nlog²N/loglogN).
Uniformlogk(n)=o((loglogn)²) => omega(N(logN/loglogN)²).
MatchingPoonenscale withinTHISfamily requirestop-halfAVERAGEdrop
Omega((logH)²), henceSOMEarity>=exp(Omega((loglogn)²)); notEVERYlayer,
notprovedsufficient. Oddarity/no completedbarrier intertwinedwordsnotexcluded.

CRITICALCORRECTION: §276 even-polylogarity conditional targetmerger
O(nlogn/loglogn) is NOWIMPOSSIBLE by318 +Fix2 inclusion. Oldconditional
implication logicallyvalidbutantecedentfalse; stop treatingthatwindowasfeasible.
ExistingREADME/roadmapappendedexplicitcorrection, frozen276unchanged.

Audit180ball/GF,841smallballvectors,7304words/actualsources,51232injectivecodes,
16898actualscans,198rawarbitraryorder/repeat/evenwords,18arityaccounting passed.
Registered318 ledger169. All174–318 aggregate504paireduniquetags,
521matchinghashes,zerocontrols. Indexessynced. Registration helpers317/318
ONE-SHOT NONIDEMPOTENT, DO NOT RERUN. No tools/processes running.

## Fresh exploration only, NOT a theorem

Inline exhaustive signedfold max-fee optimization overALLoddwordswithgaps<2M,
M2..17: best max_(e<=M)A haslevels K2 forM2..4,K3 forM5..13,K4 forM14..17.
Matchespure-three coveringradius R_K=(3^K-1)/2, suggesting universal
maxfee>=K+1 whenM>R_K. THIS IS UNPROVED, not registered asresult.
Feeprofiles areeven, A(0)=0, A(e)>0 fornonzeroe, A(e)mode2=e mode2,
adjacentdifferenceprobably±1 byfoldinduction; eventhis alonecannotforcegrowth.
Coordinatecountalone cannotprove moveOmega(NlogN), pcanbe large.
Potentialnextmoveonlygate: size-independentfirst-hit/radius or profilecapacity,
retainingcommonfoldhistory. Avoidextrapolatingfinitepure3optimality.

## Next substantive long-term directions

318 excludesmorecompletedbarrierarchitectures; actualnonmultiplehistorymixing
beforefullsorting now moreimportant. Need occupation-aware wholeword risk bound,
not resettinguniformlaw or independentstage maxima. 306/308/309 exactcommonrank
paths remainpositiveinterface,315 conditionaldistancevolume remainsvalid only
disjointknownchains unlessadditionalcrossconstraintproof. 316 bansblocks-onlysuffix.
Alternative attemptmoveonlytwo-sortedfirst-hit gateabove, but do not let local
restrictedtheorem replace finalunrestrictedmatching objective. Goal remainsACTIVE.
