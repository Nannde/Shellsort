# Conditional merge prices on one global rank path

2026-10-10. Independent interface note; shared manuscript unchanged.
The ordinary divisor-halving merge mechanism is already present in
Report 76. The point here is an exact global-cut lift that preserves
component clocks and can coexist with the reward-deficiency factors.
No new divisor-family lower or generic telescoping theorem is claimed.

## Exact one-level price

Let \(h=2g\), and let \(y=F_hx\). A physical \(g\)-chain is the alternating
merge of the sorted physical \(h\)-chains with residues \(c\) and \(c+g\).
Write their fixed token-rank sets as \(A_c,B_c\). These rank sets do not
change during the \(h\)-pass.

For their union in increasing rank order, let \(A_t,B_t\) count the
first \(t\) ranks in the two children. The first child occupies the even
positions of the local physical chain, so its reference count is
\(\lceil t/2\rceil\). The exact next-pass price is

\[
 \kappa_g(y)=\sum_{c=0}^{g-1}
       \sum_{t=0}^{|A_c|+|B_c|-1}|A_t-\lceil t/2\rceil|
 =\frac12\sum_c\sum_t|A_t-B_t-(t\bmod2)|.
 \tag{M1}
\]

For proof, if an A-token of local A-index \(i\) has \(z_i\) lower B-ranks,
its cross-inversion count is \(|z_i-i|\). Summing gives the merge distance.
The lattice path of the rank-label word compared with the alternating
physical word has that same area; each local threshold contributes the
displayed discrepancy. Equivalently, after sorting the local chain, its
footrule is twice these cross inversions. Endpoints \(t=0,N\) have zero
discrepancy, so either prearrival or postarrival convention gives (M1).
The child lengths may differ by one; the alternating-chain convention
ensures the first child has the extra token.

## Global-cut lift with component clocks

At global rank cut \(\tau\), let \(n_c(\tau)\) be the number of ranks below
\(\tau\) in old \(h\)-residue \(c\), and set
\[
 m_c(\tau)=n_c(\tau)+n_{c+g}(\tau).
\]
For the next global rank token \(v_\tau\), use the active-pair indicator
\(\chi_c(v_\tau)\), equal to 1 iff this token belongs to
\(A_c\cup B_c\). Then (M1) becomes
\[
 \boxed{\kappa_g(F_hx)=\frac12
 \sum_{\tau=0}^{D-1}\sum_{c=0}^{g-1}\chi_c(v_\tau)
 |n_c(\tau)-n_{c+g}(\tau)-(m_c(\tau)\bmod2)|.}
 \tag{M2}
\]

Each union arrival advances its local clock by one; ranks from other
components do not advance that clock and pay zero. Removing the
\(\chi_c\) indicator and integrating over all global cuts changes the
price by inserting foreign-rank holding times and is not an exact identity.

Thus the old paired-list deficiency and the new merge price can be put
on one global rank-revelation path. The old deficit controls its actual
cut factors \(n_c(\tau)\); the new price has an additional token-component
arrival factor \(\chi_c(v_\tau)\). Marginals of old heights alone do not
determine this conditional occupation law.

## Arbitrarily many divisor-halving levels

For a dyadic tail \(h,h/2,\ldots,h/2^L\), nodes at level \(\ell\) are
unions of old \(h\)-residue components congruent modulo \(h/2^\ell\).
Each parent merges two sorted children with alternating physical positions.
Their token-rank sets are invariant before the merge; membership in each
node is determined already before the first \(h\)-pass.

Define child low counts \(N_{u,0}(\tau),N_{u,1}(\tau)\), parent count
\(M_u=N_{u,0}+N_{u,1}\), and arrival indicator \(\chi_u(v_\tau)\).
The whole continuation has the exact ledger
\[
 \sum_{\ell=1}^L\kappa_{h/2^\ell}
 =\frac12\sum_{\tau=0}^{D-1}\sum_{\ell=1}^L
   \sum_{u\ {\rm at\ level}\ \ell}\chi_u(v_\tau)
 |N_{u,0}(\tau)-N_{u,1}(\tau)-(M_u(\tau)\bmod2)|.
 \tag{M3}
\]

This is a factor interface retaining fixed token partitions and actual
new routing through node clocks. It is not a potential decrease along
physical swaps, nor does it pay the initial \(h\)-pass. Richer history can
be imposed on the common rank path without altering these identities.

## Exact conditional baseline transfer

Fix a compatible current-token history \(P\) and its physical token
placement before the \(h\)-pass. Let \(w\) be the word of old physical
\(h\)-residue labels read in global increasing-rank order. It determines
all old residue rank sets and therefore the whole continuation functional
\(T_{\rm tree}(w)\) in (M3), independently of the internal orders within
the old chains.

Let \(R_h^*(w;P)\) maximize the \(h\)-pass reward over assignments compatible
with \(P\) that have allocation word \(w\). Only allocation words realizable
by a global extension of \(P\) are allowed. Then the joint oracle has the
exact factorization
\[
 \max_{x\ {\rm compatible\ with}\ P}
      [\kappa_h(x)+T_{\rm tree}(x)]
 =\max_{w\ {\rm realizable}}
      [R_h^*(w;P)+T_{\rm tree}(w)].
 \tag{M4}
\]
For any valid common reward ceiling \(R_0\), define
\(d_h(w;P)=R_0-R_h^*(w;P)\). The equivalent baseline form is
\[
 R_0+\max_{w\ {\rm realizable}}
                  [T_{\rm tree}(w)-d_h(w;P)].
 \tag{M5}
\]

Thus the old deficiency is transferred conditionally on the same rank
allocation that prices all new merges. Replacing (M4) by
\(\max_wR_h^*(w;P)+\max_wT_{\rm tree}(w)\) discards this coupling.
Neither (M4) nor (M5) claims an efficient oracle or a small value: their
role is the exact source interface that a max-plus or factor certificate
must retain. Complementary graph constraints can restrict its global-cut
factors through the shared old reward budget.

The fixed-rank-set property applies to consecutive divisor halvings.
An intervening nondivisor pass can change membership of these physical
residue components and requires an actual routing update; (M3) cannot
be replayed with the stale component labels.

## A concrete missing-source example

For \(D=4k\), use the three-layer word \((2k,2,1)\) and assign the known
lists at \(2a\) and \(2a+1\) the ranks
\[
\begin{aligned}
 x_{2a}&=4k-2-2a,&x_{2a+2k}&=4k-1-2a,\\
 x_{2a+1}&=2k-2-2a,&x_{2a+1+2k}&=2k-1-2a.
\end{aligned}
\]
The first pass is a no-op. The gap-2 pass reverses whole known-list
blocks within each parity and attains every local pair maximum:
\[
 R=3k(k-1)=R_0,\qquad d=0.
\]
Its output is
\[
              (2k,0,2k+1,1,\ldots,4k-1,2k-1).
\]
Final gap 1 has exactly \(k(2k+1)\) moves. For \(k=2\), this is the orbit
\[
 (6,2,4,0,7,3,5,1)
 \xrightarrow[\ 0\ ]{4}
 (6,2,4,0,7,3,5,1)
 \xrightarrow[\ 6\ ]{2}
 (4,0,5,1,6,2,7,3)
 \xrightarrow[\ 10\ ]{1}
 (0,1,2,3,4,5,6,7).
\]

The old pair deficits only counted pairs inside each old target chain.
The next price consists of pairs between the two old chain rank sets.
It is an exposed cross-component source, not regeneration of the same
old pair inventory. This example does not satisfy complementary
nondivisor graph constraints; it does not contradict their joint
reward/height budget. It rules out a deficit-only transfer with no
rank-allocation or arrival factors.
