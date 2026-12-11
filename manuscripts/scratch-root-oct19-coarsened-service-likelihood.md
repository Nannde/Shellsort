# Exact conditional likelihood behind the paid-compression credit

2026-10-19 ongoing constructive research. This is an exact probability
interpretation of the common service-path credit, not the missing move
domination. In particular a probability identity alone proves no worst
cost upper and does not close the main problem.

Fix h=3g, q=Lh-1>0. An ordinary input holding h and q has threshold
LOW-prefix counts z_r on its h physical runners. With indices cyclic,
define

    d_r=z_r+L-z_(r-1), r>0,
    d_0=z_0+L-1-z_(h-1).

The actual q order makes every d nonnegative and sum_r d_r=q.
Passing one numerical rank increases exactly one z_s. It increases
d_s and decreases d_(s+1); thus it is a clockwise/reversed-clockwise
choice of convention for a single chip hop. Use the convention in
which the departure queue is s+1 and its successor is s. A genuine
rank event always has a positive departure population.

Let a service path be the sequence of those departure queues. From a
fixed initial chip count vector, consider the auxiliary stochastic
process which at every step chooses departure queue r with probability
d_r/q and moves one chip from r to r-1 modulo h. Choosing a queue can
be implemented by choosing one of the q chip labels uniformly; the
service of the actual ordinary input can instead retain its forced FIFO
chip identity. Only the COUNT process is used for the following law.
For a specific finite path omega of N events its probability is EXACTLY

    P_h(omega)=product_events d_departure/q
              =exp(H_h(omega)-N log q),
    H_h=sum_events log d_departure.                    (CL1)

This is not asserted to be the uniform law on legal finite ordinary
inputs or on their rank paths. The auxiliary process may include paths
which leave a prescribed finite physical array. No such paths are
inserted into the algorithm or used as independent actual states.

Map queue labels modulo g and sum their populations:

    D_r=d_r+d_(r+g)+d_(r+2g).

This is an exact strong lumping of the count Markov process. At any
coarse state the probability of a coarse departure r is D_r/q,
independently of the finer populations. Its departure changes D_r
and D_(r-1) by the same single-chip rule. Thus the total probability of
ALL fine paths with the prescribed coarse image bar(omega) is

    P_g(bar(omega))=exp(H_g(bar(omega))-N log q).

Dividing gives the exact individual conditional probability

    P_h(omega | bar(omega))
          =exp(-(H_g(bar(omega))-H_h(omega))).          (CL2)

Since every D_departure>=d_departure, this credit is nonnegative.
For nested divisor coarsenings the credits telescope on the ONE rank
path. Each H is between0 and N log q, so the total available credit
over the whole nested hierarchy is at most N log q. This bound buys
neither a fresh N log q at each level nor a resampled fine input.

For the actual strong-entry construction q=3^r-1, before a genuine
3^s-sort the input holds h=3^(s+1). The complete g=3^s sort preserves
the coarse threshold counts Z_r=sum_j z_(r+jg), so the coarse service
path in CL2 is precisely its actual output service path. All the pure
two parent-held passes that IMPLEMENT this column remain chargeable.

The desired useful inequality is still

    W_column <= C N+C(H_g-H_h),                        (CL3?)

uniformly on this ordinary held-q,h input class, or another inequality
with a similar telescoping total. If it held, O(log q) real columns
would cost O(N log q); reaching anchor g~q^(a-1), a<sqrt(2), would
feed the already paid all-N bootstrap. CL3 is NOT PROVED here.

CL2 suggests a possible actual encoding: a costly fine service trace
would have to require enough conditional bits given its coarse trace.
This needs an explicit reconstruction/code or equivalent inequality
for the successful comparison masks of the actual pure-two column.
Generic Shannon entropy of merging three runs, a low conditional
probability alone, or the existence of this auxiliary process do not
provide that reconstruction. Finite rank paths and FIFO identities
must remain compatible throughout. The joint-history route owns the
actual column fee research; this note supplies a possible proof language.

Important finite-input stress test for CL3, supplied to that route:
if N<=q/10 and h=3g is much smaller than q, the q-order is vacuous.
At an arbitrary h-sorted entry each z_r lies between0 and aboutN/h,
whereas L=(q+1)/h, so every d is close to L and D/d is bounded by an
absolute constant. Hence H_g-H_h=O(N), even though each g-chain can
contain an arbitrary ordinary three-sorted merger. A superlinear
pure-two merger on those chains would refute CL3 on the whole held
class. The stronger ACTUALLY GENERATED column-entry subclass must not
be replaced by all held-q,h inputs. No CL3 theorem is asserted here.

Fresh exact-Fraction enumeration checked269 finite auxiliary fine paths
and their whole coarse fibers through six hops at(h,g,q)=(6,2,5),
(9,3,8),(3,1,2). Both coarse fiber mass and conditional product identity
passed. This checks CL1--CL2 only; it supplies no move domination.
