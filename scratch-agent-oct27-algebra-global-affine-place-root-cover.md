# Positive coverage from affine mixed-radix places

2026-10-27. A wider output interface for paid nonmultiple-parent
acquisition. No improved acquisition fee is claimed. Every physical
representative below must belong to the actually retained semigroup.

## AC1. The gaps and their literal conductor price

Let H>=2 be held, and let a positive U congruent to 1 modulo H really
be held. Pick integers b_0,...,b_(m-1)>=2. Set P_0=1 and
P_(j+1)=b_j P_j, and assume P_m>=H. Suppose positive held gaps G_j
have residues 1+P_j modulo H. In particular G_0=2U can be used for
free positive closure of the actual original U, with no new pass.

Then every residue modulo H has a positive representative of size at
most

    M=U+sum_(j=0..m-1)(b_j-1)G_j.                  (AC1)

The true retained semigroup therefore has conductor at most
max(0,M-H+1). Its ordinary current output has the corresponding hard
displacement bound. A unit coefficient u in place of 1 is allowed by
multiplying the entire modular argument by u^(-1); the actual retained
unit representative U must then have residue u, and G_j residue
u(1+P_j). Physical values in AC1 do not change under this modular proof.

Proof. For q=0,...,P_m-1 write its mixed-radix digits
q=sum a_j P_j, 0<=a_j<b_j. Put

    F(q)=q+sum a_j=sum a_j(1+P_j).

At a carry into digit l, the change in F is

    F(q+1)-F(q)=2-sum_(j<l)(b_j-1)<=2.

F need not be monotone; monotonicity is not used. It starts at 0 and
ends at P_m-1+sum(b_j-1)>=H-1. For a target r in [0,H-1], take the first
q with F(q)>=r. If F(q)=r use q directly. Otherwise q>0, the preceding
value is below r and the upward increment is at most 2, so necessarily
F(q-1)=r-1. Use q-1 and one additional U. In both cases the actual
positive sum of held G_j and at most one U has residue r and size at
most AC1. Add nonnegative multiples of the true H for the conductor.

Only the interval-crossing argument is modular. No negative physical
gap, subtraction of U, or uniformity assumption about the input appears.
The nonmonotonic carries are allowed and explicitly accounted for.

## AC2. Sparse affine roots and actual parent constraints

With a constant radix B polynomial in h=log_2 H, this uses only
m=ceil(log_B H)=O(h/log h) genuinely requested root residues,

    1+B, 1+B^2, ..., 1+B^(m-1),

together with the already held unit and its double. If all their actual
positive representatives are at most H^(1+delta) times a polynomial in h,
AC1 gives conductor H^(1+delta) times a polynomial in h. Thus they could
replace inverse geometric coefficient roots in an output theorem.

Their exact positive modular parent relation is

    b_j(1+P_j)=(1+P_(j+1))+(b_j-1)*1.               (AC2)

For the special actual representatives U+P_j and U+P_(j+1), this is
also an exact physical positive identity

    b_j(U+P_j)=(U+P_(j+1))+(b_j-1)U.

Nevertheless AC2 supplies a b_j-parent, and does not by itself supply
the genuine 2- and 3-parents of a matching pass. Every helper required
to compile such a request must still be executed and charged, or shown
to be in the actual earlier semigroup. In the original entry
<H,H+1>, the small representatives U+P_j are generally NOT already held.
AC1 is therefore a new output option, not a free sparse first table.

For power-of-two radix B, there is an explicit quadratic-logarithmic
safe acquisition. In the genuine entry take U=H+1 and C_0=H(H-1).
For every smooth P=2^a3^b<C_0 process the physical gap U+P in decreasing
P, skipping only currently held gaps. For its true parents use

    2(U+P)=(U+2P)+U,
    3(U+P)=(U+3P)+2U.                              (AC3)

Each larger-index gap on the right has already completed, or its P is
at least C_0 and the entire gap is genuinely held from the entry's
conductor. Thus every actual pass is matching. There are O(h^2) smooth
indices below C_0, so TOTAL=O(nh^2), scans=O(nh^2), with the original
entry acquisition retained. All requested affine roots U+B^j with
B^j<H lie on the executed support. This is a full-size positive
baseline, not a smaller-support theorem.

Within this particular decreasing-P baseline all earlier new physical
gaps are larger than the next gap. They cannot certify the next gap by
positive addition; only the original entry generators can do so. The
parent identities remain useful, but a growing saving needs changed
physical lifts or a different chronology so that the PD translate
rule can share new smaller generators. The remaining constructive task
is a shared real parent acquisition using those wider choices.

The companion exact checker enumerates nonmonotone mixed-radix paths,
constructs every positive representation, and independently verifies
the stated semigroup conductor using residue Dijkstra. It does not
rerun an old ordinary-input audit or infer a rate from finite data.
