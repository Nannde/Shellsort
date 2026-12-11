# Exact lift energy and the joint gap/key-span obligation

2026-10-28. Actual-history identities for the CT state process. This does
not prove the missing diagonal lower, and is not an unrestricted optimality
claim. The purpose is to expose the exact quantity a potential proof must
control, without equating weighted energy with successful moves.

## LE1. The lift has an exact quadratic expansion

Use CT's period R=2^m and zero-charge affine state Y(i)=i+v_i. Define
pi_i=(i+v_i) modR and u_i=R-1-2pi_i. Since Y is an affine bijection,
pi permutes0,...,R-1. Hence

    sum u_i=0,
    sum u_i²=C_R=R(R²-1)/3,
    sum |u_i|=R²/2.                                 (LE1)

Write w=Lift(v). CT1 simplifies EXACTLY to

    w_(3i modR)=3v_i+u_i.                            (LE2)

With Q(v)=sum v_i², F(v)=sum |v_i| and A(v)=sum v_i u_i, this proves

    Q(w)=9Q(v)+6A(v)+C_R,
    F(w)>=3F(v)-R²/2.                               (LE3)

The correlation A(v) is computed from the SAME current keys and their
residue permutation. It cannot be replaced by an independent favorable
residue arrangement. Cauchy gives |A(v)|<=sqrt(C_R Q(v)), so the weaker
scalar sandwich is

    (3sqrt(Q(v))-sqrt(C_R))² <= Q(w)
       <=(3sqrt(Q(v))+sqrt(C_R))².                   (LE4)

All these energies refer to original affine integer labels. They are
not automatically the squared displacement of compressed ordinary ranks
in the finite RF array. RF transfers comparison order and paid moves;
it does not assert equality of these numeric energy values.

## LE2. A real matching exchange's exact charge

At a successful distance-g exchange with left endpoint i, let

    d=Y(i)-Y(i+g)=v_i-v_(i+g)-g>0

be its ACTUAL current raw-key span. Its periodic quadratic energy drop is
exactly2gd. Matching endpoints are disjoint, so their simultaneous charges
add, including wrapped residues. The complete band on lifted entry w
therefore satisfies

    Q(w)-Q(v_next)=2 sum_(actual band moves) g*d.     (LE5)

This is a positive weighted sum, not the unweighted count b. Periodic
key spans are positive integers, but can vary widely and need not be
globally adjacent numeric ranks. Also |F_before-F_after|<=2g per move.
Since every band gap is at most11R/2, LE3 gives a valid paid lower

    b >= [3F(v)-R²/2-F(v_next)]/(11R).               (LE6)

The right side may be negative; b is nonnegative. It is a sufficient
lower interface, not a claim that footrule attains the true move scale.

## LE3. Whole-prefix accounting keeps every cross term

Let v0=0 and v1,...,vk be the CT trajectory. Put A_j=A(v_j),Q_j=Q(v_j).
Summing LE3/5 on this one history telescopes exactly:

    2 sum_(all first k band moves) g*d
      = 8 sum_(j=0)^(k-1)Q_j
        +6 sum_(j=0)^(k-1)A_j+k C_R-Q_k.            (LE7)

This has no independent maximization or unpaid checkpoint. The terminal
-Q_k must remain. Removing the correlation or terminal term with an
unproved sign would invalidate the equality and any derived lower.

For a precise conditional interface, define Eweight as the right side
of LE7. If the actual moves of that history have average g*d at most M,
then total_band_moves>=Eweight/(2M). Alternatively if H_U is the part
of Eweight contributed by moves with raw-key span d>U, all other moves
have charge<=11RU, yielding

    total_band_moves >= (Eweight-H_U)/(11RU), U>0.   (LE8)

Both are exact consequences. Neither supplies a small M or H_U for free.
Controlling that JOINT distribution of actual gap and actual key span,
or using a different invariant that directly counts moves, remains needed
to turn this energy ledger into the desired uniform diagonal lower.

This does not rule out all scalar-potential proofs. It identifies the
unproved estimate in this specific attempted use of Q and F, rather than
presenting the weighted drop itself as the number of successful shifts.

## LE4. Executed exact audit and interpretation

The independent ledger checks55 lifts,1210 per-pass energy identities,
57050 actual periodic moves and55 cutoff-state matches against the CT
transition. Every move records its raw-key span in dyadic buckets. The
whole weighted sum is checked against LE7 after every layer, and LE6
is checked without discarding a negative right side. All pass.

At m=k10,R1024, the tenth band has4912 successful moves and quadratic
drop8451693028. Raw-key spans include bucket[1,2) with398 moves and
bucket[8192,16384) with19 moves, along with the intermediate buckets.
The exact average of g*d is2112923257/2456. This distribution confirms
the implementation cannot replace those exchanges by one constant
energy charge per successful shift. No asymptotic conclusion follows
from these finite bucket counts.

The stored JSON distinguishes affine raw energy from ordinary finite
numeric-rank energy. The finite transfer theorem RF remains applicable
to any successfully proved periodic move lower, not directly to LE7's
numeric values. CT6 remains unproved; the main goal stays active.
