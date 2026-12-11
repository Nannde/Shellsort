# Continuation through297: all-arity actual geometric-ladder obstruction

2026-10-11. User requires all work by Root alone. No new or resumed
subagents. Read checkpoints295/296 for full context. Goal ACTIVE; final
all-fixed-word optimality is unresolved. Poonen comparison lower versus
Pratt upper remains the baseline; do not revive NlogN comparisons.
No running shell jobs. New results are not Lean-verified.

This goal turn is PROGRESS: new uniform construction, complete finite
boundary proof, actual-history verifier, and registration297. No blocker.

Current main through297, ledger148, three indexes synchronized.
Aggregate scratch-root-sections-174-297-audit.json:431 paired/unique tags,
457 matching source hashes,zero control chars. Registered sources frozen.

Files:
- scratch-root-square-ladder-common-source.md
- verify_root_square_ladder_common_source.py
- scratch-root-square-ladder-common-source-audit.json
Exploratory scratch_root_square_ladder_probe.py is not a registered proof.

Main result: r>=2,K=r²,b=r+1. L_(N,r) contains every b^j and r*b^j<N
in descending order. Each level is(rq,q),q=b^j. There is one explicit
K/P-sorted input for P=b^R,N>=16r²P with W_L>=R(r−1)N/2. Before the
last(r,1) level, the prefix establishing b-sortedness already costs
at least(R−1)(r−1)N/2. No independent stage maxima were added.

All-r template, exact infinite reverse construction:
t=q^(-1)*i modK=ra+s;alpha=r−1−2s;
beta=r−1−2((a−s)modr).
A_q(i)=i+q alpha reverses r-blocks in q-chains.
B_q(i)=i+rq beta reverses r-blocks in rq-chains.
Both are involutions commuting with translationK. H=A composedB obeys
H(i+bq)−H(i) eitherq(r−1) orq(2K+r−1), always positive.
StartX0(i)=i;Uj=Xj composedA;Xj+1=Uj composedB. IfXj q-sorted,
Uj rq/bq-sorted andXj+1 bq-sorted;all stayK-periodic affinebijections.
Forwardrq,q restoresUj,Xj and eachpass swaps choose(r,2) inversions per
reversedr-block, density(r−1)/2. r2 recovers prior280windows.

Finite locality: every actualpassh retainsrh,(r+1)h, so all its inversions
have distance<Fh,F=r(r−1). Token finalindex depends only on radiusF−1
in its chain; outputagreement shrinks by2(F−1)h on each side. Complete
reverseblocks insideoldagreement eachpaytheirfullinversions. With
S=sumh=b(P−1)/r the total is
W>=R(r−1)N−(r−1)[4R(F−1)+(r−1)]S
 >=R(r−1)(N−8r²P).
LargerpassesarePmultiples,inert. Prefixbound usesR−1 groupssameway.

Consequences: forcriticalr²~logN/loglogN this particular small-anchor
prefix costs Omega(N(logN/loglogN)^(3/2)), above neededNlogN/loglogN.
In completed equalchild barrier recursion withK(n)~log^a n,a>0, local
ladder forces globalOmega(NH^(2+a/2)/(logH)²),H=log2N. AtK~H/logH,
global lowerOmega(N(H/logH)^(5/2)). Only this ladder and statedbarrier
assembly excluded, not arbitrarysmallanchorprefixes orallgapwords.

Verifierpassed432algebralevels,82860carryidentities,12finitehistories,
136actualpasses,928128coreequalities,1947629actualmoves. All-rproof is
elementarycarryanalysis pluslocality, notfiniteextrapolation.

Next target: change genuinecross-levelhistory, possibly omitcompleted
q-sorts/varyratios/interleaveotherconstraints. The296sparserouterisvalid,
but fixedgeometricrepetitioncannotconstructdesiredcheapprefix. Avoid
spendingturns onfurtherfiniteconstanttables. Revisitfullhistorypotential
orbuilda substantivelydifferent schedule; finalall-wordgoalunchanged.

One-shot registration helpers are not idempotent; never rerun them.
