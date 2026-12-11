# One fixed rough word for signed affine digits with uncertainty

2026-10-27 solo continuation of RC2--3. Unregistered, not Lean verified.
This extends a single Apéry source to a uniform explicit class, while
retaining the all-input gap-schedule goal as unsolved.

## SA1. The source class and its one common schedule

Choose k>=1, odd centers M_j>=3, and integer error radii E_j>=0 with
4E_j<=M_j-3, for0<=j<k. Neither the actual coefficients nor their signs
are given to the sorting algorithm. They may be ANY odd integers c_j
satisfying

    ||c_j|-M_j|<=2E_j.

For q=2^k and m=tq+sum_j e_j2^j, define the actual key-position map

    P(m)=tq+C+sum_j e_j2^j c_j.                     SA1

Every choice is a bijection of the integers: reduction modulo2, division
by2, and repetition successively recover all bits; t recovers the lift.
The ordinary source is the inverse map restricted to [0,N), followed
by rank standardization. Translation C may also vary within a specified
bound. These are actual input permutations, not rank masks.

Let q_j be the smallest odd integer at least M_j/2. Then
2q_j-M_j is1or3. Put R_j=2E_j+4, and let t_j=ceil(log3 R_j).
For j=k-1,k-2,...,0 execute the scaled list

    2^j q_j, 2^j3^(t_j-1), ..., 2^j3, 2^j.        SA2

This word depends ONLY on the prescribed centers/radii, not on c_j,
its sign, the input's actual keys, or intermediate observations.
After this word append a complete gap1 to handle finite boundaries.
Repeated or out-of-range gaps may be omitted with their usual semantics.
The number before the final boundary cleanup is

    p=sum_j [1+ceil(log3(2E_j+4))].                 SA3

## SA2. Genuine normalization supplies the next higher-order premise

Induct on j from high to low. Higher normalized coefficients are1.
After fixing lower numeric bits, dividing physical coordinates by a=2^j,
and translating, the real position map of that component is

    position(2n)=2n, position(2n+1)=2n+c_j.

All components use the same c_j, and their distinct lower-bit physical
residues are preserved by the a-multiple passes. Both parity chains are
actually sorted. An odd gap g is held exactly when g>=|c_j-1|. If it
is not held and3g is held, its complete pass is a matching, updating

    c_j -> c_j-2g   when c_j-1>g,
    c_j -> c_j+2g   when 1-c_j>g.

The common translation C changes by+ag or-ag respectively. All other
coefficients are unchanged. If g is already held, nothing changes.
This is the explicit actual two-chain calculation; it is also a special
case of the project's previously proved ordinary folding action.

For the first gap q_j, 3q_j>=3M_j/2 and
|c_j-1|<=M_j+2E_j+1<=3M_j/2. The true3q_j-order holds, and2q_j-order
holds by parity. If active, the displayed update and2q_j-M_j in{1,3}
give |c'_j-1|<=2E_j+4. If inactive, c_j remains unchanged but the same
bound holds: inactivity with positive c_j implies M_j-2E_j-1<=q_j;
using2q_j<=M_j+3 gives q_j<=2E_j+4. The negative case is at least as
strong. Thus in all cases

    |c'_j-1|<=R_j.

The descending powers3 in SA2 now have both true parents at each step.
The first has triple at leastR_j; later triples were actually completed.
The last gap1 establishes c_j=1. This is an executed normalization,
not a separately chosen favorable higher-bit entry. Induction gives an
increasing translated infinite array after all p passes.

In particular unknown negative signs need NO initial top-degree flip
layer. RC2's preliminary k passes are not required for this common
signed construction. The cleanup was deliberately enlarged to handle
both signs: using the positive-source nearest-half gap blindly would
fail its matching premise for some negative signs.

## SA3. All finite moves, comparisons and scans remain paid

Assume |C|<=C_max and set the prescribed bound

    D=C_max+sum_j 2^j(M_j+2E_j+1).

Every raw input in SA1 satisfies |x_i-i|<=D. The RC3 finite locality
proof applies to the SAME common word: finite matching is not assumed,
the infinite reference has at mostN/2 inversion edges per pass, and the
boundary propagation and final gap1 are explicitly charged. Hence

    W <= Np/2+8D^2(p+1)^2,
    scans<=N(p+1), C<=W+scans,
    TOTAL<=3Np+2N+16D^2(p+1)^2.                    SA4

The constants are uniform over ALL coefficient signs, allowed errors,
and translations in the specified class. For N>=16D^2(p+1)^2 this is
at most3N(p+1). Source acquisition is not claimed free: SA1 specifies
the original input class, and the word executes from that actual input.

For example choose M_j=3^(k-j), E_j=min(E,floor((M_j-3)/4)) for a FIXED
integer E, and bound translations by an O_E(3^k) interval containing the
original AW translation. Then D=O_E(3^k), p=O_E(k). On a uniform
N>=C_E(k+1)^2 9^k range this proves O_E(Nk) TOTAL for the entire class.
Choosing k from N by the largest admitted integer gives k=Theta(logN)
for growing N. The same fixed word handles all members at that N.
This is still a structured class, not all N! original permutations.

## SA4. Ordinary rank perturbations use the existing whole-word theorem

Let F_N be the finite ordinary source class above, with the same fixed
word w for all its members and reference TOTAL bound A_N. Use the rank
distance d(x,y) equal to the minimum number of swaps of ADJACENT NUMERIC
LABELS converting the original permutation x into y. Section307, in
scratch-root-first-collision-rank-curl.md, already proves actual W and
actual C are each1-Lipschitz for this metric; scans depend only on w.
Therefore

    TOTAL(w,x)<=A_N+2 min_(y in F_N) d(x,y).         SA5

The word is not chosen after minimizing: all y use the SAME w. This is
an application of existing rank-distance transport, not a new Lipschitz
theorem or a theorem for physical-position edits.

If raw distinct integer values z_i differ by at most E_raw from a
reference raw array x_i, then only pairs whose reference values differ
by at most2E_raw can reverse order. The reference integer values are
distinct, so at most2N E_raw pairs can do so. After standardizing both
arrays, this is precisely the numeric-label distance of SA5, giving
TOTAL(w,z)<=A_N+4N E_raw. In particular an O(logN) raw-value perturbation
retains O(NlogN) TOTAL in the above regime. This is not the analogous
claim for moving keys O(logN) physical positions.

No covering-radius bound for ALL permutations is established. SA5
does not close the main problem without such a bound or a different
paid interface for the remaining inputs. Its actual contribution is a
larger uniformly handled family with internally acquired high-digit
normalization and explicit error cost, beyond RC's one affine orbit.

## Fresh checks

scratch_root_oct27_signed_affine_collapse.py verifies exact integer
position-map updates, held parents, and matching for496signed/error
profiles through6192periodic passes. All profiles at a fixed center/radius
list share the identical requested word. It also executes12finite
histories of length10000, including the final actual insertion:350609
moves and867144raw interior agreement checks. The source-class proof
is SA1--4, not these finite counts. No registered verifier was rerun.
