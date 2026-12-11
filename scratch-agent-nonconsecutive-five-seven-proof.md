# Sharp 5/7 inversion density needs more than pairwise cubic moments

2026-10-11. Exact finite local theorem and a matching moment-class obstruction. These statements concern arrays simultaneously 5-sorted and 7-sorted. They do not settle arbitrary fixed-word Shellsort complexity and are not Lean-verified.

## 1. Result

For every length N and every x in Fix(5) intersect Fix(7),

    Inv(x)=W_1(x)<=floor(23N/5).

The coefficient 23/5 is sharp. An explicit cyclic-invariant cubic potential certifies the upper bound. However, no potential formed from arbitrary real linear combinations of all pairwise cyclic quadratic and cubic moments plus sum Z_i^3 can certify this coefficient. A mixed cubic term repairs that failure.

## 2. Complete finite rank-count graph

Let a_i count assigned ranks in residue i modulo 5, read in increasing rank. The sortedness constraints are exactly

    a_2<=a_0+1, a_3<=a_1+1, a_4<=a_2+1,
    a_0<=a_3+2, a_1<=a_4+2.

Subtracting min_i a_i does not change admissibility, moves, or any potential below. The directed residue cycle adding 7 modulo 5 has positive increment bounds 1,1,1,2,2 summing to 7. Starting at a zero coordinate, every other coordinate is reached in at most four edges, omitting at least one unit bound. Consequently every normalized admissible a has all coordinates in {0,...,6}.

The verifier independently enumerates every tuple in {0,...,6}^5 with minimum zero and the five displayed inequalities. There are exactly 330 states. For each state and each color r it increments a_r; when the inequalities remain valid, it normalizes the result by subtracting its minimum. This enumerates all 1050 legal edges. Hence checking these edges covers every rank-clock trajectory of every finite actual array, with no sampled-state assumption.

For an edge incrementing color r, its exact inversion contribution is

    G_r(a)=sum_(i>r)(a_i-a_r)_+ +sum_(i<r)(a_i-a_r-1)_+.

## 3. Explicit sharp cubic potential

Put b_i=5a_i+i and Z_i=5b_i-sum_j b_j. All indices are cyclic modulo 5. Define

    Q_d=sum_i(b_i-b_(i+d))^2,       d=1,2,
    T_000=sum_i Z_i^3,
    T_00d=sum_i Z_i^2 Z_(i+d),      d=1,2,3.

The potential is the exact rational polynomial

    Phi(a)=(-58500 Q_1 -11250 Q_2 +68 T_000
             -54 T_001 +33 T_002 -57 T_003)/7031250.

For every one of the 1050 legal edges the independent integer verifier checks

    7031250*(23/5-G_r(a))
      +numerator(Phi(a+e_r))-numerator(Phi(a)) >= 0.

All checks pass. The smallest scaled slack is zero. This is an exhaustive, exact arithmetic certificate for the finite graph, not an inference from floating-point LP status. The LP was used only to discover coefficients.

Each Q and T is invariant under cyclic rotation of b and common translation of b. Physical translation maps a to (a_4+1,a_0,a_1,a_2,a_3), which rotates b and adds 1. Thus Phi is invariant. At initial rank count a=0 and final counts a_i=L+1[i<s], N=5L+s, the potentials agree exactly. Summing the edge inequality proves Inv(x)<=23N/5, and integrality gives the floor.

## 4. Exact obstruction to all pairwise cyclic quadratic/cubic moments

Define also C_d=sum_i(b_i-b_(i+d))^3 for d=1,2, and V_3=sum_i Z_i^3. Reversal of d supplies no new pairwise moments: Q_(5-d)=Q_d and C_(5-d)=-C_d. Thus the entire pairwise class is

    Psi=alpha_1 Q_1+alpha_2 Q_2+beta_1 C_1+beta_2 C_2+gamma V_3,

with arbitrary real coefficients.

The following four legal edges have weights 1/3,1/3,1/6,1/6 respectively. The last target is normalized after incrementing color 0.

| Source | Target | G | Delta(Q1,Q2,C1,C2,V3) |
| --- | --- | ---: | --- |
| (0,3,0,4,1) | (0,3,1,4,1) | 7 | (-300,0,3150,0,-56250) |
| (0,3,1,4,2) | (0,4,1,4,2) | 1 | (300,0,-3150,0,-56250) |
| (0,4,1,4,2) | (0,4,1,5,2) | 0 | (300,300,-3150,9450,112500) |
| (0,4,1,5,2) | (0,3,0,4,1) | 12 | (-300,-300,3150,-9450,112500) |

Their weighted moment change is exactly zero in every coordinate. Their weighted cost is

    7/3+1/3+0/6+12/6=14/3=23/5+1/15.

If G<=23/5+Delta Psi held for all edges, the weighted sum would imply 14/3<=23/5, a contradiction. Indeed every potential in this class requires allowance at least 14/3. This rules out the entire enlarged pairwise basis, including the earlier three aggregate moments U2,U3,V3.

It does not rule out all invariant cubics. Section 3 gives a cubic counterexample to such a broader obstruction: T_00d includes information absent from pairwise differences. In particular C_d is proportional to T_00(5-d)-T_00d; the independent symmetric mixed-cubic component is needed here.

## 5. Sharp affine source

The root supplied the window w=(0,-17,-4,-21,-8). For M>=5 define

    X_(5a+r)=5a+w_r, 0<=a<M, 0<=r<5; N=5M.

Its keys are distinct since the five residues w_r modulo 5 are respectively 0,3,1,4,2, a permutation of all residues. Advancing by 5 increases X by 5. For the 7-step the increases for starting residues 0,1,2,3,4 are respectively 1,1,1,31,1, so this array is both 5-sorted and 7-sorted. Root corrected the distinctness explanation before registration; the window and all formulas are unchanged.

For residues r,s and block lag ell, a pair at positions 5a+r and 5(a+ell)+s is a forward-position inversion precisely when

    ell>=1[s<=r],  5ell<w_r-w_s.

There are exactly 23 admissible triples (r,s,ell), their lags sum to 30, and their largest lag is 4. Therefore M>=5 yields

    W_1(X)=sum_(admissible triples)(M-ell)=23M-30.

This establishes sharp density 23/5. The verifier checks these 23 triples exactly and checks actual insertion for M=5,...,60.

## 6. Reproduction and scope

Run python -B scratch-agent-nonconsecutive-five-seven-verify.py. It independently checks the complete 330-state/1050-edge graph, the rational moment obstruction, endpoint cancellation, and affine sharpness; it writes scratch-agent-nonconsecutive-five-seven-audit.json. The fixed potential is explicit in both this proof and that verifier, so no LP solver is required for verification.

This proves one new fixed coprime pair and an exact obstruction to a specified potential class. Larger-family full-cubic experiments remain evidence only; no arbitrary-coprime theorem or formula for all coefficients is claimed.
