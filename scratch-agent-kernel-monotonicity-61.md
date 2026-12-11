# Weighted d-inversion kernels under complete q-sorting

The independent search evaluates

\[
\Phi_w(x)=\sum_{i<j,\ d\mid(j-i)}w(x_i,x_j)\,1_{x_i>x_j}
\]

for rank-based weights. It finds immediate monotonicity failures for the
constant kernel (the known (I_d)-birth), for concave span weights, and for a
normalized dyadic-LCA weight. The smallest examples found are:

* constant: `N=6,d=2,q=3`, input `[1,3,2,4,5,0]`, output
  `[1,3,0,4,5,2]`, with (\Phi:2\to3);
* dyadic-LCA: `N=4,d=1,q=3`, input `[2,0,3,1]`, output `[1,0,3,2]`, with
  (\Phi:1.5\to2);
* square-root span: `N=7,d=2,q=3`, input `[3,0,2,4,5,1,6]`, output
  `[3,0,1,4,5,2,6]`, with (\Phi:2.732...\to2.828...);
* logarithmic span: `N=7,d=2,q=3`, input `[4,2,0,3,5,1,6]`, output
  `[3,2,0,4,5,1,6]`, with (\Phi:4.906...\to5).

The linear span kernel (w(a,b)=a-b) had no counterexample in exhaustive
permutation search through `N=6` and additional random searches through `N=20`.
This is evidence for a special additive/telescoping behavior, not a proof of
monotonicity for every q,d. Concave functions of rank distance are not protected
by that behavior: the square-root and log examples already fail at small size.

The search does not establish a general Monge characterization. Any proposed
Monge/convex condition must also control the residue reassignment caused by a
q-pass; fixed-lag positive-span capacity alone is too large and the constant
kernel already increases.
