# Comparison records complete the paid cleanup-relocation ledger

2026-10-27 solo continuation of RM. Unregistered, not Lean verified.
The local record-edge inequality is checked by an unbounded QF_LIA
encoding with an explicit left-boundary argument. The global accounting
below includes actual comparisons and scans, but is NOT the sharp DJ
arbitrary-suffix conjecture or a new Shellsort complexity order.

## RT1. Why a pure retirement bound for comparisons is false

For an actual x in Fix(4,6), write x'=F_gx, y=F_2x and let R_h(z)
be its actual nonroot prefix-minimum record count in h-chains. The
comparison commutator satisfies exactly

    kappa_C(x,g)=kappa_W(x,g)
       +R_g(y)-R_g(x)+R_2(x)-R_2(x').              RT1

The common scan components cancel. The R_2 terms must be retained;
they telescope along the same original P trajectory. Even k_g(x)=0
can have a nonzero kappa_C, so RM's move support cannot be reused for
comparisons by assertion.

The remaining record difference also needs a real boundary allowance.
For every odd g>=3 there is a finite Fix(4,6) input with k_g=0 and
R_g(F_2x)-R_g(x)=1. A construction is given in RT4. Thus neither
removing R_2 terms nor bounding this last difference by c*k alone works.

## RT2. A boundary-potential rank-edge certificate

At an original LOW mask S in Fix(4,6), let pi(S)=F_2S. Its possible
holes are pairs(u,v=u+2) with u HIGH and v LOW. For an existing LOW key
or an admissible next marked key at p, define chi_g(S,p) to indicate
that a LOW site lies to its left in the same g-chain.

For odd g>=3, actual2g-order is held. Consequently chi is0 if p<g,
is1 if p>=2g, and in the middle range equals the LOW bit at p-g.
Define the explicit node correction

    psi_g(S)=sum_holes(u,v)
                 [chi_g(S,v)-chi_g(pi(S),u)].       RT2a

There are at most two holes. This is a signed boundary correction;
it is not assumed nonnegative. Empty/full masks have correction0.

Take an admissible rank edge T=S+p; the marked key in pi(T)\pi(S)
is at p'. Let d_g(S) mean that S had a hole and F_gS is now2-sorted.
Put g=2c+1. There are two exceptional original edges:

E1: parity LOW counts(a,b)=(g,c-1), even hole only, marked position p=g.
E2: parity LOW counts(a,b)=(c,g), odd hole only, marked position p=g+1.

Let epsilon_g(S,p) be1 on these edges and0 otherwise. The checked
all-parameter inequality is

    chi_g(S,p)-chi_g(pi(S),p')
      <=d_g(S)+d_g(T)+psi_g(T)-psi_g(S)+epsilon_g(S,p).  RT2b

Summation along ONE original numerical rank path uses the existing exact
comparison edge formula: sum chi_g=scans_g-R_g. The node corrections
telescope to0 and each retired interior threshold is counted twice.
The two exceptional source masks are incompatible on one increasing
path: E1's source contains physical site2g, while E2's does not, but
E2's source has larger cardinality. Thus at most one can occur. Write
E_g(x) for their actual occurrence count. We obtain

    R_g(F_2x)-R_g(x)<=2k_g(x)+E_g(x), E_g(x)<=1.     RT2c

## RT3. Exceptions are paid once per genuinely eligible gap

Either exceptional mask contains a genuine g-inversion: E1 has g HIGH,
2g LOW; E2 has g+1 HIGH,2g+1 LOW. A previously completed g is retained
under every later complete pass, so E_g cannot occur on a repeat of g.
It also requires2g<N. For a fixed original array of length N, only
odd3<=g< N/2 are eligible. Hence along ANY actual P,

    sum_g E_g(x_g)<=max(0,floor((N-3)/4)).          RT3

This does not charge1for every pass or assume a bounded pass count.
Arbitrary repetitions and order are allowed. Even gaps>=4 are inert
on the class, and g2 commutes with its own cleanup, so their local
comparison commutators are0. As in RM, P excludes gap1; final sorting1
may be left in the common tail R.

## RT4. Finite-boundary symbolic verification and a necessary example

scratch_root_oct27_record_retirement_symbolic.py splits odd g bymod4,
both source parity-count parities, the two hole flags, and the marker's
mod4runner:128cases. Illegal edge types are recorded EMPTY. On every
nonempty type, assumptions are SAT, required four-runner fold bounds
are checked, and the negation of RT2b returns UNSAT in QF_LIA.

Unlike RM's move fee, record indicators depend on the finite LEFT
boundary, so physical translation is not silently used to discard it.
The marker can only matter below2g+2: its2-projected position differs
by at most2; above that both left-LOW indicators are1 and changing the
marked key cannot affect psi's boundary tests. The marked parity count
is therefore bounded by this genuine position condition. The opposite
parity count is written b0+2g*l with0<=b0<2g and UNBOUNDED l>=0.

When l>=1 all opposite-parity positions relevant to the middle indicator
are LOW, and that parity's own hole is beyond2g and contributes0to psi.
Its effect on the full g-sort is the common2gl output translation, which
preserves hole retirement. Thus the encoding branches on l0 versusl>=1
without variable products or bounding l. Candidate source/target runner
counts and literal finite nonnegativity are included. No comparisons
are computed using infinite LOW tails as if they supplied a free lower
key at a finite chain root.

This is a solver-assisted proof, not Lean or independent proof-assistant
verification. Earlier stronger support tests failed and are NOT used:
without psi or the exceptional edges RT2b is false.

For a concrete necessary exception, take N=2g+1. Let S have even LOW
sites0,2,...,2g-4,2g and odd LOW sites1,3,...,g-4. Assign the smallest
|S| numeric ranks to S in physical order, the next rank to g, and the
remaining ranks to remaining sites in physical order. This is an
ordinary Fix(4,6) linear extension. At g3 it is

    [0,4,1,3,5,6,2].

For this construction E_g=1,k_g=0 and R_g(F_2x)-R_g(x)=1. A repeated
g has E_g=0. The positive boundary cost cannot be charged to retirement.

To verify the family for all g=2c+1, its two parity inversions are at
(g-2,g) and(2g-2,2g). The keys at g and2g are consecutive numeric ranks
3c and3c-1. The actual g-pass only exchanges these two keys; it is not
a root-reaching exchange. The odd2-hole interval expands down by one
rank and the even2-hole interval shrinks up by one, with unchanged union,
so k_g=0. Repairing both2-holes first instead creates exactly one root
g-inversion at(g-2,2g-2), giving the additional record. All other relevant
comparisons are ordered by the assigned increasing rank lists. This is
an explicit infinite-family argument, separate from the finite checks.

## RT5. Full actual W/C/scans relocation, with no pass-count multiplier

Combine RM2 with RT1--2. At an actual step,

    kappa_C<=3k_g+E_g+R_2(x)-R_2(F_gx).

Moving the2-pass right through P by the same hybrid-word telescoping
as RM5 adds at most k_g in future COMPARISONS, because the local
post-repair endpoints have rank distance<=k_g and existing307 applies
to the whole actual common remaining suffix. Let

    K=sum_t k_(g_t)(x_t), E=sum_t E_(g_t)(x_t),
    DeltaR=R_2(x)-R_2(Px).

For ANY x in Fix(4,6), prefix P of gaps>=2, and common arbitrary tail R,
compare delayed(P,2,R) with early(2,P,R). Their actual fees satisfy

    Delta W<=2K,
    Delta C<=4K+E+DeltaR,
    Delta scans=0,
    Delta TOTAL<=6K+E+DeltaR.                      RT5

Here K<=N-1,E<=max(0,floor((N-3)/4)), and DeltaR<=2. All records,
actual prefix costs, the moved2-pass, and the full common suffix remain
paid. This is a uniform linear allowance independent of |P| or |R|,
with a specific once-only retirement/boundary decomposition.

Coarse linear allowances were already accessible from rank-distance
arguments; RT's contribution is closing the actual comparison ledger
without paying separately at every pass. It does NOT prove the sharper
DJ arbitrary-Q deletion constants, a sub-Pratt upper, or a cross-scale
shared bank. Different parent scales can use different threshold sets;
an all-scale charge requires a further theorem. Scaled local metrics
also cannot be exported across unrelated parent chains for free.

## Independent literal checks

scratch_root_oct27_record_retirement_ledger.py checks680084admissible
finite rank edges, including the signed psi correction and exact
exception patterns. It also replays100ordinary histories through N127,
2000prefix steps with repeated gaps, and checks actual complete early/
delayed W/C/scans against RT5. Ten explicit growing exception inputs
verify that k0 still requires the+1 allowance and that it is not reused
on a repeated gap. All audits use new filenames. Goal remains active.
