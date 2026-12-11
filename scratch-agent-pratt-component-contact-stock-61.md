# Joint rank/support contacts and median budgets for destroyable stock

2026-10-11. Independent addendum; registered stock and source files unchanged.
Uses the final feasible-gate component partition P, Green-only slot map f,
and component-sorted state z from the terminal component certificate.

## Exact decomposition into component contacts

For distinct components A,B define

\[
 \Delta_{AB}=\operatorname{Inv}_{A,B}(f)
                       -\operatorname{Inv}_{A,B}(z),
\]

where Inv_AB counts inverted pairs with one rank in each component. Then

\[
 K_h^0-K_h^{\rm act}=\sum_A I_A^0+
                     \sum_{\{A,B\}}\Delta_{AB}.    \tag{1}
\]

Every Delta_AB is nonnegative. To see this, sort A, then B on their own final
slots. The one-component outside-token formula in the rank-hole note gives
a nonnegative decrease against each outside rank separately. Apply it to
B's ranks while sorting A and to A's ranks while sorting B. Other components
do not move A or B, so the resulting cross inventory is exactly Inv_AB(z).

Define the bounding rectangle

\[
 R_A=[\min A,\max A]\times
            [\min_{a\in A}f(a),\max_{a\in A}f(a)].
\]

If A and B have disjoint rank hulls, every rank of one is smaller than every
rank of the other. Their cross inventory depends only on the occupied slots,
so sorting cannot change it. If their physical hulls are disjoint, it depends
only on the two rank sets. Therefore

\[
 \Delta_{AB}=0\quad\text{unless }R_A\cap R_B\ne\varnothing,
 \qquad 0\le\Delta_{AB}\le |A||B|.                 \tag{2}
\]

Degenerate rectangles for singleton components are included. A singleton
rank lying inside both hulls of another component can have positive uptake.

The rank-hole budget can be retained pair by pair. Put

\[
 q_{AB}=2\sum_{b\in B}\min(s_A(b),|A|-s_A(b))
       +2\sum_{a\in A}\min(s_B(a),|B|-s_B(a)),
 \quad s_A(c)=\#\{a\in A:a<c\}.
\]

Sorting A then B and using the one-token bound proves Delta_AB<=q_AB.
Consequently the joint budget

\[
 \boxed{J_h=\sum_{\{A,B\}:R_A\cap R_B\ne\varnothing}
                   \min(|A||B|,q_{AB})}
\]

satisfies

\[
 \boxed{K_h^0-K_h^{\rm act}\le\sum_A I_A^0+J_h,
       \qquad J_h\le\sum_A Q_A.}                  \tag{3}
\]

The last inequality holds because summing q_AB over all component pairs
counts each missing-rank contribution to each Q_A exactly once. Unlike the
rank-only bound, (3) excludes disjoint final-support hulls and caps each
contact by its finite cross-pair capacity. This is an analytic refinement,
not an assertion that every rectangle contact activates.

## A conditional contact-exposure criterion

Let N(A) be the other components whose rectangles meet R_A, and set

\[
 E_A=|A|-1+\sum_{B\in N(A)}|B|.
\]

By I_A^0<=binom(|A|,2) and (2),

\[
 K_h^0-K_h^{\rm act}\le\tfrac12\sum_A |A|E_A.     \tag{4}
\]

Thus a uniform E_A<=K S proves stock O(hS)=O(C_h) for that family. A weighted
average bound sum_A |A|E_A=O(hS), or the sharper sum_A I_A^0+J_h=O(hS), also
suffices. None is proved for all recursive inputs. Large rectangles may
meet despite weak actual uptake, so replacing Delta_AB by |A||B| can overpay.

## Median dispersion and a merge bridge

For a component A of size m choose any median t_A and define

\[
 \Phi(A)=\sum_{a\in A}|a-t_A|.
\]

For sorted ranks a_1<...<a_m,

\[
 \Phi(A)=\sum_{j=1}^{m-1}(a_{j+1}-a_j)\min(j,m-j),
 \quad
 Q_A=2\left(\Phi(A)-\left\lfloor\frac{m^2}{4}\right\rfloor\right).
\]

The first identity sums the adjacent gaps crossed by each rank's distance
to a median. The second subtracts the unit gaps of m consecutive ranks.
Combining this exact identity with the rank-hole bound gives

\[
 \boxed{K_h^0-K_h^{\rm act}
       \le2\sum_A\Phi(A)-\sum_A\lfloor |A|/2\rfloor.} \tag{5}
\]

Indeed binom(m,2)-2floor(m^2/4)=-floor(m/2). A conditional total median
dispersion O(hS) therefore suffices, even without a uniform maximum diameter.

For one chronological merge A,B, median dispersion has nonnegative uptake

\[
 0\le\Phi(A\cup B)-\Phi(A)-\Phi(B)
       \le\min(|A|,|B|)|t_A-t_B|.                  \tag{6}
\]

The lower bound follows because minimizing the combined absolute deviations
over one center cannot improve the sum of separate minima. Choosing t_B as
the union's candidate center and using the triangle inequality gives the
upper |A||t_A-t_B|; choosing t_A gives the other upper. If the two complete
median intervals overlap, a common minimizing center makes uptake zero.

Starting from singletons, these uptakes telescope to sum_A Phi(A). Hence

\[
 K_h^0-K_h^{\rm act}
 \le2\sum_{\rm merges}\min(|A|,|B|)|t_A-t_B|.      \tag{7}
\]

This is a precise small-side median-bridge budget. It is not bounded here
by the physical gate q or by C_h; the conservative activation test uses
extreme ranks, while median separation can reflect inherited components.
Any proof of an O(hS) bridge sum would close this stock route, but a generic
small-to-large argument alone leaves the bridge lengths uncontrolled.

## Audit and remaining obstacle

`verify_agent_pratt_component_contact_stock_61.py` independently reconstructs
the feasible components, audits every pair's nonnegative cross-stock loss,
both rank and support zero conditions, (3)--(5), and every merge's median
uptake and bridge bound. All 26 inputs from the previous note passed: 559,406
component-pair audits, 751 median-merge audits, 1,991 rectangle contacts, and
1,572 positive pair losses.

At h=64, internal stock is 6 and the two positive rectangle contacts lose
4 more, giving the exact stock loss 10. At h=243, internal stock is 222 and
actual cross-component loss is 712. There are 213 rectangle contacts, but
their crude product budget is 6,946; the joint capped rank-hole budget is
3,110, below the rank-only Q total 3,252. It still exceeds actual uptake.
At h=1024 the joint budget is 4,068 rather than rank-only 6,856, while actual
cross loss is 1,244. These are formula audits and examples of slack, not
asymptotic estimates.

The proven reductions identify three possible analytic routes: weighted
joint-contact exposure, capped rank-hole contact stock, and median bridges.
The obstacle in each is a missing bound tying the relevant component geometry
to the recursive coin certificate. No global O(C_h) stock theorem is claimed.
