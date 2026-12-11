# Exact support-threshold law and a sparse grid repair of synchronized records

2026-10-14. Root alone. All-size exact ordinary input orbit, support-
specific sufficient density theorem and an O(log N)-pass repair of412.
Not Lean-verified. No general Shellsort or arbitrary-input linear
budget is claimed.

## Arbitrary selected offsets, with a literal finite child state

Keep E_n=(descending evens | descending odds) on N=2n distinct keys.
Let S be ANY nonempty finite integer offset set in[1,A], where2A<=n.
Execute gaps n+a,a in S, in a uniform permutation fixed before the
input. Unlike412, no lacunarity premise is used for the exact orbit.

413 initially identifies the sole participant child as D_(n−1), at
left side coordinates0,...,n−2 and right coordinates1,...,n−1, with
numeric shift1. More generally the current effective-history state
has one D_K child, K=n−delta, left coordinates0,...,K−1 and right
coordinates delta,...,n−1, participant ranks shifted by delta.
All outside available edges are ordered and stay inert. An original
offset a>=delta is local child color c=a−delta; a<delta is inert.

For an eligible a<=A,399's first-color decomposition has only its
lower branch: if2c+1<K, the surviving child is

    K'=K−2c−1, delta'=delta+2c+1=2a−delta+1,

with the SAME actual participant coordinates and numeric ranks.
The branch condition is2a−delta+1<n. Since2a<=n anddelta>=1, the
only failure is the central endpoint delta=1,a=n/2, which yields
K'=0 and delta'=n, consistent with the displayed formula. The other
399 branch cannot occur for these selected offsets. The real fee
is K−c=n−a at every effective event.

Set s=delta−1, initially0. Thus for EVERY selected word, exactly

    a<=s: no successful exchanges and s unchanged;
    a>s: n−a successful exchanges and s'=2a−s−1>s.

No partial boundary fee is omitted; this is the actual numerical
child embedding, not an infinite affine extrapolation. It also
recovers412's record theorem as its lacunary special case.

## Exact current-support expectation and a verifiable density premise

All exposed effective offsets satisfy a<=the new s, and all offsets
previously inactive remain<=s. Hence EVERY support offset above s is
unprocessed. Conditional on the actual revealed prefix, the first
future effective offset is uniform over the CURRENT upper tail

    T(s)={a in S:a>s}.

Let f(s) and w(s) be expected remaining effective passes and actual
moves. The finite exact DAG recurrences are

    f(s)=w(s)=0 if T(s) empty,
    f(s)=1+average_(a in T(s)) f(2a−s−1),
    w(s)=average_(a in T(s)) [n−a+w(2a−s−1)].

Every transition increases s, so no previous-color mask is required.
This is a conditional representation of a presampled word, not an
adaptive algorithm. Unexecuted inert passes still pay comparisons.

Define the one-event termination fraction

    q(s)=#{a in S:a>(A+s)/2}/|T(s)|, 0<=s<A.

Those offsets have s'>=A and terminate all future successes. If
q(s)>=rho>0 for EVERY such integer s, then regardless of how the
effective thresholds reached s depend on prior words,

    Pr{F>=t}<=(1−rho)^(t−1), t>=1,
    E F<=1/rho, E W<=n/rho.

The conditional upper-tail law, not independence between events,
proves this by survival induction. For1<=z<1/(1−rho),
E z^F<=rho z/[1−(1−rho)z]. This is a pass-count moment; it is NOT
a fixed-lambda moment for total W whose natural scale is n. No
free deterministic all-input word selection follows.

This premise is sufficient and may fail for supports with a linear
mean by another mechanism. It uses actual support density, which
412 proved indispensable to any graph-universal claim.

## Arithmetic sparse support has fewer than two effective passes on this source

For S={q,2q,...,pq}, q>=1,2pq<=n, put t=floor(s/q). The threshold
transition satisfies exactly floor((2qa−s−1)/q)=2a−t−1 for integer
a. Starting t=0, this is the unscaled interval1,...,p recursion.
Reversing its upper-tail coordinate gives198's scalar reflection
recurrence with height p−1. Thus

    E F=f_(p−1)<2, E W<n f_(p−1)<2n.

The strict E W<n f bound follows from every effective fee n−a<n.
The pass-count closed form is the previously proved central-binomial
formula; the NEW fact is its exact selected-support finite child law.
Even p=Theta(log n) arithmetic offsets give constant expected movement
on E_n while their comparison count is pn−q p(p+1)/2=O(nlogn).
They may behave differently on other original inputs.

## Repair the lacunary support using only p grid offsets

For412's lacunary S0={1,4,...,A}, A=4^(p−1), add

    G={ceil(kA/p):1<=k<=p}, S=S0 union G.

There are at most2p offsets, all at mostA; the maximumA is shared.
For an integer threshold0<=s<A, the grid upper-tail count is
p−floor(ps/A), and its terminating count is AT LEAST
p−floor(p(A+s)/(2A)) (rounding grid coordinates up can only help).
If s>=A/4, the only lacunary offset>s
isA, already in the grid; thus T(s) is the grid tail, and at least
half of it terminates. If s<A/4, at least3p/8 grid offsets terminate,
while the total support tail has at most2p offsets. Therefore

    q(s)>=3/16 for EVERY integer s<A.

The argument includes p=1 and coinciding/rounded offsets. Consecutive
ceil-grid values are distinct since p<=A; duplicated lacunary/grid
offsets are executed only once. Consequently the SAME E_n input now
has

    E_WORD W<=16n/3,
    C=sum_(a in S)(n−a)<=2pn,

and geometric effective-pass tail with rho3/16. When p=Theta(log n)
this restores O(n) expected moves from412's Theta(nloglogn), using
only O(log n) actual passes and O(nlogn) comparison scans. Dense
full macro support and its Theta(n²) scans are not required for
this PARTICULAR input's record suppression.

For n=16^p, the exact411 initial harmonic price of this support is
at least(n−A)h_|S|. Since |S|>=p and E W<=16n/3, its real
competing-source depletion has the lower

    E X>= (n−A)h_|S|−16n/3=Omega(nlogp).

So adding these selected intermediate colors provably creates the
large feedback that was o(n) on the sparse lacunary process. This
is a support-specific genuine positive competition lower; no general
graph-universal theorem is resurrected and no frozen background is
used. Exact means can be computed by the finite threshold recursion
when its bounded state search completes, but the bound is analytic.

## Proof boundaries, including the long-term goals

The augmented sparse macro word still need not sort the input's
internally descending halves. Its comparisons meet an O(NlogN)
band budget, but the smaller-gap suffix and arbitrary other inputs
are uncontrolled. Randomness is over WORDS on one designed input,
not uniform INPUT average time. This is not a positive solution of
either main matching or the secondary existence question.

The exact density premise and repair suggest concrete support-law
constraints for further all-input analysis. A valid extension must
handle input-specific effective partner geometry and shared ranks
outside this one-child class, then real preceding-band entry and
cross-scale compatibility. Assuming the scalar s exists on every
input would contradict earlier macro disorder counterexamples.

The verifier independently executes complete standard insertion
and compares EVERY small support word to the exact child formula,
tests conditional suffixes, arithmetic scaling, rounded grid density,
full count distributions and observed cumulative competition. The
NEW exact Fraction threshold oracle is only an algorithm under test;
an explicit state bound returns UNKNOWN without values. All-size
claims use399's real child decomposition and the counting proof.
New results not Lean-verified; full goals remain OPEN/ACTIVE.

Completed audit:255 complete small supports over109600 independent
C++ support-word histories;five complete augmented-support reports
through p5, totaling363727 words. Python separately checks409 words,
57 exact threshold-oracle values and124 exposed suffix laws. Eighty
arithmetic scaling cases,21845 integer rounded-grid density thresholds
and12 complete small geometric-tail checks pass. Eight selected larger
augmented exact DP cases complete; limits return UNKNOWN without value.
All-size results follow from the child embedding and conditional
termination fraction, not finite extrapolation.
