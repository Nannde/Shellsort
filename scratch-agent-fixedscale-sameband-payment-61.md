# Fixed-scale same-band tail potentials and their unclosed global payer

2026-10-10. Independent research note; main manuscript unchanged. This
strengthens the transport interface beyond the linear-span potential T6.
It supplies rigorous fixed-scale upper and lower certificates, not a new
asymptotic theorem for complete Pratt canonical input.

## Exact monotone-span drop under a same-band swap

Let the original birth bands be contiguous rank intervals. For any
nonnegative nondecreasing function f on positive physical distances, set

\[
 \Phi_f(x)=\sum_{i<j, x_i>x_j, \mathrm{band}(x_i)=\mathrm{band}(x_j)}f(j-i).
\tag{FSP1}
\]

Consider an inverted same-band swap of ranks a>b at positions i<j,
gap g=j-i. Its exact drop is

\[
\begin{aligned}
\Phi_f(x)-\Phi_f(x')={}&f(g)\\
&+\sum_{k<i,\ b<x_k<a}[f(j-k)-f(i-k)]\\
&+\sum_{k>j,\ b<x_k<a}[f(k-i)-f(k-j)]\\
&+\sum_{i<k<j,\ b<x_k<a}[f(k-i)+f(j-k)].
\end{aligned}
\tag{FSP2}
\]

Every displayed intermediate rank belongs to the same band because the
band is a contiguous rank interval. Third tokens below b or above a do
not affect this sum: inside the swapped interval an old inversion is
replaced at the same physical position pair; outside, the two inversion
distances merely exchange. A third rank strictly between b and a either
has a single outside inversion shortened, or has both inside inversions
removed. The swapped pair itself contributes f(g). This proves (FSP2),
and in particular

\[
 \boxed{\Phi_f(x)-\Phi_f(x')\ge f(g).}
\tag{FSP3}
\]

Taking f(s)=s recovers the exact linear drop g(a-b). Taking a step function
gives a fixed physical-scale potential

\[
 Q_H(x)=\#\{i<j:x_i>x_j,\ \mathrm{band}(x_i)=\mathrm{band}(x_j),\ j-i\ge H\}.
\tag{FSP4}
\]

Every same-band swap is nonincreasing for Q_H, even when its gap is <H.
For a gap g>=H, its drop delta_H satisfies the useful two-sided bound

\[
 \boxed{1\le\delta_H\le2g-1.}
\tag{FSP5}
\]

For the upper estimate in (FSP2), the inside sum has at most 2(g-H)
nonzero terms, and the two outside windows have at most 2(H-1) terms.
Adding the swapped pair gives 1+2(g-H)+2(H-1)=2g-1. This bound does not
assume Pratt, matching, or any special rank-span distribution.

These are aggregate transport inequalities. Individual same-band pairs
can move to larger physical spans during a same-band swap; (FSP2) pays
this by the simultaneous motion or death of other inversions. No
physical-span-monotone particle lineage is being asserted.

## Exact cross-band input and the gap-weighted payer

For a cross-band swap a>b at i<j=i+g, A=band(a), C=band(b), the change
in Q_H is obtained by replacing every span weight in (T4) of
`scratch-agent-sameband-span-transport-61.md` by its indicator >=H.
Its positive terms have two sources:

* New same-band entries inside the jump, with spans k-i or j-k at least H.
* Existing outside same-band inversions that move outward across the
  threshold H; their old span s satisfies s<H<=s+g.

Its negative terms remove inside inversions, or move outside inversions
inward across H. If g>=H, each endpoint has at most g-H contributing
inside positions and H-1 contributing outside positions. Thus

\[
 \boxed{|\Delta Q_H|\le2(g-1)\qquad(g\ge H).}
\tag{FSP6}
\]

The condition g>=H is essential. When g<H, an outside window has g
positions and only the weaker |Delta Q_H|<=2g follows. An adjacent
cross-band swap may move an existing same-band inversion from span 1 to
span 2, despite having no new entry; hence 2(g-1) is not a valid bound
outside its stated range.

For canonical input Q_H(initial)=0. Therefore for the actual descending
schedule prefix consisting of gaps >=H,

\[
 \#\{\text{same-band swaps in that prefix}\}
 \le\sum_{\text{cross swaps in prefix}}(\Delta Q_H)_+.
\tag{FSP7}
\]

This is a justified transport-weighted same-input upper. Its cuts have a
fixed physical threshold, so there is no time-dependent division by gap
and no free residual-potential rescaling as in T6. However (FSP6) charges
physical gap g, not just one unit per cross swap. It does not by itself
convert (FSP7) into a polylogarithmic cost budget.

## Disjoint dyadic bins: exact balance and a sufficient global gate

Let J_H=[H,2H), H=1,2,4,..., be the disjoint gap bins. In a descending
word, each occupied bin is a contiguous sequence of passes. Let x_H^- be
the state before its first pass and x_H^+ the state after its last pass.
Set

\[
 D_H=\sum_{\text{cross swaps with }g\in J_H}\Delta Q_H,
 \quad
 U_H=Q_H(x_H^-)-Q_H(x_H^+)+D_H.
\tag{FSP8}
\]

The cross input D_H is **signed**. Exact telescoping gives

\[
 U_H=\sum_{\text{same-band swaps with }g\in J_H}\delta_H\ge0.
\tag{FSP9}
\]

If Y_H is the number of these same-band swaps, then (FSP5) gives

\[
 \boxed{\frac{U_H}{4H-3}\le Y_H\le U_H.}
\tag{FSP10}
\]

The denominator uses integer g<=2H-1, hence 2g-1<=4H-3; it is one at
H=1. Every same-band swap lies in exactly one J_H. Thus the legitimate
global sum is

\[
 \boxed{\sum_H\frac{U_H}{4H-3}\le\sum_jY_j\le\sum_HU_H.}
\tag{FSP11}
\]

No same-band swap is counted in several prefixes in (FSP11). In contrast,
mechanically summing (FSP7) over H would count the same large-gap swap
repeatedly and is not this binwise certificate.

The concrete sufficient gates for the requested conclusions are now:

* An upper o(B log^2 B) follows if
  sum_H[ D_H+Q_H(x_H^-)-Q_H(x_H^+) ]=o(B log^2 B).
* An upper O(B log B), or a polylogarithmic bound relative to
  B+sum(Gamma+X), follows if the same signed binwise flux sum has the
  corresponding bound.
* A lower Omega(B log B) follows if
  sum_H U_H/(4H-3)>=c B log B. One sufficient implementation is that
  Omega(log B) distinct bins have U_H>=c' B H.

These are sufficient conditions on the actual canonical history, not
established estimates of that history. Because Q_H changes with H, the
boundary terms Q_H(x_H^-)-Q_H(x_H^+) do **not** automatically telescope
between neighboring bins. A proposed global payer must explicitly
allocate each bin's signed cross input and its incoming/outgoing Q_H
inventory. Dropping all terminal Q_H terms, or separately charging every
prefix inventory, throws away cancellation and may overpay badly.

For complete Pratt, cross swaps are exactly the Green and old-cross
moves, whose total is B-1+sum X. Their crude payer in one bin is
sum 2(g-1)<= (4H-4) times its cross-swap count. The unresolved step is to
remove this H loss together with controlling the signed inventory flux
across bins. No matching argument here already provides that removal.

## Why inverse rank-LCA weights regenerate on canonical Pratt

One may hope to replace rank-interval monotone weights by reciprocal
subtree size so an endpoint's many child entries have only harmonic
cost. That replacement loses same-band monotonicity even on the actual
complete Pratt canonical orbit.

Use B=32 and its full Pratt word from the transport note. Just before
the gap-3 swap at positions (12,15), ranks are (14,13). Their original
birth band is {11,12,13,14,15}. The relevant current positions are

    rank 14 at 12, rank 13 at 15, rank 12 at 17.

Take a tree for that band with root split {11}|{12,13,14,15}, and split
the right subtree into {12,13}|{14,15}. Within each pair, use weight
1/(number of leaves in its LCA subtree), and retain only physical spans
>=4. Before the same-band swap, the only contributing pair in this band
is (14,12), span 5, LCA size 4, giving potential 1/4. After it, that pair
has span 2 and leaves the physical tail; pair (13,12) has span 5 and
LCA size 2, giving potential 1/2. The swapped pair itself has span 3<4.
Therefore this weighted tail increases by 1/4 during a **same-band**
smaller-gap event, without an external cross-band payer at that event.
Using inverse rank span gives the analogous increase 1/2 to 1.

This does not rule out a hierarchy with an explicit internal regeneration
budget. It rules out treating those reciprocal weights as fixed-scale
monotone same-band potentials charged solely by cross-band events.
Rank-interval inclusion-monotone weights, such as positive rank-span
tails or threshold-crossing weights, have a safe uncrossing inequality;
their inverse analogues require an additional source term.

## Validation and the unclosed result

`verify_agent_sameband_span_transport_61.py` verifies the exact f-drop,
fixed-scale bounds, and cross bound alongside the earlier identities on
small exhaustive permutations and contiguous band partitions. It also
replays the above canonical Pratt inverse-LCA event with exact rational
weights. Root independently audited Q_H monotonicity and its own-pair
drop on all full-rank permutations up to seven ranks.

The results here are fixed-scale payment lemmas, a disjoint-bin upper/
lower interface, and a canonical failure of reciprocal-LCA monotonicity.
The global signed cross-input/inventory payer in (FSP11) is active and
unclosed. Neither Omega(B log B) nor o(B log^2 B) for sum Y has been
proved by this work.
