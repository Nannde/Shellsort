# The q+1 helix does not itself make a ternary column cheap

2026-10-17. Mutable whole-word calibration and an exact construction.
The positive target remains sum_t (W_t/N)^2=O(log q) for ONE complete
smooth prefix and ONE original ordinary input. Nothing here settles it.

Let q=2H, choose 1<=A<H, and define one actual q-periodic affine source by

    a_r=0                         (0<=r<H),
    a_(H+r)=min(r+1,A)            (0<=r<H),
    X(r+qk)=r-q a_r+qk.

The up-step condition a_r-a_(r-1)<=1, including the cyclic count twist,
proves q+1-order directly; q-order is automatic. Thus this is not an
unlinked collection of independently chosen Fix(2) chains. It has the
genuine cross-H-chain diagonal order, including the wrap condition.

In each H-runner compare its two q-residue levels. For r<A-1 its normalized
contrast is 2(r+1)-1; for all H-A+1 remaining runner pairs it is the SAME

    d=2A-1.

Execute the isolated top column g_b=H*3^b, b=B,...,1. Its real 2g_b parent
is a multiple of q and hence held at entry; its 3g_b parent is the preceding
column pass (or is initially vacuous/held when the initial gap is sufficiently
large). Every pass is therefore the actual matching insertion pass. On one
runner pair, if |d|>3^b the pass swaps it and changes its contrast by

    d' = 2*3^b-d       if d>3^b,
    d' =-2*3^b-d       if d<-3^b.

Pick an odd d nearest (3/2)*3^B. The plateau pairs then swap at every one
of B consecutive ternary levels, up to the final constant-size rounding.
For A=q^theta with fixed 0<theta<1, choose B proportional to log q and
A=(d+1)/2. The plateau occupies a fraction 1-o(1) of all H chains. Therefore
this legally coupled, q+1-sorted isolated column has

    sum_b W_b/N = Omega(log q),
    sum_b (W_b/N)^2 = Omega(log q).

The affine-to-finite ordinary restriction/rank-compression bridge applies
with fixed q, A and word, with endpoint errors bounded independently of N.
Hence q+1 diagonal compatibility by itself cannot prove an O(N) fee or an
O(1) squared-density budget for each isolated column.

This does not contradict the desired whole-prefix O(log q) square budget.
It instead identifies where a proof MUST use the actual interleaving with
other 2-adic columns. They cannot be replaced by independent worst columns.

Literal same-source calibration in the new probe's --column mode:

* q4096,A61,B4: isolated column rho=1.97705, square=.977207;
  full smooth word's top-column rho=.824463, square=.206207;
  full word square=1.49393.
* q65536,A1641,B7: isolated rho=3.43539, square=1.68606;
  full word's top-column rho=1.50925, square=.365848;
  full word square=2.57800.

The complete-word comparison begins from the IDENTICAL source, executes
all preceding descending 2,3-smooth gaps, and then observes its actual
top-column actions. It does not splice individually worst entry states.
The observed decrease in one column is not free: some pressure is paid by
the other columns. A positive proof must bound that common transferred
pressure once, rather than interpreting a locally cheaper column as a
whole-word saving.
