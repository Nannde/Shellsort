# A bounded all-length spatial bank and the retained joint fee route

2026-10-17. New unregistered continuation. No registered artifact or old
verifier is edited or executed. Work remains directed toward a proved
actual-wholeword paid compression bound. The joint fee inequality below
was an intermediate conjecture and is now disproved by an explicit
periodic motif (see the update below), not an achieved complexity theorem.

Use one actual ordinary input of length N retaining q and q+1, with its
genuine affine rank extension. For every integer threshold u modulo N,
let a(u) be the q-runner lower counts in one common physical gauge and
z(u) the nonnegative anchor chips. Their total is M=q+1. For 1<=L<=q set

    W^L_r(u)=sum_(j=0..L-1) z_(r-j)(u),
    H_L(z)=(1/L) sum_r W^L_r log[q W^L_r/(LM)].

The zero convention is 0log0=0. Define actual ordinary banks

    B(X)=(1/q) sum_(u mod N) H_1(z(u)),
    A(X)=(1/q^2) sum_(u mod N) sum_(L=1..q-1) H_L(z(u)).       (TI1)

These use every threshold of the SAME actual ordinary input. No threshold
state is chosen independently. B differs from the earlier raw chip bank
only by a constant, so its actual pass drops agree exactly.

## A genuinely O(N) all-length bank

Put p_r=W^L_r/(LM). Then p is a probability vector, p_r<=1/L, and

    H_L=M KL(p || uniform_q),
    0<=H_L<=M log(q/L).                                    (TI2)

The upper follows from log(qp_r)<=log(q/L), integrated against p.
Consequently

    0<=A(X)<=NM/q <= 2N,
    0<=B(X)<=NM log(q)/q.                                  (TI3)

Indeed sum_(L=1)^q log(q/L)=qlogq-log(q!)<=q, by comparison with the
integral of log. A sum of log(q) separately capped dyadic banks would
miss this sharper bound: the uniform averaging over ALL lengths gives
large physical windows a nonvanishing aggregate share.

Every actual complete matching pass retaining q,q+1,2g,3g decreases each
H_L by the simultaneous sliding-diffusion theorem. It therefore decreases
A and B on the same trajectory. This holds for arbitrary gap order,
repetitions, and visits to a scale after intervening actual passes. Thus

    sum_t Delta_t A <= 2N,
    sum_t Delta_t(B+A) <= (NM/q)(log q+1).                  (TI4)

This is a common fund, purchased once, rather than an independent bank
for every L or every pass.

## Exact rank-edge sensitivity

A legal rank reveal moves one chip from r to r+1. At length L only the
window ending r loses a chip and the window ending r+L gains it. Put
ell(x)=xlogx-(x-1)log(x-1), x>=1. If their old loads are C>=1 and D>=0,

    H_L(z)-H_L(z_next)=[ell(C)-ell(D+1)]/L.                (TI5)

The linear centering terms cancel. Since 0<=ell(x)<=log(M)+1 for
1<=x<=M, the unscaled per-threshold integrated state potential
K(z)=(1/q)sum_L H_L(z) has every legal rank-edge drift bounded in absolute
value by

    |K(z_next)-K(z)| <= (log M+1) Harmonic_(q-1)/q.         (TI6)

Unlike an exact future-cost oracle, this potential is an explicit finite
formula in current sliding loads. TI6 is available when building a real
rank-edge dual; it does not alone identify ordinary successful moves.

## Why the joint bank is necessary

The all-length bank covers the previously found high-temperature source
whose single-site entropy drop is small, but it deliberately downweights
the very shortest lengths by 1/q. It cannot pay every sparse successful
move alone, even with the necessary restriction g>=q.

An exact example is q>=8, raw cyclic chips of mass q

    z=(1,0,0,3,1,...,1),
    a=(0,1,2,0,...,0),
    X_r=r-q a_r+3,       X(i+q)=X(i)+q,
    g=2q-1.                                                (TI7)

X is a genuine zero-charge q-periodic affine bijection retaining q+1.
The only smaller successful endpoint per period is site2. Its predecessor
at 2-g has value6-2q, while X(2)=5-2q: its rank span is exactly1. Their
swap is the complete g-pass. All other g-comparisons are ordered, and
2g,3g are held. The q-period output changes the window values at residues
2 and3 by +1,-1, respectively.

Across all q integer thresholds, precisely the threshold u=6 mod q
changes its actual binary chip vector. It changes locally from

    (1,0,0,4,1,...) to (1,0,1,2,2,1,...).

Its single-site entropy drop is exactly4log2. Hence for one period

    W=1,   Delta B/q=4log2/q^2.                            (TI8)

For 3<=L<=q-3 the exact sliding entropy drop before dividing by L is

    d_L=phi(L-2)-phi(L-1)-phi(L+2)+phi(L+3),
    phi(x)=xlogx.

It is positive and <=4/(L-2), by integrating phi''(x)=1/x over the two
unit intervals separated by4. The finitely many endpoint lengths have
bounded contributions. Consequently sum_L d_L/L=Theta(1), and

    Delta A/q=Theta(q^-3),
    (W/q)^2/(Delta A/q)=Theta(q).                          (TI9)

This example establishes the precise role of the unaveraged B component:
B pays the sparse short-rank-span correction while A supplies large-window
credit. It does not reject the joint route. The bank B+A still has the
required O(Nlogq) initial capacity.

## Active positive fee target and its wholeword consequence

The next proposed all-input estimate, restricted to matching passes with
g>=q, is

    W_g(X)^2/N <= C Delta_g(B+A+Psi)(X),                    (TI10)

where Psi is the simultaneous length-q rank-window occupancy entropy.
For q-periodic shadows Psi vanishes and TI10 reduces to B+A. It remains
unproved. In particular the numeric tests below are not a proof of TI10.
The g>=q condition is material: q=N makes q,q+1 vacuous but then every
legal ordinary gap is below q, so arbitrary dense macroband schedules
cannot be substituted into this target.

If TI10 holds, telescoping the ONE actual word gives

    sum_t (W_t/N)^2 <= C' log(q+1).

For a smooth paid prefix with O(log^2 q) matching passes, Cauchy yields
W_prefix=O(N log^(3/2) q). If the same prefix genuinely lowers conductor
to q^a for fixed a<sqrt2, the existing paid-compression bootstrap applies.
These implications explain why the fee target is being pursued; neither
TI10 nor the resulting global improvement is claimed here.

UPDATE: another agent subsequently constructed an explicit q-periodic
rankspan-one motif with W/q=1/4 and Delta(B+A)/q tending to zero. Thus
TI10, as displayed, is FALSE even under g>=q. Its conditional consequence
is retained only to identify the abandoned intermediate bridge, not as
an active conjecture. The explicit source is in the companion
scratch-route-global-word-continuation-joint-stress.py. A new wholeword
or multiple-anchor budget is necessary. The O(N) bank theorem TI1--6
remains valid and available as one component of such a construction.

The current analytic approach is to split the actual chip diffusion into
near permutation transport and its strict convexity loss. B controls the
latter; A should charge the large spatial rearrangement in the former.
The matching must be coupled through the true rank path, retaining shared
occupancy, rather than optimizing a different permutation at every rank.

## New exact-input calibrations, with their limits

New source files use only literal matching passes on genuine periodic
integer bijections. The rank-residue permutation is sampled subject to
all true q+1 inequalities, rather than frozen to the special sigma_r=r
subclass. They do not call registered verifiers.

* multiscale.py: exact integer profile-square detection on q3..32;
  positive L1-invisible moves do occur, while all tested all-length
  profiles detect them. This is not an all-size detection theorem.
* integrated.py: sampled single-pass A ratios, including concentrated and
  half0half2 sources. TI7 gives a rigorous asymptotic failure for A alone.
* joint.py: q16,32,64,128, approximately600 positive matching passes;
  largest sampled (W/q)^2/[Delta(B+A)/q] was respectively4.24,4.46,7.34,6.86.
  These are finite calibrations only.

The sparse family TI7 has exact period action1 at every q; all its
identities above are elementary formulas, independent of growth fitting.
No file is a stopping certificate. The next work is the true coupled
ordinary fee estimate and its use across the whole smooth prefix.
