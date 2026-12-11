# A uniformly priced two-jump odd-parent family

Date: 2026-10-27. A constructive interpolation between cheap 3-parent
acquisition and global OP. Every node is a real complete-insertion
kernel on the same input. This family by itself does not save an order.

## TJ1. Fixed coefficient roots, selectable actual odd parent

Let H=2^h, 3<=t<=h, B=2^t, p=B-3, and
c_j=(-p)^(-j) mod H, J=ceil(log_p H). Choose any integer 2<=s<=t and set
L=2^s+3. Use the actual initial lifts 2^v(H+1), not a free first table.
Process coefficient rows j=1..J and valuation v descending. Write
r=c_j2^v mod H, r_old=c_(j-1)2^v mod H. The true residue identities are

    2r=r_(v+1)+k2 H,
    Lr=r_old+r_(v+t)+r_(v+s)+kL H.

The second uses c_old=(3-2^t)c_new. Indices at least h mean zero terms.
We have k2>=0 and kL>=-2. Choose the smallest positive lift g=Hq+r with

    q>=max(1,ceil((q_next-k2)/2),
              ceil((q_old+q_far_t+q_far_s-kL)/L)).

Then 2g and Lg are positive sums of actually retained orders and H.
Execute the full ternary kernel at g of depth a=ceil(log_3 L). Its
3^a g top parent is held because 3^a-L is nonnegative even. Each kernel
pass is matching with its genuine 2/3 parents. Endpoints for higher v
are actual endpoints in this same original array.

The complete conditional fee, including all scans, is

    passes<=h J a, TOTAL<=3n h J a.

## TJ2. An all-size envelope for both jumps

Put rho=2^((s-1)/t), and let

    Y_v=3(2/rho)^(h-1) rho^v, A_v=ceil(Y_v).

Then A_v>=2^v, A_(v+1)<=2A_v, and
rho^t=2^(s-1), rho^s<=2^(s-1). Assume every previously known q is at
most its A. The odd-parent numerator is at most

    (1+rho^t+rho^s)Y_v+3+2
       <=(L-2)Y_v+5 <= L Y_v,

because Y_v>=3. The doubled-parent bound also fits A_v. Induction on
rows and descending v proves q_(j,v)<=A_v for EVERY actual request.
In particular each true odd root is at most

    H[3(2/rho)^(h-1)+2].

GC's positive negative-base digit cover therefore gives a real held
conductor at most

    H[3(2/rho)^(h-1)+2](p-1)(J+1)-H+1.

The physical root exponent is 2-(s-1)/t, up to the explicit polynomial
factors. For t of order log h and (s-1)/t>2-sqrt(2), this is a genuine
uniform PST-strength output after absorbing polynomial factors in a
strict exponent margin. Its complete fee is O(n h^2 s/t), however,
which remains O(nh^2) at that fixed exponent margin. Thus choosing one
smaller uniform odd parent interpolates constants but does not by itself
produce the logarithmic saving. The possible improvement must exploit
variable/shared parents or a joint ordinary fee, not count these kernels
as one pass each.

The s=t endpoint is the already established OP parent L=B+3: its two
far terms coincide, so this note is a strict reuse/generalization of
OP's construction, not a separate first-table acquisition theorem.
