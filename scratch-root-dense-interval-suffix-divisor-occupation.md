# Actual dense interval descent: exact quotient holes and a divisor-occupation bound

2026-10-15. Root alone, returning to the main whole-tail payment gate
after436/437's INPUT-law work. Uses304's proved half-hole bound,
retained-order preservation and elementary interval-semigroup arithmetic.
No new half-hole theorem, divisor-sum priority or improved global
Shellsort asymptotic claim. Not Lean-verified.

## Exact all-parameter quotient, at the actual current checkpoint

Let integers r>=1 and M>=r+2 be given, and S=<r+1,r+2,...,M>.
For a target gap r, define its quotient semigroup

    T={ell>=0:ell*r belongs to S union{0}}.

Then the ENTIRE quotient hole set is the initial interval

    Z_>=0\T={1,...,kappa},
    kappa=floor((M-1)/(M-r)).                     (1)

To prove it, sums of exactly t interval generators attain EVERY integer
in[t(r+1),tM]. For1<=ell<=r, representing ell*r uses at most ell-1
generators, because ell(r+1)>ell*r. The largest possible upper endpoint
with that many generators is(ell-1)M. Thus representation requires

    ell*r<=(ell-1)M, equivalently ell(M-r)>=M.

It is also sufficient: choose t=ell-1; its lower endpoint is at most
ell*r because ell<=r+1, and its upper endpoint is now large enough.
Since the interval includes r+1,r+2, every integer at least r(r+1)
is representable (the consecutive-pair conductor). Therefore ell>=r+1
has no holes. The criterion above gives precisely the missing integers
1,...,ceil(M/(M-r))-1, equal to(1). In particular it covers the r=1
case: T has the single hole1, as it should for a final1 pass after
holding every gap2,...,M.

The formula concerns a genuinely held CONTIGUOUS interval. It cannot
be applied to just its two endpoints or to an interval whose gaps were
skipped and not proved retained. Other held constraints may reduce the
actual hole set; using this interval alone is a safe relaxation.

## One real suffix acquires the interval required by the next pass

Suppose entry x holds EVERY gap in[m,m+w], with integers m>=2,w>=1.
Set M=m+w. Execute the ENTIRE fixed word

    Q_m=(m-1,m-2,...,1).

Every earlier executed gap remains held. Thus, immediately before its
actual r-pass, the SAME input trajectory holds all of[r+1,M]. By(1)
and the existing304 half-hole theorem, EVERY finite r-chain C obeys

    W_r(x_before)<=floor((1/2)sum_C |C|*kappa_r(C)),
    kappa_r(C)=min(|C|-1,floor((M-1)/(M-r))),
    W_r<=floor(N*kappa_r/2).                     (2)

Unequal chain lengths and missing finite tail slots are retained in
the first expression. Vacuous gaps>=N are deleted from the actual
legal word; their orders are already vacuously true, so the same
proof works for every N, not just N divisible by an anchor.

This is a chronological all-input upper: each fee is proved on the
ACTUAL state with all the constraints previously acquired there.
Summing upper bounds is safe; no assertion of simultaneously attained
stage maxima is made. In particular it does not invoke435's terminal1
negative credits after changing the remaining suffix.

Let K=M-1=m+w-1, and define the finite arithmetic occupation

    F(m,w)=sum_(s=w+1)^K floor(K/s).

All passes including every connector are paid:

    W_(Q_m)(x)<=sum_(r=1)^(m-1)floor(N*kappa_r/2)
                    <=N*F(m,w)/2,
    C_(Q_m)(x)<=N*F(m,w)/2+scan_N(Q_m).           (3)

The mandatory scan is EXACTLY

    scan_N(Q_m)=a*N-a(a+1)/2,
    a=min(m-1,N-1),                              (4)

and C<=W+scan is only an upper transfer, not an equality for arbitrary
actual inputs. The complete word ends1 and sorts all entries. Initial
acquisition of the interval remains a separate actual prefix fee.

The theorem scales inside physical residues: if the entry holds every
gap dm,...,d(m+w), execute dQ_m. Its actual residue chains may have
unequal lengths; summing their bounds gives the SAME N*F(m,w)/2
move upper and comparisons add sum_r(N-dr)_+. The output is d-sorted;
it is not necessarily fully sorted for d>1.

## A literal hole-lifetime/hyperbola occupation, without free extra states

The SAME arithmetic budget also has a second exact form:

    F(m,w)=#{(s,ell):w+1<=s<=K,1<=ell, s*ell<=K}
          =sum_(ell=1)^floor(K/(w+1))
                     (floor(K/ell)-w)_+.         (5)

Here s=M-r increases by one as the real word acquires each new gap.
Every quotient hole ell persists only while s*ell<=K. Thus(5) counts
the occupation/lifetime of actual available hole lags along this
specified held-interval history. It is not a sum of arbitrary inputs'
energies, not a proof that all inventory pairs are used, and not a
rank-unit Green/Carleson bound. Its merit is that its growth can be
computed uniformly for the ENTIRE dense remaining word.

Elementary harmonic comparison yields

    F(m,w)<=K*(harmonic_K-harmonic_w)
           <=K*ln(K/w),
    F(m,w)>=K*(harmonic_K-harmonic_w)-(m-1).       (6)

For a fixed conductor interval that is wide relative to m this budget
is O(m); for two consecutive old anchors w=1 it is O(m logm). Exact
small w versus large w dependence is retained by the floor sum rather
than substituting an unrelated global conductor bound at every stage.

## Consecutive-anchor full descent, and retained comparison overhead

For the source class Fix(q) intersect Fix(q+1), choose m=q,w=1.
Then K=q and

    F(q,1)=sum_(s=2)^q floor(q/s)=D(q)-q,
    D(q)=sum_(s=1)^q floor(q/s),
    W_(q-1,...,1)<=N[D(q)-q]/2
                    =(Nq/2)lnq+O(Nq).          (7)

This improves the crude O(Nq^2) one-time inversion reserve for this
specified full dense word. It does NOT improve343's O(Nq) conditional
dyadic backbone, which deliberately omits many of these connectors,
or432's O(Nlog^2q) conductor-Pratt suffix. Its role is to pay all the
extras when a candidate really executes a dense interval, rather than
quietly discard them or price every one by the full conductor.

For N>=q every input pays the scan component

    (q-1)N-q(q-1)/2.

For N>=2q this alone is Theta(Nq), whatever the actual moves. Thus the
full dense word cannot be inserted at growing q without its real pass
budget. The conditional lower340, for N>=2q^2 and ALL effective gaps
at most q-1, supplies Omega(Nq) for moves on a common original source;
it applies in particular to this dense suffix. Combining the existing
lower with(7) leaves a logarithmic gap for this specified word:

    Omega(Nq)<=max_Fix(q,q+1)W_(q-1,...,1)<=O(Nqlogq). (8)

No Theta claim is made. Numerical periodic tent profiles can suggest
growth but do not replace an all-size lower.341's actual256-cycle
mean4661/16>256 is consistent with this upper and already rules out
the overly sharp coefficient1 for arbitrary normalized-state duals.
We do not repackage that earlier cycle as a new lower.

## Relation to433--435 and the still-missing global budget

Each current r-pass has a valid finite same-source edge price, and
430 supplies a corresponding normalized-state dual. But the sum of
these isolated prices in(3) can still overestimate the whole-word
critical occupation; it does not prove all those duals telescope with
no regeneration. The exact floor occupation quantifies one safe
fallback budget when435's terminal-dual cancellation cannot compose.

In particular433's correctly defined WHOLE-remaining-tail net prices
satisfy sum_j eta_j=rho_(S,Q_m)<=F(m,w)/2. This is a uniform growing-
parameter aggregate bound, with a verified finite-N fee behind it,
not the invalid sum of terminal1 credits435. It remains too large
for the desired near-polylogarithmic global price in this dense plan.

## Independent verification

The new standalone audit reconstructs2628 interval quotient semigroups
by2698080 positive-closure membership checks,1264 exact hyperbola/
harmonic sums and160 consecutive-anchor divisor identities. It runs
101815 complete ordinary same-input suffix histories/774460 real
passes, including101719 exhaustive small entrances,96 growing-arity
all-length examples and4 unequal-residue scaled histories. All pass.
The all-size proof is(1) plus304, preservation and the actual scan
transfer, not numerical extrapolation or a periodic witness estimate.
Earlier frozen verifier drivers/algorithms are not run or modified.

A useful global construction must control actual prefix acquisition,
the connector count and either this whole dense occupation or sharper
signed residuals uniformly across scales. We have not constructed a
schedule attaining the unrestricted matching bounds or proved a new
lower excluding all schedules. All divisor atoms, endpoint Green/
transport packing and arbitrary-n global stitching remain unfinished.
The secondary uniform-INPUT TOTAL problem is also OPEN; (3) is an
all-input conditional upper, not an output-law reset or new mean bound.
