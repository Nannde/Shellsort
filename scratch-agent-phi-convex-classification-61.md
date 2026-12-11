# Convexity classification audit for translation-invariant rank-distance kernels

For

\[
\Phi_d^\phi(x)=\sum_{i<j,\ d\mid(j-i)}
\phi\bigl((x_i-x_j)_+\bigr),
\]

the seven-site template

\[
x=[u+t,-1,t,u+2t,u+3t,0,u+4t],\qquad d=2, q=3
\]

has only the positions 2 and 5 exchanged by the q-pass. Directly,

\[
\Phi_d^\phi(x)=\phi(u)+\phi(u+2t),qquad
\Phi_d^\phi(Q_qx)=2\phi(u+t).
\]

Therefore monotonicity for every (u\ge0,t>0) implies midpoint convexity of
(phi); continuity gives convexity. The independent verifier checks this exact
identity for several parameters and records the strict failures for
(phi(z)=\sqrt z).

For the sufficient direction, set

\[
\psi(z)=\phi(z_+).
\]

When (phi) is continuous, convex, nonnegative, and (phi(0)=0), the right
slope at zero is nonnegative, so the zero extension (psi) is convex on the
whole real line. The oriented kernel (K(a,b)=\psi(a-b)) satisfies the Monge
quadrangle inequality. A simultaneous increasing rearrangement of paired
endpoint sequences therefore cannot increase the paired K-sum. Applying this to
a complete q-pass requires an additional correspondence proof: after finite
extreme-key padding, each fixed physical d-lag pairing must be represented by
the simultaneous increasing rearrangement used by the Monge inequality. The
padding interval must contain the full active inversion neighborhood; boundary
terms are then zero, and translation of the padded active interval commutes with
the conserved fold.

The verifier stress-tests (phi(z)=z,z^2,z^3) on 12,000 random finite passes
with no increase and checks the square-root countertemplate. This is a finite
sanity check; the universal sufficiency is the Monge theorem plus the required
pairing correspondence, not the experiment.

For capacity, take reverse ranks (x_i=N-1-i) and (phi(z)=z). Then

\[
\Phi_d^\phi(x)=\sum_{k=1}^{\lfloor(N-1)/d\rfloor}(N-kd)(kd)
\asymp\frac{N^3}{6d}
\]

for (1\le d\le N/2). Thus any convex kernel with (phi(1)\ge c>0) obeys
(phi(k)\ge ck) and retains the same (Omega(cN^3/d)) reverse-rank capacity.
This classification is limited to continuous translation-invariant gap kernels;
rank-node, time-dependent, and general two-endpoint state weights are outside
its scope.
