# Binary restriction retains residue phases: an exact two-child history interface

2026-10-28. Companion to the ternary CR and cutoff CT recursions. This
proves the binary direction only after retaining the necessary phases
and affine charges. It does not prove the desired R*m*k fee lower or
the unrestricted Shellsort optimum.

## PR1. A row family closed under binary restriction

For even R=2^m, m>=2, odd q, integer phase phi and drift d, define

    T_(R,q,phi,d)(i)
      =i+d+q(R-1)-2q*((3q)^(-1)i+phi modR).          (PR1)

Its residues form a permutation because its linear coefficient modulo
R is3^(-1), so it is an affine integer bijection. Its mean displacement
per R-period is d. The original rectangle is the composition of rows
(q,phi,d)=(3^b,0,0), executed in the source definition from b=k-1 down0.

Restrict ONE row to physical parity c in{0,1}. Write I=(3q)^(-1) modR,
eta=(c+phi) mod2, and let

    c'=(c+d+q(R-1)) mod2,
    phi'=((I*c+phi-eta)/2) mod(R/2),
    d'=(c+d+q-2q*eta-c')/2.                         (PR2)

All divisions by2 are exact integer divisions. Then for EVERY signed t,

    T_(R,q,phi,d)(2t+c)
        =2 T_(R/2,q,phi',d')(t)+c'.                 (PR3)

Proof: the residue index on the left has parity eta and can be written
eta+2*((I*t+(I*c+phi-eta)/2) mod(R/2)). Substitute into PR1 and collect
the constant and output parity. Reduction of I modulo R/2 is the required
inverse for the smaller row. No input approximation is involved.

For a row composition, propagate c' as the next row's INPUT parity,
and apply PR2 at each row. This constructs two explicit smaller-period
row compositions Z_0,Z_1 and final parities e_0,e_1, satisfying

    X(2t+c)=2 Z_c(t)+e_c for all integers t.          (PR4)

The child's mean displacement is the sum of its row drifts. It need not
be zero. Its charge can be subtracted as a common key translation when
only comparisons matter, but it must be restored when asserting exact
raw-label equality. Its phases cannot be discarded at all.

## PR2. An unshifted smaller rectangle is generally the WRONG child

For the original R8,k2 rectangle, the odd runner cannot be expressed as
2 X_(m-1,k)(t+delta)+C for ANY integer translation delta and constant C.
It suffices to check delta modulo4, since adding4 to delta only adds a
constant to that affine child. The four lists of raw differences at
t0,...,3 are

    delta0: 11,-5,-5,-5;
    delta1: 9,9,9,-39;
    delta2: 23,23,-25,-41;
    delta3: 37,-11,-27,-27.

None is constant. This is a finite exact counterexample to translation-
only binary self-similarity, not a counterexample to the enlarged phase
family PR1--4. The ternary source recursion cannot be copied unchanged
into the binary direction.

## PR3. The real high-priority prefix splits with an exact paid fee

The original X_(m,k) holds3^k-order, which every complete pass preserves.
In the mixed word a gap without a factor2 has form r3^b, r in{1,5,11}.
If b>=k it is a multiple of that retained order and inert. Otherwise its
priority is at most

    Z_k=11*9^(k-1).

Hence every NONINERT request with priority>Z_k is EVEN. All remaining
odd requests there are true identities on the same current state.
Even requests keep the two physical parity runners separate. Complete
insertion of gap2g on X restricts to complete insertion of gap g on
Z_0 and Z_1, with PR4 preserved at every complete boundary. This uses
the actually transported raw keys, not a new choice of child after a pass.

If one parent-period R pass pays e moves and its two child periods R/2
pay e_0,e_1, then

    e=e_0+e_1.                                     (PR5)

Both children belong to the SAME original and are executed together.
The identities therefore sum along the entire high-priority prefix.
Dividing gaps by2 divides their priority by4 and preserves priority/tie
order, so the child requests have cutoff Z_k/4. Inert large requests
may be discarded only after their actual held-order justification.

All relevant histories remain matching because the parent2g and3g
orders have actually been acquired. The verifier checks these orders,
but the exact runner restriction itself also follows directly from
ordinary complete insertion and the strictly increasing key map2z+e_c.

## PR4. Relation to the main remaining proof

This adds a legitimate binary splitting operation to the ternary column
restriction. The state needs the whole tuple of residue phases and
integer row charges; a recurrence depending only on(m,k) loses the exact
child inputs. PR5 is equality of real paid fees, not a license to sum
the maxima for independently optimized children.

A uniform lower would still require controlling the generated phase
families, or a common potential on them, with constants independent of
m,k. No such estimate is proved here. The finite evidence that many
different band gaps pay sizable fees cannot substitute for it. CT6's
uniform diagonal bound remains unproved, and the finite transfer RF
cannot be invoked to claim an asymptotic lower until that gap is closed.

## PR5. Verification

The independent phase audit checks9072 signed original identities,
72 exact child mean-charge formulas,1565 actually executed even-prefix
passes,107236 evolved raw-label identities and176 actual inert odd
passes. Every parent fee equals the sum of its simultaneous child fees.
The translation-only counterexample is exhaustively checked over its
four possible shifts. All checks pass. These are exact periodic history
checks, not executions of finite arrays or an asymptotic complexity test.

The formulas PR1--5 hold for arbitrary row descriptors in their stated
domain and for every genuine prefix described above. The main optimal
fixed-schedule objective remains active and unresolved.
