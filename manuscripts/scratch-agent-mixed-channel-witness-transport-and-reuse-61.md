# Mixed-channel witness transport, tagged reuse, and the regeneration term

Agent 61 continuation, 2026-10-11. These statements concern exact ancestor export and temporal accounting. They give a positive invariant-pool mechanism and a limitation of tagged witness lifetimes. The retained construction uses only two actual sorted gaps; it is not claimed compatible with a complete older prefix. All previously frozen files remain untouched.

## 1. A mixed ancestor reserve and its exterior flux

Let J have rank children L,R with split m. The weighted cross-child d-defect is

\[
S_{d,J}^{RL}=
\sum_{a\in R}(a-m)\#\{c\in L:\operatorname{pos}(a)<\operatorname{pos}(c),
\operatorname{pos}(a)\equiv\operatorname{pos}(c)\ (d)\}
+\sum_{c\in L}(m-c)\#\{a\in R:\operatorname{pos}(a)<\operatorname{pos}(c),
\operatorname{pos}(a)\equiv\operatorname{pos}(c)\ (d)\}.
\]

This is the sum of two ordered rank-moment channels, and equals the sum of a-c over eligible inverted cross-child pairs.

Consider an actual inverted swap a>b at u<v, with both ranks in R. For an exterior c in L put

\[
e_z(c)=1[z<\operatorname{pos}(c),\ z\equiv\operatorname{pos}(c)\ (d)].
\]

The exact exterior contribution to the drop is (a-b)[e_u(c)-e_v(c)]. Summing c gives

\[
\Delta S_{d,J}^{RL}=(a-b)[E_{u\bmod d}(u)-E_{v\bmod d}(v)],
\quad E_r(z)=\#\{c\in L:\operatorname{pos}(c)>z,\operatorname{pos}(c)\equiv r\ (d)\}.
\]

The unweighted reserve is unchanged, because both endpoints have the same color. A swap within L has the analogous upper-exterior formula (a-b)[e_v(c)-e_u(c)], with e_z(c)=1[pos(c)<z,pos(c)=z mod d]. These formulas retain the rank-dependent credit that categorical ancestor cancellation removes.

Writing E_r(z)=bar E(z)+eta_r(z), the exterior difference separates exactly into

\[
\bar E(u)-\bar E(v)+\eta_{u\bmod d}(u)-\eta_{v\bmod d}(v).
\]

The first term equals the number of L tokens strictly inside (u,v), divided by d. The second is signed residue discrepancy at two physical cuts. Uniform total residue counts alone do not make this local discrepancy zero; uniformity is needed on the relevant exterior region/cut.

## 2. Exact identity transport for a fixed exterior witness pool

Fix c in L and a window in which c is stationary and the R/L spatial mask is fixed. Let P_c be the occupied R positions z with z<pos(c) and z=pos(c) mod d. The pool of oriented d-witnesses has one witness at each such slot. Every swap inside R preserves its cardinality.

An exact lineage transport exists:

- If neither endpoint slot is eligible, no pool witness changes.
- If both are eligible, transport each witness with its rank token; the two pool labels exchange physical slots and their weights stay fixed.
- If exactly one is eligible, keep its pool label at that eligible slot and replace its rank endpoint by the other swapped rank.

This gives a bijection between the initial and final pool labels. For a one-active replacement, its weight changes from oldrank-c to newrank-c. Let D_c sum the positive rank decreases of transported pool witnesses and U_c sum the positive rank increases. With H_c the sum of their weights,

\[
\boxed{D_c-U_c=H_c(\mathrm{entry})-H_c(\mathrm{exit}),\qquad
D_c\le H_c(\mathrm{entry})+U_c.}
\]

Thus the useful temporal regeneration term is upward rank replacement in the invariant pool, not merely an orientation birth or an ancestor activation. If U_c is paid or vanishes, the initial weighted pool pays its decreases. This conditional identity does not give a small initial capacity or a bound on U_c.

## 3. A fitting retained example with repeated tagged episodes and no ancestor swaps

Let d=8, q=9 mod24 with q>=33, and set p=q+24,h=q+18. Both retained gaps are divisible by3, and p=q=1 mod8,h=3 mod8. The fine condition holds because A=3q-h=2q-18>=48=2(p-q).

Choose N to be a power of4 with N>=q^2, and let c be the token originally at position N-24. Define raw values by the position residue modulo3:

\[
\mathrm{raw}_i=
\begin{cases}
0&i=1\pmod3,\\
1&i=2\pmod3,\\
2+1[i\in\langle p,h\rangle]&i=0\pmod3.
\end{cases}
\]

Lift by (N+1)raw_i+i and rank once. This is strictly p/h-sorted: retained steps preserve position modulo3, and semigroup membership is closed under both generators. Every modulo3=0 token has rank at least 2(N-1)/3 and is in the right child of the full dyadic rank root. The other two position classes have constant raw values and already sorted q-chains, because q is divisible by3. Therefore every successful q-swap has both endpoints in the root's right child. The root mask and unweighted root reserve remain unchanged throughout the entire complete pass. There is no root-LCA swap.

Let A be the token initially at0. It is the smallest raw3 token. Put T=floor(q/24). For 1<=t<=T, tq is not in the semigroup. Indeed a hypothetical tq=a(q+24)+b(q+18), with n=a+b<t, gives

\[
(t-n)q=24a+18b.
\]

The right side is divisible by6 and q is odd, so t-n is even and at least2. Hence 2q<=24n<=24(t-2), implying t>=q/12+2, a contradiction.

The first T later entries of q-chain0 consequently have raw2 and are increasing among themselves. Each insertion shifts only A one q step to the right. After t such insertions, A is at tq. Token c never moves; its q-chain is already sorted. Its position is0 mod8 and1 mod3, and its rank is (N-25)/3 in the root's left child. Throughout this window A stays before c and higher in rank, so their ordinary oriented inversion persists.

Nevertheless their d-compatibility alternates. At t=8s it is eligible; at t=8s+1 it loses eligibility. Thus the same tagged ordinary rank pair (A,c) has

\[
\left\lfloor\frac{T-1}{8}\right\rfloor+1
\]

eligible losses during the pass, and floor(T/8) intervening eligibility births, all produced by swaps at proper descendants of the root. This grows without bound as q grows despite root-mask invariance and absence of ancestor/root swaps.

A central high-fit choice is M=32768,r=128,q=M-47=32721,p=32745,h=32739. The loss47 lies in [32,96], delta24<=512, M>=16rd, and the fine margin is A=65424. Here T=1363, giving171 tagged eligibility losses and170 births. The large N is specified by a closed finite construction; the verifier checks its arithmetic and the actual q-chain insertion prefix without materializing all N positions.

## 4. The same example admits a multiplicity-one initial-pool allocation

Tagged reuse does not refute an alternative allocation to initial pool witnesses. At loss t=8s+1, A occupies eligible slot8sq immediately before the swap, and the inserted raw2 partner b_t replaces it at that same slot. For s>=1 the previous birth at t=8s had transferred the initial witness (b_(8s),c) to (A,c). The eligible slots8sq are distinct. Assign each tagged loss to that slot's initial witness; the allocation has multiplicity one.

It can even pay the positive weighted export in this construction. Every initial slot endpoint is a root-right modulo3=0 rank at least2(N-1)/3, while rank(c)=(N-25)/3. Its initial span is at least(N+23)/3. Any replacement credit a-b within that class is at most(N-1)/3. Thus the distinct initial witnesses each have enough span to pay the associated positive export.

This is a positive matching for the constructed trajectory, not a general injection theorem. It shows why counting tagged episodes alone would overstate an obstruction. The reusable mechanism is label-neutral pool transport; its remaining general obligation is the upward replacement traffic U_c and any pool admissions caused by exterior or ancestor motion.

## 5. Far-comb zero mode cancels exactly, but positive occupation need not cancel

For F_d(D)=1[D>0,d divides D] and D>q, the corner kernel is

\[
\Psi(D)=2F_d(D)-F_d(D-q)-F_d(D+q).
\]

On each complete residue block its mean is zero. For q=1 mod d it is the residue comb with coefficients2 at0 and -1 at each of +/-1. If d divides q, it vanishes at every far D. More generally summing far D against a mask with identical counts in each residue cancels exactly; its remaining value depends only on the mask's residue discrepancy from that mean.

This exact zero-mode cancellation concerns the signed aggregate. It does not bound the sum of positive tagged exports or imply that an interval mask has uniformly distributed residues at every physical cut. The fixed-pool identity isolates the corresponding temporal term: rank-increasing witness replacements can offset rank decreases while pool cardinality remains unchanged.

To obtain a genuine packing theorem, one can try to control U_c and pool admission traffic by actual retained history, or construct a cancellation/matching that avoids paying gross positive flux. The two-gap hypotheses alone do not establish that temporal control. Neither this note nor the reuse construction rules out a label-neutral injective allocation under richer full-prefix conditions.
