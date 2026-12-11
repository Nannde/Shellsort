# Weighted smooth-coin counting removes the recursive Green length loss

2026-10-11. Independent analytic supplement to the recursive actual
Green construction developed by retree_61. Shared main unchanged.
The counting theorem below concerns arbitrary representations, so it
applies to that construction without assuming its greedy representation
is length-minimal. It supplies no new recursive-input proof and does
not duplicate the construction's actual-trajectory analysis.

## A uniform weighted counting theorem

Let h=2^A3^D>1, S=A+D>=1. Let C_h be the distinct Pratt coins q>h.
Suppose T is any set of h distinct nonnegative integers in [0,5hS],
each represented as a nonnegative integer multiset of coins in C_h.
For t in T, choose any such representation and let L(t) be its length.
There is an absolute epsilon>0 such that

    #{t in T: L(t)<=epsilon S} <= 2^(3S/8),
    sum_{t in T} L(t)
       >= epsilon S[h-2^(3S/8)] >= c hS.             (G1)

In fact the first bound holds for the number of all distinct integers
in [0,5hS] admitting any representation of that short length. Thus it
also lower-bounds the minimal coin count, and hence every canonical
representation used by the recursive Green input.

## Dyadic shells give Boltzmann mass O(S)

For j>=0, a fixed exponent of 3 permits at most one exponent of 2 in
[2^j h,2^(j+1)h): its logarithmic interval has length exactly one.
The possible 3-exponents number at most

    log_3(2^(j+1)h)+1 <= S+j+2 <= (j+3)S.

Here h<=3^S and S>=1. Consequently for every fixed lambda>0,

    Z_h(lambda) := sum_{q in C_h} exp(-lambda q/h)
       <= K_lambda S,
    K_lambda := sum_{j>=0} (j+3) exp(-lambda 2^j) < infinity. (G2)

For an explicit elementary constant one may replace K_lambda by

    Kbar_lambda = r(3-2r)/(1-r)^2,  r=exp(-lambda),

using 2^j>=j+1. The dyadic expression is sharper; either is sufficient.

The estimate keeps the total coin-value budget. Counting all coins up
to 5hS merely as O(S log S) equally priced choices loses this information
and introduces an avoidable denominator in the length lower.

## The two-parameter multiset generating function

For 0<t<1 define

    F_h(t,lambda)
      = product_{q in C_h}(1-t exp(-lambda q/h))^(-1).

The infinite product converges by (G2), and its nonnegative expansion
runs over all finite coin multisets R, weighted by

    t^(length(R)) exp(-lambda value(R)/h).

The logarithm has the uniform bound

    log F_h <= [t/(1-t)] Z_h(lambda).                (G3)

Take lambda=(log 2)/40. Choose

    t=min(1/2, (log 2)/(16 K_lambda)),
    epsilon=(log 2)/(8 log(1/t)).

A multiset of value at most 5hS and length at most epsilon S contributes
at least t^(epsilon S) exp(-5lambda S). Therefore its total count obeys

    count <= exp(5lambda S) t^(-epsilon S) F_h,
    log count <= (log 2)S/8 + (log 2)S/8 + (log 2)S/8
              = (3 log 2)S/8.                      (G4)

The first term is the value budget, the second the length budget, and
the third follows from t<=1/2 and (G2)--(G3). Distinct integers with
short representations can be injected into these multisets by choosing
one representation each; different integer values cannot use the same
multiset. Thus count bounds the number of short integers as well.
Since h>=2^S, the short fraction is at most 2^(-5S/8), and (G1) follows,
with c=epsilon[1-2^(-5/8)]>0. All constants are independent of h,A,D.
There is no asymptotic inference from finite representation statistics.

## Consequence for the actual recursive Green input

The separate retree construction has complete band A_h of h endpoints,
maximum M_h<=h(1+4S), and reflected support

    T_h=M_h-A_h=A_h-h.

Its input recursively orders semigroup-birth groups, maintaining their
actual occupation until their birth inputs. It proves a same-input
restricted-trajectory lower

    W_h(pi_h^rec) >= C_h^rec
       = sum_{t in T_h} L_h^rec(t),                  (G5)

where the canonical decomposition of t uses only smooth coins >h,
and their sum is exactly t. The identity is also
C_h^rec=sum_nodes(|T_node|-1). Child payment is chronological before
its parent's birth, so this is a sum of actual Green charges, not
independent maximizers from different inputs.

Every t<=M_h-h<=4hS, so (G1) applies directly, using the looser 5hS
budget for clean constants. Together with the separate construction,

    W_h(pi_h^rec) >= c h[v2(h)+v3(h)].               (G6)

Thus the counting loss log log S is unnecessary. This conclusion uses
the actual recursive-input theorem (G5); weighted counting alone would
only prove a statement about representation lengths, not sorting moves.

## Same-input global shell packing

Use the established complete-band shell: for t_B=log2 B let
X=B/[2(1+4t_B)] and

    h_a=2^a 3^(floor(log_3(X/2^a))),
    0<=a<=floor(log2 X).

There are Theta(log B) distinct bands with X/3<h_a<=X and
S_a=v2(h_a)+v3(h_a)=Theta(log B). All their complete endpoints and
eligible differences fit below B/2. Different birth bands have disjoint
continuous rank ranges, so their chosen recursive internal inputs can
be embedded simultaneously by actual future-band autonomy. Therefore
one global birth-compatible input has

    protected cost >= sum_a c h_a S_a
                   = Omega(B log B).               (G7)

It may have additional Green and old-old costs. Formula (G7) is a
successful-move lower for this explicit full-Pratt input architecture,
not just comparison overhead. It does not show a constant fraction of
E_B=Theta(B log B log log B), nor close the universal Poonen comparison
gap to Pratt's Theta(B log^2 B) overhead.

## What remains for a larger common reserve

This analytic improvement strengthens the actual recursive Green
construction itself, before using transferred ancestor flux. To reach
a positive fraction of static E_B, another factor log S remains for
complete-band protected costs. The present counting method cannot
provide that factor: every chosen representation has value <=4hS and
each coin >h, so its length is <4S. Hence its total Green-length
certificate is itself <=4hS. Any lower of order hS log S must charge
additional actual old-old or dynamically regenerated reserves; it
cannot come solely from this representation-length certificate.

This is an architecture capacity, not an upper on W_h or the full actual
trajectory. It identifies the remaining source precisely: payment beyond
recursive first-birth Green charges, on the same internal input or a
proved compatible refinement.

## Independent verification

verify_agent_weighted_smooth_coin_length_61.py independently reconstructs
finite birth bands using semigroup DP, computes minimal coin counts,
checks the canonical greedy coin decomposition and its exact total value,
audits the shell Boltzmann bound and convergent-product inequalities,
and counts short multisets exactly for small parameters. It does not
reimplement the retree actual-input proof. That construction and root's
independent actual audit are separate dependencies for (G5)--(G7).

Successful independent audit: 33 complete birth bands, 4,487 endpoints,
14,178 canonical coin steps, 1,716 shell-density checks, 132 weighted-mass
checks, 50 exact short-multiset cases and 450 generating-function inequalities.
Using Kbar instead of K gives explicit conservative epsilon about 0.00767867
and uniform length-density constant about 0.00269967; these finite calculations
illustrate the proof constants and do not establish the asymptotic claim.

