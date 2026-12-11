# Exact generator acquisition marginals, complementarity, and correction of422

2026-10-14. Root alone. The min-plus update is standard numerical-semigroup
arithmetic applied to420's paid closure interface; no novelty claim for
the arithmetic. Not Lean-verified. Main and secondary goals stay ACTIVE.

## Explicit correction: total acquisition comparisons must remain in the formula

Section422 equation(422.4), its source-note equation(422.2), and the
corresponding through422 checkpoint omit acquisition costs and MUST NOT
be used as total-package comparison upper bounds. The scan formulas,
basis characterization and basis-only matching bounds remain valid.
The accompanying verifier checked only those components; it did NOT
verify the displayed package upper. Its successful checks therefore
do not certify the incorrect upper. Registered originals are preserved
for audit history and superseded here on these claims.

Let x be the actual entry, A=(q,q+1) in that order (or its reverse),
y=T_A(x), and let Q_B execute each basis gap once. Put

    E_A(x)=C_A(x)-[(N-q)+(N-q-1)] >=0.

For N>2H with ALL old gaps>=2H held at x, actual complete passes preserve
the span barrier. Consequently the correct package upper is

    C_(A,Q_B)(x) <= C_A(x)+floor(N/2)b+sum_(e in B)(N-e)
                 =P(N,q,t)+E_A(x)+floor(N/2)b.

At N=2H the basis comparison count is exact on EVERY state, hence

    C_(A,Q_B)(x)=P(2H,q,t)+E_A(x).

There is no bound on E_A from the scan identity alone. It is bounded
above by W_A using the per-pass transfer, but W_A still needs to be paid.
Merely retaining q and q+1 gives no free bound on their acquisition.

A literal counterexample to the old displayed upper has
N=7,H=q=2,t=1, x=(0,1,2,3,5,6,4). All gaps>=4 are held; B is empty.
Actual gap2 has W=1,C=6 and gap3 then has W=0,C=4. Total C=10 exceeds
the old purported bound(7-2)+(7-3)=9. The correct E_A=1 restores equality.

There is also a count correction: relative to retained q alone, adding
q+1 removes min(t,q-1) first-window obligations at H=tq. For t<q-1,
t are removed and q-1-t REMAIN. Section422's manuscript sentence saying
q-1-t are removed reverses these counts; its basis and cardinality
formulas themselves are correct. In the conductor regime the number
removed saturates at q-1.

## Exact min-plus update with the smallest retained gap unchanged

Let S contain q=min(S)>0, and let g>=q be a new legal generator.
Use the infinite extension of the actual finite retained generators;
only membership below N will be queried. Let w_r be the least element
of S union{0} in residue r modulo q, infinity if unreachable. Define
S'= <S,g> and m=q/gcd(q,g). Then

    w'_r = min_(0<=k<m) [ k*g+w_((r-k*g) mod q) ].

Every S' element has form s+k*g. If k>=m, removing m copies of g leaves
the same residue and a smaller element still in S'. Thus no residue
minimum needs k>=m. Conversely each finite term is an actual S' element,
proving equality. Infinity is preserved in the usual min-plus sense.
If g is already retained the update is the identity. No assumption
gcd(S)=1 or finite conductor is needed.

This computes a real semantic change after an actual complete g-pass;
it does not compute the pass's move cost or probability pushforward.
For g<q the smallest retained gap changes, so the current basis window
must be rebased. The formula at the old modulus remains an arithmetic
membership formula but is not automatically the minimal band basis.

## Exact weighted saving of a generic closure obligation

For N>=2H,H>=q, let e_r be the representative of residue r in[H,H+q).
The exact mandatory scan price of420's minimal generic basis is

    V_(N,H)(S)=sum_r (N-e_r) [e_r<w_r].

Because S subset S', w'_r<=w_r, so the exact saving after acquiring g is

    D_g V(S)=V(S)-V(S')
             =sum_r (N-e_r) [w'_r<=e_r<w_r] >=0.

The basis loses precisely these elements; unchanged q means the windows
are identical. The mandatory scans of executing g then the new basis,
relative to executing the old basis alone, differ exactly by

    (N-g)-D_g V(S).

This is a scan-component equality, not a comparison improvement theorem.
To compare actual fees on one entry x, the g acquisition has cost
C_g(x)=(N-g)+E_g(x), and basis costs depend on their actual histories.
At N=2H both basis comparison costs are exact, so the genuine total
comparison difference for these two local tasks is EXACTLY

    C_(g,B_S')(x)-C_(B_S)(x)=C_g(x)-D_g V(S).

Both options close the full band; the g-option also retains g and can
produce a different output. Any common later suffix must still be
analyzed on those actual outputs. For N>2H the basis moves add further
same-history terms and cannot be erased using the scan formula.

This gives a paid local decision test on the full image class. A
distribution-specific version may average E_g under the actual prefix
pushforward;421 forbids silently replacing it by a uniform-image law.

## Savings have complementarity: no generic diminishing-returns claim

The weighted saving from adding generators is monotone but need NOT be
submodular. Let S=<4>,N=20,H=10,q=4. The old primitive basis is
B={10,11,13}, with scan weights10,9,7 respectively.

    no addition: V=26;
    add6:        V=16 (only10 removed);
    add7:        V=17 (only11 removed);
    add6 and7:   V=0  (13=6+7 additionally removed).

Thus the marginal saving of6 is10 initially, but17 after7 is retained.
The saving function F(A)=V(S)-V(<S,A>) violates submodularity:
F({6})+F({7})=19 <26=F({6,7})+F(empty).
Subtracting the modular acquisition scan fees does not fix this failure.
It does not prove greedy selection cannot work for some restricted
interface; it rules out invoking submodular greedy guarantees here
without a new premise.

The complementarity is present at arbitrary physical size. Scale all
gaps and lengths by d>=1: q=4d,H=10d,N=20d,g=6d,7d. All other residues
in the q-wide window remain unreachable in all four semigroups and
cancel in the marginal. The three affected elements10d,11d,13d give
marginal savings10d versus17d, so the violation has size7d. Acquiring
the initial4d order and the two extra gaps still has actual cost; this
is not an uncharged optimal-schedule claim.

## Proof obligations retained

420 prices generic band closure exactly in scans. The current update
prices one new generator's semantic benefit exactly, and the correction
keeps its actual cost in the comparison ledger. Cross-scale stitching
must update the semigroup after EVERY actual pass, including basis
passes: adding saved prices from several unchanged hypothetical base
semigroups is not a same-history identity. Deterministic all-input word
selection, actual transport/move budgets and final comparison matching
remain unresolved. Neither goal is achieved by this local interface.
