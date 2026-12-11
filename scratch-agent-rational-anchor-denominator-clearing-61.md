# Denominator clearing defeats the ordinary net-drop gate for a fixed finite rational anchor dictionary

2026-10-11. Independent extension; no frozen source, verifier or audit is edited. No Lean verification is claimed. The theorem concerns a stated class of selected registered mixedword prefixes, not all schedules, spectral/AL3 policies or full-word complexity.

## Word class and quantifiers

Fix a dyadic d>=8 and a finite dictionary D={(beta_l,b_l)}, where beta_l>0 is rational and b_l is a fixed integer. Include the current mandatory negative and mixer anchors (1,1) and (1,d-3); other fixed rational anchors may be added arbitrarily. In each registered dyadic band of scale S, include the positive integer gaps floor(beta_l S)-b_l, as well as the usual central-window regular choices. Form the word by globally sorting all events in decreasing gap order. Equal anchor gaps are executed once, or alternatively require an anchor dictionary whose instantiated integer gaps are collision-free. Regular choices must avoid anchor collisions. Events at gaps>=N are vacuous and may be omitted.

Band scales run from the usual actual top scale down to the registered cutoff. Consequently a beta>1 can bring an anchor from a lower band into the prefix before the target first current regular q. Those events are included below. This is a generalization of the anchor skeleton; if a policy insists every anchor lie inside its generating band, restrict beta to (0,1], and the same proof applies without lower-band events.

The counterfamily exists for every fixed finite dictionary satisfying this word convention. It does not cover a dictionary whose size, denominators or offsets grow with N, nor a policy forbidding the needed g-multiple regular selections.

## Clearing frequency and odd modulus

Put B0=max_l |b_l|. Choose A0>=0 with beta_max<=2^A0, and let

\[
 lambda=2^{A0}\operatorname{lcm}_l(\operatorname{den}(beta_l)).
\]

Choose a positive odd integer C>=B0+2 such that

\[
 C=d-3\pmod d,
 \qquad C=0\pmod p
\]

for every odd prime p dividing lambda. The moduli are coprime, so CRT supplies arbitrarily large such C. For m large, put g=2^m-C. Then g is odd, g=3 mod d, and gcd(lambda d,g)=1: modulo any odd prime divisor of lambda, g=2^m!=0, while no factor 2 divides g.

Let P=ord_g(2), and choose n=m+kP to be the least such integer with n>=m^2. Set M=2^n. Then

\[
 M=C\pmod g,
 \qquad m^2<=n<m^2+P<=m^2+g,
 \qquad M>=2^{m^2}.
\]

The fixed C and lambda do not vary with m. Initialize distinct ranks in lexicographic order of (lambda i mod g,i). This source is g-sorted.

## First q and actual previous regular

Let r=r_M, h=M-(d-3), H0=(M-C)/g. Since g=3 mod d and C=d-3 mod d, H0=1 mod d. Put

\[
 t=\left\lceil\frac{M/(4r)-(C+2)}{dg}\right\rceil,
 \quad K=H0-dt,
 \quad q=Kg-2=M-(C+2+dtg),
 \quad R=m,
 \quad N=qR.
\]

Eventually t>=1, K>0, K=1 mod d, q=1 mod d, and

\[
 M/(4r)<=M-q<M/(4r)+dg<=3M/(8r).
\]

Hence q is in the highest registered current central window, q/M tends to 1, and q<h. The exact mixer and negative anchors are genuine earlier passes.
The dictionary explicitly contains (1,d-3), so h is actually executed before q. Its transformed phase is lambda(C-(d-3))>0; h is counted in the boundary support and is not asserted inert.

Choose every older central regular gap as a multiple of g with residue 1 mod d, avoiding all instantiated anchor gaps. The grid has spacing dg, using multiples whose coefficient is 3^{-1} mod d. Its spacing fits every required window uniformly: the older top band index J=min{j:2^jM>=N} obeys J<=ceil(log2 R), all registered r_(2^jM)=O(n+log R), and M/(g max r_(2^jM)) tends to infinity. Every window contains arbitrarily many grid choices, whereas there are only O(log R) instantiated prefix anchors. Thus collision avoidance does not remove all choices. Distinct regular windows do not collide with each other.

Let p_actual be the chosen regular in the lowest window of the older 2M band. It is an actual executed g-multiple pass and remains sorted. Its window gives

\[
 p_{actual}-M<=3M/(4r_{2M})+O(1),
\]

so Delta=p_actual-q<2M/r_M eventually, while a=3q-h>=M>=2Delta. These are the actual retained-positive and exact-mixer gate hypotheses. Additional anchors between p_actual and q do not destroy retained p_actual-sortedness.

If the interface requires the nearest earlier gap with residue 1 mod d, rather than the designated last regular, choose that actual executed gap p_near. It exists because p_actual is a candidate, and q<p_near<=p_actual. Its sortedness is retained by all later passes, and its Delta is no larger, so the same scale and a>=2Delta conditions hold. It need not be a g-multiple; any such additional anchor is already counted in the support induction.

## Every prefix anchor has a small positive transformed phase

Write an anchor at band index j relative to M as v=floor(gamma M)-b with gamma=beta 2^j. Every anchor before q eventually has gamma>=1. Indeed all gamma<1 that can occur near M form a fixed finite set, separated from 1 by a fixed positive amount; q/M tends to 1 and b is fixed. Indices j<-A0 have gamma<=1/2 and cannot precede q. Thus every relevant gamma denominator divides lambda. The relevant indices lie between -A0 and J, giving at most |D|(J+A0+1) anchor events before q.

Write gamma=A/D in lowest terms and rho=A M mod D. Its exact transformed phase is

\[
 e_v=lambda v\pmod g
 \equiv (lambda gamma)C-(lambda/D)rho-lambda b\pmod g.
\]

The displayed ordinary integer is strictly positive:

\[
 e_v>lambda(C-b-1)>0.
\]

It is at most lambda(C+B0)gamma and therefore O(R), because gamma<=beta_max 2^J<2 beta_max R. For large m it is below g, so the displayed integer is the actual least nonnegative transformed phase. This deals with odd denominators and their nonzero floor remainders; divisibility of M by the denominator is not assumed.

Every such anchor contributes at most

\[
 e_v(\lceil N/v\rceil-1)<=2lambda(C+B0)R
\]

to boundary width, using v>=gamma M/2 for large M. Vacuous anchors contribute zero. Hence the actual complete q-entry y agrees with its source outside a colored boundary set of width

\[
 H<=H_{bar}:=2|D|lambda(C+B0)R(J+A0+1)=O(R\log R),
\]

and differs at at most A_*=2H_bar ceil(N/g) physical sites. The source color is lambda i mod g; the standard boundary-support induction applies with color step lambda v mod g. Every selected regular has phase zero and is a genuine no-op, because attained g-sortedness survives all complete sorts.

## Cost and ordinary net-I_d drop

The q-chain color step is -2lambda. When g>2lambda R, the missing physical roots g-2 and g-1 have transformed colors g-2lambda and g-lambda; at every starting level they remain outside the lag-j wrapping interval [0,2lambda j). Thus the exact source cost is

\[
 W_q(x)=qR(R-1)/2-(lambda K/3)R(R^2-1).
\]

At the actual prefix entry,

\[
 W_q(y)>=W_q(x)-A_*(R-1),
 \qquad W_q(y)/N=(R-1)/2-o(1)\longrightarrow\infty.
\]

Put B=2lambda(R-1). The source q-sort changes each physical site's color by circular distance at most B. Since gcd(lambda d,g)=1, a specified source color has period g in each physical d-chain. The ordinary inversion-indicator count yields

\[
 |I_d(x)-I_d(Q_qx)|<=H_*:=
 2B\lceil N/g\rceil\lceil N/d\rceil
 +N(4B+1)\lceil N/(dg)\rceil.
\]

The actual entry differs at A_* sites and its q-sorted output differs at at most A_*R sites. Therefore

\[
 |I_d(y)-I_d(Q_qy)|<=H_*+A_*(R+1)\lceil N/d\rceil,
\]

\[
 \frac d{aN}|I_d(y)-I_d(Q_qy)|
 =O(R^3\log R/g+R^3\log R/M)\longrightarrow0.
\]

Every fixed pair C_gate,c_gate>=0 eventually fails

\[
 W_q(y)<=C_{gate}N+c_{gate}(d/a)[I_d(y)-I_d(Q_qy)]
\]

on this selected actual-prefix family. Constants implicit in the bounds depend on the fixed dictionary, d, C and lambda. No monotonicity of I_d or W_q through unrelated passes is asserted.

## Scope

The conclusion is an obstruction to this ordinary net-drop interface for each fixed finite rational anchor dictionary in the stated globally ordered mixedword class, with registered central-window/mesh/high-fit regular selections still available. The floor-remainder calculation genuinely includes odd denominators. The beta>1 case includes relevant lower-band anchors via the additional fixed power of two in lambda.

No separate weighted spectral or AL3 selection certificate is provided. The result does not apply to every policy imposing such certificates, dictionaries growing with N, schedules that forbid g-multiple choices, or the union of all legal gapwords. A single q-cost Theta(NR) may still be o(B) for a registered full-word budget B; no full-word O(B) upper bound or optimal-complexity claim is excluded.
