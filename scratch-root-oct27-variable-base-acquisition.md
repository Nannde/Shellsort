# Variable-base root acquisition with one uniform envelope

2026-10-27. This is a new fixed-word construction family combining OP's
positive parent identities with RK's legal helper substitution. It allows
different bases in different actual rows and proves the output uniformly.
It does not prove the missing subquadratic-logarithmic acquisition price.
Unregistered and not Lean verified; no frozen files changed.

## VB1. A cap independent of the row's chosen base

Fix rational delta in (0,sqrt(2)-1), H=2^h, and

    A_v=2^(v+ceil(delta(h-v))), 0<=v<h.

At each row choose an integer t>=3 with delta*t>=1. Put B=2^t,
p=B-3, ell=B+3 and c_new=c_old/(-p) modulo H. These choices may depend
on the current EXACT retained semigroup of the already specified word,
but never on numeric input values. Restrict t to an input-independent
finite menu bounded by C log(h+2), for a fixed C.

The actual entry is Fix(H,H+1). Initial lifts 2^v(H+1) have quotients
2^v<=A_v. The same cap applies to EVERY row regardless of previous bases.
Indeed A_(v+1)<=2A_v and, when v+t<h,

    2A_(v+t)/A_v
      =2^(t+1+ceil(delta(h-v-t))-ceil(delta(h-v)))
      <=2^(t+1-floor(delta*t))<=2^t.

Consequently OP's positive identities at a target residue s,

    2s=s_next+k2 H,
    ell*s=s_old+2s_far+kell H, k2>=0, kell>=-1,

give a genuinely feasible lift qH+s with q<=A_v. This induction uses
the previously acquired old row and current higher valuations, not a
near-H table supplied for free. For out-of-range valuations the relevant
term is zero, exactly as in OP.

## VB2. Real selectable rows and the full fee

The feasible lift above has true2g and ell*g parents. Its literal ternary
kernel has depth a=ceil(log_3 ell). RK may replace its helpers by smaller
ready representatives of the same residue modulo H, retaining at least
all original positive consequences in at most a actual passes. Therefore
the candidate with depth a always exists and respects A_v. Trying smaller
depths and selecting any candidate whose final representative respects
the cap is legitimate. No equality with the old OP numeric macro output
is assumed or needed.

Every executed request has real2g and3g parents and hence is matching.
For K actual passes on length n, the SAME actual word satisfies

    W<=nK/2, scans<=nK, C<=W+scans, TOTAL<=3nK.

The code's row selector compares real candidate words on copies of the
retained semigroup. Only the chosen word is executed. Unchosen candidates
contribute no orders to the chosen state. Its rational cost/(t-1) score
is just a deterministic selection rule; it is NOT a bound on future fees.

## VB3. Mixed positive digits prove uniform output

Let p_j be the chosen row bases and c_j=(-p_1)...(-p_j) inverted modulo H.
Stop once P=product p_j>=H. The actual odd endpoints G_j have residues c_j
and satisfy G_j<=H(2^ceil(delta*h)+1). Multiply a residue sum by the unit
product(-p_j). Root j then has signed place product_(i>j)(-p_i). The
nonnegative digits 0<=a_j<p_j give one consecutive integer interval of
length P, by the same adjacent-interval induction as SR1. Thus

    max Apéry <= sum_j (p_j-1)G_j,
    conductor <= max(0, H(2^ceil(delta*h)+1)sum_j(p_j-1)-H+1).

At a partial checkpoint, add root0=H+1 with digit range
ceil(H/P); its contribution is (ceil(H/P)-1)(H+1). This proves the
partial cover as well. The proof uses only truly held positive distances.

Because p_j>=5, there are O(h) rows. The menu bound gives every p_j
polynomial in h, so the output conductor is H^(1+delta)poly(h). For any
fixed a with 1+delta<a<sqrt(2), this is O(H^a), uniformly over ALL finite
ordinary entry lengths. Hence this entire changing-base family retains
PST-strength output; no individual numerical experiment establishes it.

Its present proved fee is still only K=O(h^2): a_j=O(t_j), and the product
stopping rule implies sum_j log2 p_j=O(h+max t_j), while t_j=O(log p_j).
Multiplying each row by h gives that baseline. A saving requires showing
that the actual selected ready replacements use much less than the
independent h*a_j allowance. This remains open. Allowing variable bases
removes a constructive restriction; it does not itself solve that bound.

## VB4. Reproducibility and next use

`scratch_root_oct27_variable_base_acquisition.py` implements the literal
candidate selection and records every chosen row and actual helper.
Fresh literal checks are separate from all older audit mains. They verify
real retained parents, matching moves, all acquired endpoints, mixed
digit coverage, finite ordinary output bounds and full conditional fees.
Initial H,H+1 acquisition is paid and recorded separately.

This construction permits a whole-row budget search over different bases
while keeping a single proved output envelope. It supplies an executable
family for future cost proofs, not a claim of matching asymptotics.
