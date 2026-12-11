# The uniform first-band lottery needs more than fixed-temperature carry risk

2026-10-17, mutable research boundary, not a stopping result. The useful
positive objective remains a genuinely small paid compression word. This
note prevents an invalid shortcut from the first-band linear WORD mean.

Let q=2w, w>=2, and H=q(q-1)/2. The first missing half-conductor basis
of <q,q+1> is exactly (H,H+1,...,H+w-1). On the genuine integer affine
source X(r)=-(q-1)r for 0<=r<q, extended by X(r+q)=X(r)+q, all these
passes have their true 2g,3g parents. This source holds q and q+1.

In one period, its initially inverted gates on gap H+d are precisely
(i,w+i+d), 0<=i<w-d, with the right key translated by (w-1)q. Their
actual initial values are

    L_i=-(q-1)i,    R_j=-w-(q-1)j.

They strictly interleave L_i>R_i>L_(i+1). Every other gate is initially
ordered and remains ordered under the genuine fixed-role band process.
Thus the ascending word is exactly the actual triangular network with
diagonals d=0,...,w-1, including all the background gates.

Every available comparator succeeds. A direct induction records that,
after diagonal 2k, affected left slots carry initial R_(i+k) and affected
right slots carry initial L_(j-k). After diagonal 2k+1, they carry initial
L_(i+k+1) and initial R_(j-k-1), respectively. At an even next diagonal
the comparison is L_j>R_j; at an odd next diagonal it is R_j>L_(j+1).
Only affected slots are used in the subsequent induction. Therefore

    W_ASC per period = sum_(d=0)^(w-1)(w-d)=w(w+1)/2,
    rho_ASC >= (w+1)/4 = q/8+1/4.

Finite protected restrictions of this one source attain this density
in the limit. Alternatively its q-rank closed path is directly a legal
ordinary rank-graph closed walk. This is not an independent rank maximum.

Now uniformly permute the w basis gaps. The ascending atom has mass1/w!.
For each whole word choose ANY word-specific noncarry-admissible dual
with a common baseline b bounded independently of q, as in541. Let R_w(e)
be its residual on carry edges. The exact carry/ordinary conversion gives

    max_carry R_ASC >= q(rho_ASC-b).

This remains true if the word-specific dual is optimal. It cannot remove
the intrinsic cycle price of this bad atom. Let M be the number of carry
edges in the ORIGINAL q-frame graph. Here M<=q Catalan(q)<=q4^q, so

    sum_carry E exp(lambda R_w(e))
        >= exp(lambda q(q/8+1/4-b))/w!.

Consequently, for every fixed lambda>0 and all sufficiently large evenq,
some carry edge has E exp(lambda R_w(e))=exp(Omega(q^2)). No uniform
exp(O(q)) moment bound on every carry edge is possible for this uniform
permutation law. The useful linear expected first-band move budget does
not imply that stronger moment statement. This conclusion does not
invalidate541, which explicitly requires its moment premise.

A productive fixed-word route must control a different support/law,
construct the Gray budget directly, or prove a risk estimate with its
actual scale and entropy loss included. Merely setting lambda very small
does not erase the log(M)/(q lambda) cost. None of these missing positive
steps is supplied by this boundary note, and research continues.

## The same lottery also defeats a proposed q-th power substitute

Replacing exponential risk by (1+R_+/q)^(kappa q), kappa>0 fixed, does
not repair the UNIFORM permutation law. On the same actual triangular
source, the prefix offsets a_j=4^j, 0<=j<k, 4^(k-1)<=w/2, each creates
at least w/2 actual swaps. This is the synchronized-record calculation
from412, here on the literal first-band triangular source: the threshold
after offset a is 2a-s, so a next fourfold offset is always effective.
Its charged count is w-a. Thus k=Theta(log q) passes give intrinsic
price at least k/4, while the uniform-prefix probability is at least
w^(-k)=exp(-O(log^2 q)). Subsequent passes have nonnegative fee.

At every such leaf, ANY noncarry-admissible certificate has some carry
residual at least q(k/4-b). Therefore

    sum_e E (1+R_w(e)_+/q)^(kappa q)
      >= w^(-k) (1+max(0,k/4-b))^(kappa q).

Divide by M<=q4^q. For at least one carry edge, log(moment)/q grows at
least kappa log log q-O(1). A uniform C^q bound with constant C is thus
false as well. Actual matching replays through q2048 independently
confirmed the prefix formula, but the record recursion is the proof.
This is a support problem, not a choice between two risk functions.
Balanced supports and direct Gray/recording bounds remain active routes.
