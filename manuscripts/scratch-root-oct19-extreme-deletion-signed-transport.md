# Extreme-key deletion gives exact signed interval trees on the mixed Gray core

2026-10-19. Unregistered live research. This is an exact whole-input cost
identity, not a new asymptotic upper bound. The original ambient physical
coordinates are retained in every induced network. The unpaid task is a
JOINT bound on the signed trees below; separately maximizing each deletion
increment is not justified. No Lean verification or registration is claimed.

## ED1. A monotone two-run coupling has one partition of numerical gaps

Fix ANY finite comparator word. Compare its runs X,Y when the inputs
are identical except that one input value b in X is replaced by a new
minimum a in Y. Thus a is below every common value and b is above every
common value. Comparators send the smaller value to their first site.

Coordinatewise monotonicity of min/max proves Y_i<=X_i at every time.
At each site with Y_i<X_i attach the numerical interval [Y_i,X_i].
These intervals partition [a,b], with disjoint interiors. Indeed, at
every threshold a<v<=b the number of X keys below v is exactly one less
than the number of Y keys below v. Coordinatewise order makes this
difference precisely the number of site intervals crossing v, so that
number is one. This is a single conservative coupling, not independent
choices of rank masks.

## ED2. All cost discrepancies are permanent splits, with a sign

At a gate (i,j), i<j, two nonempty site intervals are ordered in numerical
space; the comparison outcomes in X and Y consequently agree. If both
intervals are empty the outcomes agree too. If one interval is [u,v]
and the other site has the same common value c in both runs, the outcomes
differ exactly when u<c<v. In that case the output intervals are [u,c]
at i and [c,v] at j, regardless of which input site held [u,v].

* If [u,v] was at i, X exchanges and Y does not: cost discrepancy +1.
* If [u,v] was at j, Y exchanges and X does not: cost discrepancy -1.

Otherwise both runs have the same outcome and merely transport the
intervals together with the values. No nonempty intervals merge. Every
different-outcome gate splits one old interval into two nonempty children,
and there are at most n-1 such gates on n sites. Writing P,Q for the
numbers of the two sorts of split gives the exact identity

    W(X)-W(Y)=P-Q.                                     ED2

The split signs cannot be discarded if this is used as an amortized
account. Between splits an interval may move many times under gates
whose outcomes AGREE; these real movements are part of the coupling.
In particular the split tree is not stationary at its birth sites.

## ED3. Exact extreme peeling on a fixed-role network

Now all gates join a fixed source set L to a fixed sink set R, always
oriented L->R. The host and edge order can be arbitrary; restrictions of
an ordinary reflected-Gray crossbar are included.

Choose the current largest input key and its original physical site z.
If z is a sink, the key never exchanges, so deleting z and its gates
changes W by zero. If z is a source, replace it by a new minimum. That
minimum never exchanges at a source, so its run is EXACTLY the induced
network with z and its gates deleted. Apply ED1--ED2 to this deletion:

    W(current induced network)-W(next induced network)=P_z-Q_z.

Iterate on the largest REMAINING input key. All induced runs use their
literal remaining input keys and the restriction of the SAME original
ordered word. After all vertices are deleted the cost is zero, hence

    W(original input,original word)
       = sum_{source deletions z}(P_z-Q_z).             ED3

This telescoping identity needs no assumption that deleting a vertex
reduces moves: an increment can be negative. The auxiliary histories
are not alleged to be prefixes of the original history. Their costs
are coupled and telescope EXACTLY, which is the justification for using
them; they must not be replaced by independently attained maxima.

## ED4. What a useful new bound would have to retain

For a Gray crossbar of ambient side length m, ED3 offers a different
route to the desired O(m log m) mixed cost: bound the TOTAL signed
split count of this one nested extreme-peeling family. The common
physical difference priorities, actual movement between split nodes,
and cancellation by negative splits must all remain present.

No O(log m) bound on every induced deletion is asserted. Sparse active
subgraphs can have much larger local costs per resident key while
using the original ambient m of rectangle capacity. Inactive vertices
and the original physical gaps cannot be erased from that capacity
argument. Nor does a bound on the number of splits in ONE coupling
give the needed joint bound over all deletions.

This is a global exact alternative to fitting another static drift
potential: it records the numerical conservation responsible for each
positive or negative change in the real move budget. Its unresolved
Gray sum, rather than ED1--ED3 themselves, is the research target.
