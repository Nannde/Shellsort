# A genuine three-child static-window compression family

2026-10-17. Positive arithmetic construction, not a successful-move bound.
The large number of scans remains explicit. No frozen registry is used.

Let d=3^J and R=bd+1. Recursively acquire the same child word on all
three physical residue chains, with child modulus e=d/3 and the SAME R.
Let T be the exact child output semigroup, with conductor C. It contains
e and R. The true parent entry is S=<3T,R>, and exactly

    S_(mod 3=k) = kR+3T,                 k=0,1,2.

Indeed any coefficient of R can be reduced modulo3, since R belongs to
T. Thus every integer at least 3C+2R is genuinely held at entry.

Set K=ceil((3C+2R)/2). Execute once every missing integer g in [K,K+d)
whose residue modulo3 is nonzero, in ANY fixed order. Both matching
parents are real: 2g>=3C+2R is entry-held, and 3g belongs to3T because
g>=C. The construction therefore uses actual fundamental matching passes
on ordinary inputs. It does not use a surrogate free merger or scans.

Every sum of two new window gaps is already in S. Consequently the exact
output is S'=S union union_g(g+S). The old positive multiplicity is d,
whereas two distinct window gaps differ by less than d. No acquisition
can render a different missing window gap inert. The compiled active set,
pass count and output semigroup are independent of its chosen ordering.

Write child Apéry entries a_s modulo e. The parent entry entries are

    w_(3s+k)=kR+3a_s,                    k=0,1,2.

For every residue r not divisible by3 let t_r be its unique representative
in [K,K+d). Then the output entries satisfy the exact clipping rule

    w'_r=min(w_r,t_r),                   r not divisible by3,
    w'_(3s)=min(3a_s, R+t_(3s-1), 2R+t_(3s-2)).

All suffixes in these expressions are modulo d. To prove the first line,
a representation using one new gap and a nonzero old increment is at
least K+d and loses to the available same-residue representative. For the
second line, an old increment in class1 or2 is respectively R+3u or
2R+3u. If u>0, then3u>=d and the increment loses to the corresponding
zero-u representative. A new gap already held at entry is harmless in
these formulas: its candidate was available beforehand.

Every nonzero mod3 entry is <K+d. Each zero mod3 entry is at most
R+t_(3s-1)<K+R+d. Hence

    c(d,R) <= ceil(3 c(d/3,R)/2+R)+R.

Since c(1,R)=0, induction gives, for example,

    c(d,R) <= (4R+1)((3/2)^J-1)
             =O(R d^(log_3(3/2))).

At the main node R=q+1 this is O(q^a0), where

    a0=1+log_3(3/2)=1.369070246... < sqrt(2).

Thus any exponent a strictly between a0 and sqrt2 eventually absorbs the
constant. This is a true compression postcondition for the paid-prefix
bootstrap, with an independent static window at each true ternary node.
Its total pass count is O(q), so it supplies NO subquadratic-log price by
itself and has no conflict with the comparison lower bound.

The whole numerical odd/nonzero-mod3 phase also has fixed roles: every
pair sum of supported gaps is entry-held, forbidding inverse paths of
length2; all longer adverse preimage sums are entry-held as well because
they are above the same conductor barrier. The unresolved fee obligation
retains the rich actual child entry, all three child numeric histories,
and one shared three-way numerical shuffle. It is not the sum of three
independently worst checkpoint inputs.

The pure constructor is
`scratch-route-global-word-continuation-ternary-window.py`. It returns
the actual word and phase entries and supports reflected ternary-residue,
ascending, and descending priorities. All arithmetic assertions concern
one successively updated semigroup. The construction is a new alternative
to the binary static odd window, not a claimed final asymptotic result.
