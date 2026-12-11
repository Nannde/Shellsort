# Balanced counts and full cells can coexist with a polynomial move lower

2026-10-14. Root independent continuation. This is an explicit BAD fixed
word family inside section347's balanced cell architecture. It demonstrates
that necessary inventory control and count balancing do not imply an
actual all-input upper. It is NOT the frozen fixed-seed candidate and does
not rule out other sample choices, nonmonotone words or all Shellsort words.
No Lean verification or priority claim.

For N=2^H, H>=64, use exactly the balanced parameters K largest positive
integer with K2^K<=H, R=ceil(H/K). Set

    a=floor(H/4), d=2^a.

Keep the same descending dyadic/minus-one backbone, sampled bands j=0
mod K and ONE integer per cell. In a cell [lo,hi), choose the smallest
multiple of d at least lo if it is below hi; otherwise choose lo. This
gap word is determined before seeing the input. The separate constructor
scratch-root-aligned-balanced-burst-candidate.py implements it for every N.

It satisfies the all-cell-choice conclusions of section347:

    P=Theta((H/log H)^2), B_N=Theta(N(H/log H)^2),
    d' |C_(d')|<=2P for every eligible power-of-two d'.

Here C denotes the OLD physically clean inventory. The new C* counts
actual residue-silent old connectors and gives a different conclusion.

## A long range of actual anchors remains untouched by every sample

Put

    m_max=N/(8d)=2^(H-a-3),
    c=ceil(log2(2R)), m_min=2^(a+c).

Every dyadic m in [m_min,m_max] belongs to C*_d. Indeed any older sampled
gap g>m-1 lies in a dyadic sampled band [M/2,M), necessarily M>=2m.
Its cell length is at least floor(M/(2R))>=2d, because m>=2Rd.
Thus its cell contains a multiple of d, and the constructor chooses one.
Every old EXTRA is divisible by d and hence has r_d(g)=0. Backbone gaps
are handled exactly by the original-ramp proof, not counted as EXTRA.

The number of these anchors is

    J=H-2a-c-2>=H/4.

For clarity, H>=64 gives K>=4 and R<=H/4+1, hence 2R<=H. With
u=ceil(log2 H)>=6, c<=u<=H/8: the inequality u<=2^(u-1)/8 holds for
u>=7, while H64 is checked directly. Therefore J>=H/2-H/8-2>=H/4.
These are analytic integer bounds, not a profile fit.

Apply the residue-aware theorem to this ONE original finite source:

    max_x W_Q(x)>=NdJ/8>=N^(5/4) H/64,
    max_x C_Q(x)>=max_x W_Q(x).

The last constant uses d>=N^(1/4)/2. For H>=64,
P<=2H+R^2+1<=H^2, so the actual scan sum B_N<=NH^2, and

    max_x W_Q(x)/B_N>=N^(1/4)/(64H) -> infinity.

This is a genuine all-scale same-input full-word lower, including every
sample and all finite boundary passes. Each selected stage is costly on
the recursively chosen initial ramp; all sampled passes before the last
selected fold are truly inert on its ACTUAL periodic poststate. Central
numerical pairs transfer to the finite execution; boundary action cannot
invalidate the lower and may increase it. Source constraints are not
asserted on a separately initialized array for each stage.

## What the failure tells us about the next proof

The cell layout and balanced spacing alone admit schedules with a polynomial
factor above their scans, even while EVERY old clean inventory meets its
uniform necessary bound. An internal upper must therefore use numerical
residues (or stronger actual transport information) of the chosen gaps.
The fixed random seed in the other balanced constructor is not itself
such a theorem. Its word has not been excluded by this aligned family.

The final all-legal-word optimum remains unresolved. These results add a
stronger necessary inventory and reject a precisely defined family, not
the possibility of other better fixed gap words.
