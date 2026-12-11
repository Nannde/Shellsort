# Threshold matching-capacity corrections cannot supply the desired linear potential

2026-10-14. Root alone. All-size counterexamples for TWO explicitly
defined potential candidates, not a rejection of all geometry-aware
potentials. Not Lean-verified. Follows397's exact threshold interface.

## The candidate definitions

At threshold n of one actual H-macro array, let the eligible binary
chain graph have sources i with left rank>=n, sinks j with right rank<n,
and edges i<=j. Write p_n,q_n for source and sink counts, c_n=max(p_n,q_n),
and mu_n for the graph's maximum matching cardinality. Define

    Psi_global(x)=sum_n [h_(c_n)−h_(c_n−mu_n)].

This replaces397's complete-graph matching capacity min(p_n,q_n) by
the AVAILABLE chain capacity mu_n, retaining the same global harmonic
denominator. The finite chain maximum matching is exact: scan sinks
in increasing coordinate order, matching each with the smallest unused
source at or below that coordinate, if present. Exchanging that source
with a larger source in any maximum matching never reduces future
feasibility, proving greedy optimality. An unmatched initial sink below
all remaining sources is unusable and can be discarded.

A second candidate first deletes isolated source and sink vertices
at EACH current threshold, uses remaining counts p'_n,q'_n and
c'_n=max(p'_n,q'_n), and sets

    Psi_active(x)=sum_n [h_(c'_n)−h_(c'_n−mu_n)].

Both are nonnegative, and both vanish exactly when the current actual
macrograph has no inversions. They retain only threshold capacities,
not the ONE numeric-rank path's finer joint geometry.

## Global counts underprice a legal H-move input by a factor Theta(H)

Take395's ordinary paired input

    x_H=(1,3,...,2H−1 |0,2,...,2H−2).

At even thresholds n=2r, eligible source coordinates are r,...,H−1
and sink coordinates0,...,r−1, so no edge exists and mu_n=0. At odd
thresholds n=2r+1 there is exactly ONE available edge, L_r,R_r;
mu_n=1 and c_n=max(H−r,r+1). Hence

    Psi_global(x_H)=sum_(r=0)^(H−1)1/max(H−r,r+1)=Delta_H<=2,

with Delta_H->2 log2 as proved395. But the actual only active color
d=0 executes H exchanges, after which the actual graph is completely
ordered and Psi_global=0. Thus EVERY word has W=H and
W/Psi_global=Theta(H). No fixed multiple of this candidate provides
either an initial expectation upper or a one-effective-step payment.
Adding an O(1) constant cannot repair the initial upper.

This is stronger than395's failed constant-Phi drift transfer: there
Phi(initial) was Theta(H) but retained inaccessible terminal reserve;
here deleting that reserve also deletes necessary initial budget.
No global-compared-to-active terminal cancellation can be ignored.

## Removing isolated vertices recovers this input, but pays H log H elsewhere

For the same paired input, each nonempty odd-threshold graph consists
of one active source, one active sink and their single edge. Therefore
Psi_active(x_H)=H, the correct first-pass budget.

Now take the standard half rotation

    y_H=(H,H+1,...,2H−1 |0,1,...,H−1).

For1<=n<=H, the n LOW right sinks are0,...,n−1, and after isolated
sources are removed the n active left sources are also0,...,n−1.
The eligible graph has diagonal matching size n, so c'_n=mu_n=n.
For H<n<2H the analogous active sets both have size2H−n and share
that-size diagonal matching. Thus EXACTLY

    Psi_active(y_H)=h_H+2 sum_(n=1)^(H−1)h_n
                  =(2H+1)h_H−2H=Theta(H log H).

198 already proves this actual random-COLOR input has expectation
E_H=sum_(r=0)^(H−1) f_r<2H, with E_H/H->2; diagonal0 FIRST costsH
and makes all later colors inert. The new claim is the exact excess
budget of Psi_active, not a new cost formula for y_H.

Hence the isolated-vertex repair cannot be an O(H)-bounded potential
on all inputs. This is a simultaneous SAME-input overcount across its
thresholds; no supremum/input interchange is involved. For any fixed
positive coefficient C, C Psi_active still has Theta(H log H) worst
initial budget. These facts do not exclude a different normalization,
a nonlinear joint subtraction, or a compensating signed interface.

## Psi_active is not even monotone through all real successful passes

An ordinary H=3 input

    z=(4,2,5 |0,3,1)

under diagonal d=1 (gap4) makes two successful exchanges, yielding

    z'=(3,1,5 |0,4,2).

Direct threshold matching evaluation gives

    Psi_active(z)=31/6,  Psi_active(z')=11/2,

so it INCREASES by1/3 despite successful sorting exchanges. This
does not by itself refute an averaged drift inequality; it rejects
using it as a deterministically decreasing residual budget. Deletion
of some competing vertices can lower c' without lowering mu, raising
the harmonic contribution of a surviving threshold even as its
eligible graph shrinks. Such a normalization needs an explicit price
for changing its denominator.

## Research implication and scope

These candidates are concrete tests of adding geometry to397. They
do not solve the cumulative signed-debt gate. Global normalization
underprices isolated adjacent-rank traffic, while per-threshold active
normalization independently charges the same half-rotation structure
many times. A useful joint correction must retain both local available
geometry and cross-threshold numeric-input compatibility, or account
for normalization changes by a signed budget.

The verifier computes matching cardinality both by the greedy chain
rule and by independent exhaustive vertex assignments on bounded
states; literal standard insertion checks all small color words for
the paired and rotation inputs. Large parameter identities have direct
finite checks, while the all-size formulas follow from the explicit
threshold graphs. Main worst-case matching and secondary uniform-INPUT
expected TOTAL NlogN remain OPEN/ACTIVE. These failures do not establish
a superlinear general macroband cost or a universal Shellsort lower.

Completed independent audit:41066 complete small numeric states,
285914 greedy/exhaustive threshold maximum-matching agreements,
5913 complete paired color words and5913 complete rotation color words;
100 direct parameter identities and the explicit nonmonotone pass.
The all-size formulas follow from the displayed threshold graphs,
not extrapolation from these bounded checks.
