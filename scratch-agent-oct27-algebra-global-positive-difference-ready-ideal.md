# Exact positive-difference replacements and a two-generator ready ideal

2026-10-27. This extends RK's same-residue replacement by an exact
characterization of every one-pass replacement certified by positive
closure. It also gives a closed two-pass bridge from any coprime
two-generator entry. It does not prove the requested whole-prefix
subquadratic-logarithmic fee bound.

Priority: the ready holes here are the classical **fundamental gaps**.
The two-rectangle classification used in PD4 is Rosales (2005), Theorem9,
restated with a short Apéry proof as Theorem3 of Elizeche--Tripathi,
*Some Results on Fundamental Gaps in Numerical Semigroups*, Journal of
Integer Sequences24 (2021), Article21.2.3:
https://web.iitd.ac.in/~atripath/publications/FGaps.pdf . It is not a new
classification. The application developed here takes its two minimal
positive translates as an actual two-pass matching acquisition, and uses
the translate relation as the exact replacement criterion for paid words.
The elementary proof is retained to make the physical application
self-contained.

## PD1. A ready pass adds exactly one translate

Let S be the actually retained positive additive semigroup, with 0
included for notation. Suppose x>0 and 2x,3x belong to S. Then

    <S,x> = S union (x+S).                         (PD1)

Indeed every integer k>=2 is a nonnegative combination of 2 and 3,
so kx already belongs to S. A positive combination with exactly one x
is in x+S, and all combinations with two or more x's are already in S.

Consequently a truly ready x-pass retains an old requested distance d
after its completion if and only if

    d belongs to S OR d-x belongs to S.            (PD2)

This is exact for positive-closure certification. It does not rule out
an order that happens to hold on one numerical input without being in
the retained semigroup. No such data-dependent accident is used here.
RK's condition d-x being a nonnegative H multiple is a special case.
PD2 can use any actual held positive combination as its difference,
and one paid x can satisfy several old requests at the same checkpoint.

There is also an exact linear-time arithmetic update. With Apéry vector w
modulo a held H, immediately after this genuinely ready x-pass,

    w'_r=min(w_r, x+w_((r-x) mod H)).                (PD1a)

All right-hand values use the same OLD vector. This is immediate from
PD1 and does not need repeated shortest-path relaxation. It reduces
offline semigroup computation, not the charged physical pass count.

## PD2. Replacement of an entire real ready word

Suppose d_1,...,d_m is an original truly ready word from S_0. Maintain
a new actual retained state T, initially S_0. Before original request
d_i, skip if d_i is already in T. Otherwise choose any x_i>0 such that

    2x_i,3x_i,d_i-x_i belong to T.

Execute the actual complete-insertion x_i-pass and update T=<T,x_i>.
The candidate x_i=d_i is always feasible, because previous new states
contain their original states by induction. PD1/PD2 then show that the
new state contains the original state after every checkpoint. Every
executed pass is genuinely matching and costs TOTAL<=3n, scans<=n.
At most m passes execute. Selection uses retained gaps only and is
independent of numeric input values. The final positive-closure output
certificate of the old word is preserved, including old root caps.

The new permutation need not equal the old macro endpoint. A theorem
that requires unchanged numerical macro outputs cannot be imported.

## PD3. Exact finite candidates and the ready-hole antichain

Let H belong to T and w_s be its true Apéry minimum in residue s mod H.
For each s define the smallest positive ready representative

    b_s=max(1,ceil(w_(2s)/2),ceil(w_(3s)/3)),
    u_s=s+H max(0,ceil((b_s-s)/H)).

Only candidates with u_s<w_s can improve the semigroup. An unheld old
request d has a legal replacement in residue s exactly when

    d>=u_s AND d-u_s>=w_((d-u_s) mod H).            (PD3)

If a larger ready x in that residue could replace d, then x-u_s is a
nonnegative H multiple and d-u_s=(d-x)+(x-u_s) is also held. Thus
searching the at most H displayed minima is complete, including all
cross-residue replacements. Taking the least numerical feasible u_s
is the smallest possible one-pass positive-closure replacement.

Remove u_s if u_s-u_r is in T for some smaller remaining ready minimum
u_r. The surviving set A is an antichain for the actual semigroup order.
Every ready hole is in A+T. Conversely each element of A+T that is not
already in T is ready. Therefore A is the unique minimal generating
set of the ready-hole ideal, and is sufficient for every PD3 request.

This identifies the quantitative issue: embedding dimension of T alone
does not by itself bound the number of actual requests that remain
after repeatedly recomputing this antichain. A proof of a small
cumulative antichain price, or a stronger output progress per selected
translate, is still needed for the requested all-size fee saving.

## PD4. Closed form at a genuine two-generator entry

Let T=<a,b> with 2<=a<b, gcd(a,b)=1. Define, omitting a term if its
displayed residue index is at least a,

    r_1=ceil(a/2),   k_1=floor(b/3),   x_1=b r_1-a k_1,
    r_2=ceil(2a/3),  k_2=floor(b/2),   x_2=b r_2-a k_2.

The set of all ready holes is exactly

    [(x_1+T) union (x_2+T)] minus T.               (PD4)

Redundant x_i can be omitted using PD2. Each x_i itself is positive,
not in T, and truly 2/3-ready. Thus at most two actual matching passes
acquire ALL currently ready holes of the original two-generator state.
This includes the real entry <H,H+1>; there is no supplied near-H table.

Proof. Every positive hole has its unique form

    x=b r-a k,  0<=r<a, k>=1.

Its double belongs to T exactly when

    2k<=b floor(2r/a),

and its triple belongs to T exactly when

    3k<=b floor(3r/a).

The double condition forces r>=ceil(a/2). For
ceil(a/2)<=r<ceil(2a/3), the two conditions reduce to k<=floor(b/3).
For ceil(2a/3)<=r<a, they reduce to k<=floor(b/2). In either interval,
subtracting its displayed x_i from x gives

    x-x_i = b(r-r_i)+a(k_i-k),

a nonnegative combination of the actually held a,b. This proves the
forward inclusion; PD1 and positive closure give the reverse inclusion.
Positivity follows from x_1>=ab/6 and x_2>=ab/6 before rounding.

If C=(a-1)(b-1) is the conductor of the two-generator entry, every
x>=ceil(C/2) has its double and triple at least C. Therefore the actual
state after these at most two passes has conductor

    C_new<=ceil(C/2), TOTAL<=6n, scans<=2n.         (PD5)

This is a genuine constant-factor conductor contraction at constant
paid cost. It is not yet an exponent contraction: repeating PD4 is
not valid after the first bridge because the actual state generally
needs more than two generators. Restarting with only a,b gives exactly
the same already acquired holes and no additional progress.

The companion new checker verifies the displayed ready-hole ideal
against independent Dijkstra semigroups for small coprime a,b. This is
an arithmetic check of the new closed formulas, not a rerun of an old
ordinary-input audit or an asymptotic inference from sampled costs.
