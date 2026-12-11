# Exact chip diffusion under real matching passes

2026-10-17. Unregistered theorem. This result concerns binary lower sets on
one actual insertion trajectory. It does not by itself bound the ordinary
whole-word cost.

Assume q,q+1,2g,3g are held. Write g=tq+s. Counts a, overflow e and
u=e_+ have the definitions in scratch-route-word-selection-underload.md.
The actual binary count update is b_r=a_r-u_r+u_(r+s).
Let z_r=1+a_(r-1)-a_r, with the cyclic extension a_(r+q)=a_r-1.
Thus z_0=2+a_(q-1)-a_0 and sum z=q+1.

THEOREM. The real update satisfies z(b)=D z(a), where D is a symmetric
nonnegative doubly stochastic matrix. In particular z(a) majorizes z(b),
and every convex chip sum decreases on every actual binary pass.

PROOF. Extend e and u periodically. Their differences satisfy

 e_r-e_(r-1)=z_(r-s)-z_r.

Let alpha_r be the secant slope of x_+ between e_(r-1) and e_r. At two
equal nonzero endpoints use its derivative; at two zero endpoints use1/2.
This choice gives a value in[0,1], is coordinatewise nondecreasing in the
two endpoints, and obeys alpha(x,y)+alpha(-x,-y)=1, including zero cases.
Set v_r=u_r-u_(r-1). Then

 v_r=alpha_r (z_(r-s)-z_r),
 z'_r=z_r+v_r-v_(r+s).

The held2g order gives e_r+e_(r+s)<=0 and the same inequality at r-1.
Coordinatewise monotonicity of the secant and its complement identity imply
alpha_r+alpha_(r+s)<=1. Therefore

 z'_r=(1-alpha_r-alpha_(r+s))z_r
          +alpha_r z_(r-s)+alpha_(r+s)z_(r+s).

These coefficients define D; coinciding indices are combined. Every entry
is nonnegative and every row sums to1. The coefficient on the undirected
edge joining r and r-s is alpha_r in both directions, so D is symmetric
and every column also sums to1. This proves the theorem by the standard
convexity argument: Phi((Dz)_r)<=sum_j D_rj Phi(z_j), then sum over r.
The matching interpretation requires3g as well as2g; the matrix algebra
uses only2g after the true update has been established. QED.

For Phi(x)=x log x (0 log0=0), define E(z)=sum Phi(z). The real entropy
credit E(z_before)-E(z_after) is nonnegative pass by pass, so its total
along a whole common binary trajectory is exactly the endpoint difference.
The credit is bounded by(q+1)log(q+1) minus the balanced minimum. This
provides an actual shared budget across passes and bands, rather than
separately chosen threshold maxima.

The unpaid obligation is substantial: ordinary moves are the gross rank
variation of the binary swap fields, whereas this convexity controls their
values along binary time. A complete proof must charge that gross variation
to this shared credit and a legitimate rank-edge potential. No such charge
is asserted here. Pure-permutation stochastic matrices can give zero
entropy credit, so an additional directed transport component is necessary.

## Directional mass at the actual marked edge

A further exact consequence concerns the legal marker at residue r.
Let r' be its actual output residue, and z,z' the binary chip configurations
before and after the same pass. Then

 * a successful left move implies z'_(r-s)>=z_r;
 * a right displacement implies z'_(r+s)<=z_r.

For the left case e_r>=0 and e_(r-s)<=0. If e_(r-1)>=0,
both accompanying earlier underloads are nonpositive and direct substitution
gives equality. Otherwise substitution gives

 z'_(r-s)-z_r=-e_(r-1)-max(0,e_(r-s-1))>=0,

using e_(r-1)+e_(r-s-1)<=0. The formula also covers the zero boundary
with the obvious equality convention. In the right case e_(r+s)>0,
substitution gives

 z'_(r+s)-z_r=min(0,e_(r+s-1))+max(0,e_(r+2s-1))<=0,

again by held2g. These are statements about the same actual marker and
binary time update; they do not optimize the new marked edge independently.

An exact small-state probe checked1530 legal left and1530 legal right
moves at q2..7;397 left and218 right cases were equalities. Equality is
frequent enough that a fee proof cannot require strict local entropy gain
on every successful move. Stationary markers may also see their local pile
change as other chips move, so this lemma alone is not a telescoping budget.
