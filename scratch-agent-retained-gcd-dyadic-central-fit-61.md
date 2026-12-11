# Dyadic central-window fit of the retained-gcd entropy obstruction

Agent 61 supplement, 2026-10-11. The companion obstruction note and verifier are left untouched. This supplement checks a dyadic scale and the registered top central-window conditions; it still assumes only retained p/h sortedness and does not claim compatibility with a complete older prefix.

Choose

\[
M=32768,\quad d=8,\quad r=128,\quad
p=M+1=32769,\quad h=M-5=32763,\quad q=M-55=32713.
\]

Then M is dyadic, d divides M/4, and p=q=1 mod d, h=3 mod d. Both p and h are divisible by 3, while q=1 mod 3. The scale and fine margins hold:

\[
M\ge16dr=16384,\qquad
\delta=p-q=56\le2M/r=512,\qquad
A=3q-h=65376\ge2\delta=112.
\]

The first central phase's loss from M lies in its registered interval:

\[
\frac{M}{8r}=32\le M-q=55\le
\frac{3M}{8r}=96.
\]

Also q>=M/2 and p,h<=17M/16. Thus the numerical example belongs to the dyadic fine central gap window, unlike q=M-7 in the earlier simple fitting example.

For each L>=1, take N=3qL and b_i=1[3 divides i]. Rank the distinct lift (N+1)b_i+i once. Because retained p,h preserve the residue modulo 3, the input is p/h-sorted. Since q=1 mod 3, the same exact q-chain count gives

\[
W_q=qL^2+L,\qquad
W_{q,\mathrm{far}}=q(L-1)^2+(L-1).
\]

Holding these fitting gap parameters fixed and letting L grow again excludes an ordinary-cost charge with an N-independent coefficient to an O(N log^2 N) selected-lag/threshold log potential, with only an O(N) additive term. More retained sorted gaps can exclude this common-gcd input. This remains a two-retained-gap interface obstruction, not a full-word complexity result.
