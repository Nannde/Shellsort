# A neutral actual pass, its ordinary boundary bridge, and the next fee target

2026-10-17. Mutable, unregistered research. No frozen registration or verifier
is changed. This corrects one candidate fee bridge, and keeps the paid-prefix
and global-order research open.

For q=32, start from the genuine q-periodic affine bijection
X(r+32k)=-31r+32k, 0<=r<32. Execute in descending order the gaps

    729, 432, 243, 216, 144, 108, 81, 72, 54, 48.

Every pass is a real matching pass: its entry holds 32,33,2g,3g. The next
gap is 36. Its entry affine values on residues 0..31 are

    -463,-491,-522,-467,-486,-517,-465,-493,
    -521,-546,-506,-513,-473,-501,-446,-477,
    -484,-515,-460,-488,-448,-455,-415,-440,
    -468,-496,-444,-475,-494,-439,-470,-498.

This gap makes four swaps per spatial period. At EVERY one of the 32 rank
thresholds, its before/after spatial chip vectors have exactly the same
multiset. Their pooled histogram is 0:519, 1:153, 2:156, 3:193, 4:3.
Thus the spatial x log x bank has exactly zero loss, without floating-point
cancellation. Both states are affine q-periodic, so the rank-q-window bank
Psi is also identically zero. The independent Python script
scratch-route-entropy-fee-continuation-probe.py checks literal integer
matching, all retained orders, and all rankwise histogram equalities.

This periodic witness also has a genuine finite ordinary consequence.
For any large N divisible by 32, restrict its ENTRY X to positions [0,N),
and replace the N distinct values by their relative ranks. This produces an
ordinary permutation x_N. Every strict h-order of X survives restriction
and increasing relabeling, so x_N holds 32,33,72,108. Execute the literal
ordinary 36-insertion pass, obtaining y_N. Its successful shifts are

    W_36(x_N)=N/8-4

for the tested N>=128; the formula also follows by counting the four affine
inverted edges and deleting the finitely many edges crossing the endpoints.

Here is the uniform boundary argument, which does not identify a periodic
sample with an ordinary input. X(i)-i is bounded by a constant M depending
only on the displayed 32-residue state. The restriction omits ranks only
within O(M) of the two endpoint rank levels. Away from these levels, increasing
relabeling is a single rank translation. At each such threshold, every runner
frontier lies inside the restriction. The ordinary count gauge therefore
equals the affine count gauge up to one common additive integer. The same
statement applies after the matching pass, with M enlarged by 36. Its spatial
chip entropy loss is exactly the affine loss, namely zero. All remaining
O_q(1) thresholds contribute at most O_q(log q) each. The rank-q occupancies
are balanced in the entire interior, and only O_q(1) endpoint windows can
contribute. Consequently

    Delta(B+Psi)(x_N)=O_q(1),   while W_36(x_N)^2/N=Theta(N).

This disproves a uniform ordinary single-pass inequality
W_g^2/N <= C Delta(B+Psi), even with g>=q and all four entry orders held.
The numerical ordinary replay gives the same endpoint loss at N=128,512,
2048,8192,32768:

    Delta B=.29432708087,    Delta Psi=1.81951134897.

The corresponding ratio grows from .5322 to 241.74. These numerical values
calibrate the exact fixed-boundary argument; they are not its justification.

The failure is local in pass-time, and does not rule out amortized charging.
On this same entry the normalized h=2 spatial-window bank loses .0237048
per key, and h=3 loses .0140646. Also the whole smooth prefix's sum of squared
move densities remains small in the existing large-q sawtooth run. The next
positive target is a common block or whole-prefix inequality allowing neutral
chip rearrangements to be paid by subsequent spatial-window dissipation.
An independent maximum over input states at each pass would not suffice.
