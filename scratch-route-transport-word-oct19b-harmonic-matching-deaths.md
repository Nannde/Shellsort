# Exact whole-matching harmonic denominator deaths

2026-10-19. Auxiliary identity for the unresolved variational-field
generator. This retains one actual matching color and its actual output.
It is not a drift theorem. It complements the root's isolated-edge
HG1--3 formulas and the joint threshold-grid duality.

Superseding live boundary: the root subsequently found and independently
replayed a q128 ordinary entry where even the C10 harmonic MIN field,
with each actual postcolor fully reoptimized, has negative whole-color
generator. Thus these identities cannot close that pure potential.
An additional reserve or a different construction is required.
The original logarithmic MIN cost is a different candidate; this
boundary must not be extended to it without a separate argument.

Fix an entry nondecreasing threshold field t, and a physical Ferrers
matching color c. The color compares disjoint pairs (k,j), putting min
on the source and max on the sink. Write B=R_j<A=L_k on a success.
For an entry high-left error i put

    d_i=#{j>=i:R_j<L_i},  m_i=#{j>=i:R_j<t_i}.

Let M_i(c) be the number of that color's successful sinks j>=i whose
entry value is below t_i and whose output value is at least t_i.
Then the exact postcolor denominator count is

    m'_i=m_i-M_i(c).                                  MD1

This holds whether or not the color also changes source i. All right
keys only increase. The entire remote denominator debit, if this source
remains an error, is therefore

    D_i(c)=H_(m_i)-H_(m_i-M_i(c))
          =sum_(r=0)^(M_i(c)-1) 1/(m_i-r).             MD2

If M=0 this is zero, including m=0. The isolated-edge debit M/m is a
lower bound, not an upper bound. Its exact extra batch debit is

    D-M/m = sum_(r=0)^(M-1) r/[m(m-r)] >=0.           MD3

Thus a proof cannot discard the same-color mixed correction as a
favorable rebate. A full-color example may have negative total mixed
correction even though each remote endpoint moves monotonically.

## MD2. Own-site service still admits the CF entry-index bound

If source i compares with a high partner of entry value B>=t_i and
B<L_i, let b=#{j>=i:R_j<B}. This entry partner is included in d_i,
with 0<=b<d_i, and its new source value is B. Since right keys only
increase, its actual new inversion degree is at most b. If it remains
an HL error, its postcolor contribution is at most

    C+H_b-H_(m_i-M_i(c)).

Consequently its actual cost drop is at least

    H_(d_i)-H_b-D_i(c).                               MD4

If its successful partner is below t_i, the source becomes correct
because its own R_i started above L_i and only increases. It then
exports its entire old contribution C+H_d-H_m and needs no denominator
debit. If its own comparison is ordered or absent, its numerator can
only decrease, and its drop is at least -D_i(c).

Summing the OWN comparison contributions over all physical colors
gives exactly the root's identity

    d_i+(C-1)m_i,

because each suffix-right inverse partner is encountered once. Hence
the actual full-color generator, summed at the same entry, obeys

    sum_c Delta F_HL,i(c)
       >= d_i+(C-1)m_i
             -sum_(c:source i survives as HL) D_i(c). (MD5)

The numerator-degree deaths not used in MD4 are a real favorable
reserve. The source can also cease being an error through an outside
model update, but none is assumed in this identity. The reflected LR
identity holds with left-prefix degree deaths and rising sink values.

## MD3. Binary meaning of the batch variable

For each fixed numerical t_i, M_i(c) counts the ACTUAL binary inverted
comparators of color c with sink j>=i. Their endpoints are disjoint.
It does not count independently optimized threshold matches. In the
Ferrers color d=j-k,

    M_i(d)=#{j>=i: R_j<t_i<=L_(j-d), 0<=j-d<q},

using only successful gates (the displayed inequalities themselves
imply success). This gives a concrete truncated correlation sequence
whose harmonic transforms occur in MD5. The common-field optimality
must pay these correlated transforms, or an exact path surgery must
replace the lost denominator members. Generic per-edge sampling and
the isolated HG2 generator are insufficient by themselves.

All equations use fixed numerical cuts at the actual entry; no
recomputed balanced field, uniform input law, or all-input priority
selection is asserted. The independent balanced-field initial-bank
theorem remains available for the MIN potential. No registered file
or frozen verifier was run or changed.
