# Local physical Hook entropy eliminates the conductor/scale coefficient

2026-10-18. New positive all-input subfee for a genuine FIXED-ROLE bank,
combining inverse-pressure's Hook with the first-assigned sparse cuts.
No Gray-order assumption is needed for this subclass; no complete radix
window bound is inferred. The unresolved local thin hooks remain real.

Suppose one actual numeric bank has a fixed partition of physical sites
into sources L (their values only decrease) and sinks R (their values
only increase). Every successful exchange is between one source at i
and a sink at j>i. Suppose all actual bank gates have G<=j-i<=KG for
fixed positive integers G,K. The true two-bank banks have this property
with a uniform K; the whole nonmatching radix window need not.

Take grid cuts p=tG-1. Assign each successful exchange to its FIRST
crossed cut. At its assigned cut, i is in [p-G+1,p], while
j is in [p+1,p+KG]. Define actual local physical sets ONCE for this bank:

    L_p = source sites in [p-G+1,p],
    R_p = sink sites in [p+1,p+KG],

truncated to the ordinary array. There are at most G and KG sites.
An assigned successful gate always lies in L_p times R_p. Its numeric
rank labels are the real ordinary keys at these sites, never a fresh
independent source.

Let d_v be each local physical vertex's degree in the LOCAL numeric
inversion graph between L_p and R_p, and put

    Psi_p = sum_(v in L_p union R_p) log(1+d_v).       (LH1)

For ANY actual bank exchange, including one with only one or neither
endpoint in these sets, each local source value can only decrease and
each local sink value only increase. The LOCAL physical inversion graph
therefore only loses edges. Thus Psi_p is nonincreasing over the ENTIRE
actual bank. No boundary-update or external-transport reserve is needed
in this specific fixed-role model. This stronger fact would be false
for arbitrarily restricted local sites in a general ordinary history.

Its initial capacity is at most

    G log(KG+1)+KG log(G+1)
          <= (K+1)G log(KG+1).                      (LH2)

It does NOT contain the global cofinite conductor C_B G. So a constant
physical gate range K gives a constant log-price coefficient even when
the old global cofinite window is wider.

## The correct local thickness variable

For an assigned success with current numeric A>B, let

    delta_loc = 1 + #{OTHER local vertices with rank strictly in (B,A)}.

This is the rank span in the CURRENT induced distinct local key set,
not the ordinary numeric span delta=A-B; delta_loc<=delta. The exchanged
endpoints belong to that set. Let c,d be their local degrees AFTER the
exchange. With r,ell its actual removed local endpoint hook lengths,

    r+ell-1=delta_loc.

All other local degrees decrease or stay fixed, so exactly the real
local Hook argument gives

    Psi_p(before)-Psi_p(after)
      >=log(1+r/(c+1))+log(1+ell/(d+1))
      >=log(1+(delta_loc+1)/(c+d+2)).                (LH3)

Thus the actual assigned gates satisfying

    delta_loc+1 >= epsilon (c+d+2)                 (LH4)

have total count in the entire bank at most

    (K+1)n log(KG+1)/log(1+epsilon).                (LH5)

This follows by summing the fewer than n/G capacities LH2 and telescoping
ONCE. All other gates, even unassigned-at-this-cut or external ones,
only provide further nonnegative drop. There is no factor equal to the
number of gaps and no cofinite arity coefficient C_B in LH5.

## Local shallow-depth payment shares the same geometry

For a fixed numeric key A, h_A^local=#{local SOURCE slots with key>A}
is nonincreasing because every such slot's value only decreases. If A
leaves a local source and later returns to one, the return replaces a
larger key D>A, decreasing h_A^local. Consequently same-key departures
have distinct descending local depths. At most (K+1)G numeric keys
participate in a particular local induced pair-set AT ONE TIME, but
different keys can enter from outside. Therefore a local shallow bound
must retain those real entering-key events; it cannot simply replace
the global GD active-key set by (K+1)G forever. LH1 monotonicity avoids
this issue for thick hooks, but a new unit shallow bound does not follow
from local capacity alone. This boundary is explicit.

## Scope for the genuine hierarchy

Each true fixed-role bank of the two-bank construction qualifies, with
G=sR and constant K. LH5 is a stronger real paid subclass than applying
the global CDF Hook to a wider checkpoint. A growing-radix last odd bank
also qualifies. Applying LH5 separately to all its valuation stages
requires proving their fixed roles; higher stages in general do not
have them. Even if separately represented, log B fresh copies of the
size capacity would erase the desired gain. The main remaining work is
shared-role/height transport for the full window, and payment for the
actual local thin hooks. Neither is assumed by this lemma.
