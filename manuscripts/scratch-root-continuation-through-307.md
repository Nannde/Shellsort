# Continuation through307: whole-word marked rank surface and first collision

2026-10-11. Root alone, no agents spawned/resumed. No Lean-source or
high-school-guide reads. New results NOT Lean verified. Registered files
frozen; do not modify their proof/verifier/audit bytes.

Goal get_goal at THIS turn returned ACTIVE (supersedes prior305 checkpoint's
paused observation). Final unrestricted all-word optimum remains unresolved;
Poonen comparisons Omega(N(logN/loglogN)^2), Pratt O(Nlog^2N), registered
unrestricted moves Omega(NlogN) remain baseline. No update_goal used.
Previous turn was PROGRESS: registered304–305. This turn PROGRESS306–307.

## Positive306: marked adjacent threshold path for the ENTIRE word

Files scratch-root-whole-word-marked-rank-path.md,
verify_root_whole_word_marked_rank_path.py,
scratch-root-whole-word-marked-rank-path-audit.json.

Set I=positions of lower ranks, v=next rank position. Let Tq sort binary lows
leftward on each q-chain. For r=vmodq, c=#lows in v-chain,
Tq(I+v)=Tq(I)+{r+qc}. Two adjacent threshold orbits differ by a unique marker.

For fixed whole word Q, edge I->I+v tracks ONE binary low-set B_j and marker
z_j through every pass. Update B'=Tq(B), z'=r+q*#(B intersect chain(z)).
Before pass j, k=floor(z/q), a=#low positions in same chain BEFORE z.
Marked rank's exact successful insertions w=k-a, failed comparison f=1(a>0),
complete key comparisons c=w+f. Marker after complete pass can move right
when later smaller tokens insert; do NOT confuse net displacement and moves.

For initial permutation, rank t edge is I_t={positions of ranks<t}, v_t.
Sum all edge costs over SAME rank path gives exact whole-word W and C,
including arbitrary order/repetitions/passcount/gaps>=N. No binary threshold
rank-span overpayment. This directly retains same-source all-stage constraints.

Entrance order P restricts rank paths to ideals. Any fixed pass weighted W/C
objective is exact longest path with this explicit edge oracle. P contains w
known increasing covering chains capacities n_s => ideal count<=prod(n_s+1),
outdegree<=w, direct timeO(pNwprod(n_s+1)). Fixedw polynomial; Pempty exponential
2^N. r-sorted entrance has w=r; NO claim it is free to create such an entrance.
If Q is just suffix do NOT erase already-paid prefixcost. This generalizes135
single-pass rank grid, NOT a claimed full asymptotic answer.

Candidate global auxiliary rank potential target V(I)-V(I+v)>=omega_Q(I,v),
V(full)=0. Need explicit compressible small-entry V; longest path renamed V
doesn't constitute progress toward optimum. May use whole binary trajectory
surface in mixed terms. NOT claiming actual swap-time V monotonicity.

Audit37886binaryadjacentupdates,940words,N<=6 allpermutations,323414actual
histories,1900066rankedges/5380272rankpasscredits. 8322exactDPvsbruteforce,
200longrandomwords,4largerfixedwidthinstances. All pass. N6/r4/Q(3,2):
maxW5, maxC9, max(W+C)13<14; explicit actual maximizers saved.

## Positive307: first common-chain curl and actual triple-traffic bridge

Files scratch-root-first-collision-rank-curl.md,
verify_root_first_collision_rank_curl.py,
scratch-root-first-collision-rank-curl-audit.json.

Two initial permutations x,y swap adjacent numerical ranks t,t+1. Until first
pass j* where they belong to same current q-chain, actual boundary arrays only
swap these labels; every pass costs equally. After that complete pass arrays
fully coincide. If no meeting, allword costs equal; sorting word must meet.

At entry to j* in x, s=+1 if t beforet+1, -1 otherwise. chi=1 if a rank<t
occurs in this chain BEFORE the LATER position of the two ranks (not just
before the earlier position!). Then deltaW=s, deltaC=s*chi,
deltaR=s(1-chi), R=nonroot prefix-minimum records overword. Cq=Wq+(N-q)+-Rq.
All deltas occur only at j*. Per-pass fixed weights inherit j* coefficient.
No rank-dependent weighted extension claimed.

306 edge field rank-square curl (path firstu thenv minus firstv thenu)=-s
for W and -s*chi for C. s,chi depend only low-set I, two markers u,v andword,
not internal ranks of low/high colors. Nonzero curl precludes exact node
gradient representation, but DOES NOT preclude supersolution inequalities.
Initial orientation may flip before meeting: N3 Q(2,1), x(1,2,0),y(2,1,0)
swappingranks1,2: x hasW2/C4,yW1/C3. More initial inv needn't mean morewordcost.

For sorting Q, choose ANY shortest path modifying the ORIGINAL input x to
identity by swapping inverted adjacent numerical ranks. LengthInv(x). At EACH
step rerunQ on the current new input; this is NOT original Shellsort orbit.
Count F steps whose initially inverted pair becomes correctly oriented before
first commonchain (s=+1). Firstcollision formula gives W=Inv-2F, so totalF is
path-independent. Actual swaps a>b at physicalu<v lower Inv by
1+2#(u<k<v,b<xk<a). Summing real intermediate-rank count T gives Inv=W+2T,
hence F=T. This connects rank-surface curl to actual three-rank traffic from
111/289. The inversion identity itself was ALREADY known; don't rediscover it
as new. New interface is precise firstcollision comparison correction/curl
and sameword rank-path count. No uniform bound/packing of F/T established.

Audit341852adjacentrankpairs,161318meet/180534nevermeet,12332independent
binaryranksquares,1000longrandompairs/squares. 3446sortingword/inputcases
with TWO shortest rank-correction paths have sameF=directactualT. All pass.

## Registry and next substantive work

Main307,ledger158,README/roadmap synced. Aggregate174–307:469paired unique
tags,487sourcehashesmatching,zerocontrols. No running jobs: all experiments
finished. Do NOT rerun one-shot registration306/307 helpers.

304–305 remain main compatibility boundaries: exact single-center matching
still log overestimate; even full actual unarycenter laws + shared edge
marginals + ALL standard cyclecuts admitz=1/2 and loggap on116family.

Next: use306's SAME whole-word rank surface and307's explicit curl/first
collision to seek compressible mixed-rank/transport supersolution, or construct
actual common-source deficits via first-collision orientation. Merely saying
F=T or enumerating another finite max isn't asymptotic progress. Need control
of real tripletraffic distribution and prefixcost, respecting known binary
moment/Carleson and coherent-coset obstructions through260+, and Poonen lower.
Prior singlepass135–140, rankcoarea74/75, rankLCA flux172/251, spectral217/219,
coherent selected-word counterfamily242, existing inverse-source297–303 must
be checked before rederiving local certificates. No further subagents.
