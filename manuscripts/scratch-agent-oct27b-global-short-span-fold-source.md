# A genuine two-order entry with many short-rank-span fold inversions

2026-10-27. This exact whole-input family refutes the proposed generic
perpass self-bound W_g<=C n+c DeltaQ/H^2 on Fix(H,H+1), even when
g is in [H,2H). It uses one common ordinary input with all g-runners;
there is no independent maximization or isolated-runner summation.
It does not lower-bound arbitrary schedules or the later OP/SF row.

## SS1. The actual affine integer input

Choose integers k>=3,s>=2, and put

    H=k s-1,      g=H+s=(k+1)s-1.

For every physical i=qH+r, 0<=r<H, define

    X_i=qH-k r+mu,                                  (SS1)

where the common integer translation mu is arbitrary for the finite
construction. Since gcd(k,H)=1, the residues -kr modulo H are distinct;
the finite X_i are distinct integers. Rank standardize ONCE to obtain
the actual ordinary permutation x of length n.

The H-order holds because X_(i+H)-X_i=H>0. For H+1, if r<H-1 its
increment is H-k>0; at wrap it is 2H+k(H-1)>0. Thus the SAME actual
ordinary x belongs to Fix(H,H+1). Both entry passes are inert, so it
is a valid actual entry and can be supplied by literally executing them.

For the periodic zero-mean displacement interpretation, one can take
mu=(k+1)(H-1)/2 whenever this is integral. In the main specialization
s=k+1, H=k^2+k-1 is odd, so this mu is always integral. No periodic
limit is needed for the finite fee argument below.

## SS2. Every actual entry g-inversion and its small raw rank span

Consider physical distance a g, a>=1. Put
t=floor((r+a s)/H). Direct substitution in SS1 gives

    X_(i+a g)-X_i=-a+(k+1)H t.                       (SS2)

If t=0, this is -a, so it is an inversion with raw numeric span a.
This is possible exactly for

    1<=a<=k-1,      0<=r<H-a s.                       (SS3)

If t>=1, then a<H(t+1)/s<=(k+1)Ht, so SS2 is nonnegative. Thus SS3
is the COMPLETE inversion list, including all g-runners simultaneously.
There are no additional long-wrap inversions.

For one full period of possible left starts, its exact quantities are

    Wper=sum_(a=1)^(k-1)(H-a s)
        =(k-1)(k s/2-1),
    Dper=sum_(a=1)^(k-1)a(H-a s)
        =k(k-1)[s(k+1)-3]/6.                         (SS4)

Wper counts actual entry g-chain inversions, hence the corresponding
full-pass successful insertion shifts. Dper is their raw numeric span
sum. Standardizing a finite distinct INTEGER set can only decrease a
positive rank difference: at most b-a integers lie between values a<b.
Therefore the ordinary standardized span bill is at most this raw bill.

## SS3. Finite ordinary bounds with every boundary paid

Take n>=2(k-1)g+2H. Every left-start period wholly inside
[0,n-(k-1)g) supplies all its SS3 pairs. There are at least n/(2H)
such periods after harmless rounding (enlarge the displayed n by 2H
if needed); alternatively keep the exact floor below:

    W_g(x)>=floor((n-(k-1)g)/H) Wper.                 (SS5)

The complete ordinary rank-span sum satisfies

    D_g(x)<=ceil(n/H) Dper.                           (SS6)

The usual actual complete-insertion identity is exact:

    DeltaQ=Q(x)-Q(F_gx)=2g D_g(x),                   (SS7)

where Q is the ordinary squared displacement sum. Thus these are
direct bounds on the ACTUAL one-pass fee and its actual same-input
energy drop. No independent runner maximum was added. Comparisons
and scans are the actual full g-pass counts, not a free network price.

Specialize s=k+1. Then H=k^2+k-1, g=k^2+2k,

    Wper=(k-1)^2(k+2)/2=Theta(k^3),
    Dper=k(k-1)[(k+1)^2-3]/6=Theta(k^4).

For the displayed finite n of order k g,

    W_g(x)=Omega(n k),
    DeltaQ/H^2<=O(n g Dper/H^3)=O(n).                (SS8)

Consequently no absolute constants C,c can make

    W_g(x)<=C n+c DeltaQ/H^2                          (SS9)

hold on EVERY ordinary Fix(H,H+1) entry and g in [H,2H). This refutes
the proposed wholeband telescope through that perpass inequality.

The source is exactly the joint obstruction that an isolated runner
would miss: all entry inversions across all g-runners occur inside one
affine residue permutation, and their raw spans a are only O(k), even
though their physical gaps are Theta(H) and W/n is Theta(k).

## SS4. Constructive implication and remaining upper direction

This result does not refute a whole-block bound W_block<=O(n[m+A]),
because that bound includes a genuinely large entry L1 stock A and may
use many later retained orders to prevent repeated short-span traffic.
It also does not refute a bound on later OP/SF rows whose entry holds
all their previous acquired generators. It identifies why the two
supplied initial orders alone do not pay reverse excursions at rate
DeltaQ/H^2. A successful positive proof must use those additional
acquisitions or a genuinely collective block reserve.

Fresh standalone literal reproduction is provided by
`scratch-agent-oct27b-global-short-span-fold-source.py`; 25 actual finite
histories k=3,...,24,28,32,40, 50 real entry passes, 11,623,637 actual
g-inversions/successful moves, 12,429,684 key comparisons, 918,085 scans,
and separately paid original entry TOTAL 3,673,978 all pass. Every
finite entry inversion is checked against SS3, including the absence
of all farther g-runner inversions; the actual squared-displacement
drop exactly matches 2g times the ordinary rank-span sum. At k=40,
H=1639,g=1680,n=273713, actual W/n=17.8942 while
DeltaQ/(nH^2)=0.293091. This finite case validates the implementation;
SS8 proves the asymptotic counterfamily. No old verifier is run.
