# Paying for selective acquisition: a complete conditional-module improvement

2026-10-27. Solo, unregistered, not Lean verified. This applies DSR's
compiler and the existing §542 matching-pass bounds. It proves exact scan
savings and lower ALL-input upper certificates for a fixed replacement
module, including every helper. It does NOT claim pointwise move or
comparison dominance, an exact minimax value, or a better final asymptotic
order for Shellsort.

## DP1. Score the whole word, not the demand set

At a real entry holding A, let Q0 be §542's descending smooth-hole
completion. For fixed demands T, compile its actual acquisition helpers
P_T, then append Q1 computed from the ACTUAL support A union gaps(P_T).
Define Q_T=P_T Q1.

For a matching pass at g<N, reuse
    m(N,g)=g floor(N/(2g))+max(0,N mod(2g)-g),
    wcap(N,g)=m(N,g),
    ccap(N,g)=N-g+m(N-g,g).
For a word Q that is actually parent-ready at every entry, define
    U_W(Q)=sum_g wcap(N,g),
    U_C(Q)=sum_g ccap(N,g),   S(Q)=sum_g(N-g).
The first two are uniform upper certificates, not exact common-input
maxima. S is the EXACT scan count on every input.

The new finite selector evaluates these three numbers for the EMPTY
demand and every single-demand candidate. It accepts only componentwise
nonworsening certificates and selects the smallest total among them.
This is optimization over this explicitly limited candidate list, not
over all demand sets or all sorting words. It consults only N,A and
integer closure certificates, never input values.

Lower certificates U_W,U_C do not imply that the same input's actual
W,C decreases. The selector's guarantee is a cheaper certified budget
and exact scan improvement. A prefix obtaining A is the same actual
paid prefix on both routes.

## DP2. Explicit useful demand with genuinely nonsmooth helper gaps

Take A={32,37}. The DSR grid has h=m=32. Request target36=32+4.
The shared midpoint path is
    48 (radius16), 40 (radius8), 36 (radius4).
After certified inert-helper omission, its executed word is
    P=(432,144,48,120,40,108,36),                 DP1
truncated by deleting gaps>=N. All requests and helpers are standard
complete insertion passes.

The support certificates can be checked without assuming any input:
- For48: neighbors32,64; 2*432=27*32, 3*432=1296 in <32,37>;
  2*144=9*32, 3*144=432; 2*48=3*32, 3*48=144.
- For40: neighbors32,48. The omitted360=8*37+2*32 is already held.
  2*120=3*(32+48), 3*120=360; 2*40=32+48, 3*40=120.
- For36: neighbors32,40. The omitted324=4*37+32+3*48 is now held.
  2*108=3*(32+40), 3*108=324; 2*36=32+40, 3*36=108.
Thus all actual passes are matching, with all support acquisition paid.
The original semigroup has conductor1116: in residue r modulo32, its
least member is37*((13r) mod32). Checking the32 representatives gives
the full interval[1116,1148), after which addition of32 propagates it.

The new support includes40 and120, outside the2,3-smooth family.
These are NOT omitted from the acquisition bill.

## DP3. Finite support certificate implies all-N scan savings

For N>=973, Q0 is the truncation of
    972,486,432,324,243,216,162,144,108,81,72,54,48,36,
    27,24,18,16,12,9,8,6,4,3,2,1.
Q_T is P followed by
    81,54,27,24,18,16,12,9,8,6,4,3,2,1.
The new word has no repeated executed gaps. Relative to Q0 it adds
    Aplus={40,120}
and removes
    Aminus={72,162,216,243,324,486,972}.            DP2
Other gaps are reordered but their scan charges are unchanged.

This support claim is a FINITE EXACT certificate, not extrapolation from
large N. All old smooth holes lie below1116. List all2^a3^b<1116, use the
residue membership test above, and compare with the new generators.
Above1116 both supports already hold every gap.
For N<1116 positive representations of a smaller gap cannot use a
generator>=N, so the same support difference simply truncates at N.

The omitted gaps really are acquired; for example
    72=2*36, 162=2*37+40+48, 216=6*36,
    243=3*37+36+2*48, 324=9*36,
    486=3*162, 972=6*162.
The actual order of acquisition is still essential for the parent
certificates; these identities are only used after P has completed.

It follows on EVERY input that
    S(Q_T)-S(Q0)
      =sum_(g in Aplus)(N-g)_+ -sum_(g in Aminus)(N-g)_+.
In particular, for ALL N>=973,
    Delta scans = -5N+2315 <0.                   DP3

## DP4. Uniform improvement of the standard W/C certificates

For every positive g<N,
    (N-g)/2 <= m(N,g) <= N/2,
    3N/2-2g <= ccap(N,g) <= 3N/2-3g/2.
Only the added and removed supports contribute to the difference of sums.
Since sum Aplus=160 and sum Aminus=2475,
    U_W(Q_T)-U_W(Q0) <= -5N/2+2475/2,
    U_C(Q_T)-U_C(Q0) <= -15N/2+4710.              DP4
Both are strictly negative for N>=973.
This lowers a VALID uniform budget for all allowed actual entry states.
It does not assert that Q0's budget is sharp or that the actual minimax
improves by the same amount.

At N513 the exact integer certificates are
                 U_W       U_C       scans
    baseline     5627      14951     10289
    demand       5018      14142      9580
    difference   -609      -809       -709
The prefix obtaining32,37 is common and paid; it is not represented by
these conditional-tail numbers.

## DP5. Arbitrary scale, unequal parents, and an identical suffix endpoint

Multiply every gap in A,Q0,Q_T by any integer d>=1, and take N>=973d,
without assuming d divides N. Let the original actual prefix hold32d,37d.
Every pass in both modules stays within its own d-runner; divided by d,
the runner is an ordinary possibly unequal-length input holding32,37.
Both modules end at the exact same unique d-sort of their entry.
Therefore ANY common suffix, including gaps mixing different d-runners,
has identical subsequent arrays and fees.

The global matching formulas already incorporate unequal chain lengths:
just replace each g by dg. The uniform differences become
    Delta scans = -5N+2315d,
    Delta U_W <= -5N/2+2475d/2,
    Delta U_C <= -15N/2+4710d.                   DP5
All are strict improvements for N>=973d.
No global input is padded. Common original prefix fees stay paid.
This gives a concrete all-N conditional replacement module that can be
stitched into a larger fixed word without a free suffix-state assumption.

Exact endpoint agreement does not prove actual cost dominance inside
the module. The guaranteed improvements remain DP3/DP5's scans and
DP4/DP5's explicit uniform certificates.

## Verification and scope

scratch_root_oct27_demand_payoff.py checks1344 fixed single-demand
candidates in48 parameter instances. Twenty instances admit strict
componentwise certificate gains.
It executes144 paired seeded complete histories,9 larger pairs through
N2048,46,080 exhaustive paired inputs at N6,7,8 for separate fixed small
modules, and6 scaled unequal-parent substitutions through N4867.
The scaled tests pay the original prefix and a genuine common nonmultiple
suffix, checking exact module endpoint equality and identical suffix fees.
There are2233 truncated support checks; the conductor certificate makes
the finite support argument valid for all larger N.

No frozen artifact or registration was changed. The global schedule
question remains open: a growing hierarchy must obtain these entry
orders cheaply enough and coordinate module savings across actual
histories. This conditional improvement alone does not change the
known global complexity order, and is not presented as goal completion.

