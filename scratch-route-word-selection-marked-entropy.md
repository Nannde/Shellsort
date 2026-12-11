# Marked entropy sensitivity on the same actual matching trajectory

2026-10-17. Unregistered exact lemma supporting a whole-word fee proof.
No low whole-word fee is inferred from this local statement alone.

Use q,q+1,2g,3g held, g=tq+s, underloads e and u=e_+ as in the
actual underload model. The same proof works for the general anchor bq+1.
A legal rank edge consumes one chip at r and creates one at r+1.
Let x=z_r>=1,y=z_(r+1)>=0. After the binary pass the rank edge is at k,
with local output masses x'=z'_k>=1,y'=z'_(k+1)>=0.

LEFT CASE. If the actual marker moves left, e_r>=0 and k=r-s. Define

 X=(-e_(r-1))_+ - (e_(k-1))_+,
 Y=(-e_(r+1))_+ - (e_(k+1))_+.

Then X,Y>=0 and (x',y')=(x+X,y-Y). Indeed the count/chip update gives
these identities directly, and each nonnegativity follows from the
held2g inequality e_j+e_(j+s)<=0, at the relevant neighboring endpoint.
This includes the e_r=0 tie; strict binary flow is not assumed.

RIGHT CASE. If the marker moves right, e_(r+s)>0 and k=r+s. Define

 X=(-e_(k-1))_+ - (e_(k+s-1))_+,
 Y=(-e_(k+1))_+ - (e_(k+s+1))_+.

Again X,Y>=0, and now (x',y')=(x-X,y+Y).

Consequently the exact discrete entropy gradient

 theta(a,r)=log[z_r/(z_(r+1)+1)]

is nondecreasing on each actual left move and nonincreasing on each actual
right move. On a left move its change is exactly

 log(1+X/x)+log[(y+1)/(y-Y+1)].

On a right move its decrease is exactly

 log[x/(x-X)]+log[(y+Y+1)/(y+1)].

Both expressions vanish precisely when X=Y=0. Such neutrality is more
general than a strict rigid transposition: boundary cancellations can also
give it. In particular a local proof cannot charge every successful left
move to a positive entropy gradient increment.

STATIONARY CASE. Here e_r<0,e_(r+s)<=0, and

 x'=x-u_(r-1)+u_(r+s-1),
 y'=y+u_(r+1)-u_(r+s+1).

The entropy gradient may move in either direction. It must be accounted
for on the coherent actual rank path; it is not legitimate to discard it
as a harmless nonmoving marker.

MIXED DERIVATIVE. Let H(a)=-sum_j log(z_j!), and let
D_g(a)=H(F_g a)-H(a)>=0 be its actual binary-time increase. The all-chip
majorization theorem proves nonnegativity. Along the same legal rank edge

 Delta_rank D_g = theta_after-theta_before.

Thus this derivative is nonnegative on left events and nonpositive on
right events, with the explicit amounts above. Across a whole word the
D_g are evaluated after the same actual earlier prefix. Their binary-time
sum telescopes; rank gradients telescope correspondingly. The remaining
ordinary-fee obligation is to control the POSITIVE gross variation despite
right resets, stationary changes and neutral transport. These local
identities isolate those terms rather than assuming them paid.
