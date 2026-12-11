# Global cut Hook entropy pays relatively thick actual exchanges once

2026-10-18. All-size ordinary-input positive subfee. It combines the
actual-fee route's fixed sparse physical cuts with the inverse-pressure
Ferrers-hook entropy. No fixed-role or matching hypothesis is needed.
The remaining high-depth thin exchanges are not declared paid.

Fix a physical cut p in one finite permutation of ranks0,...,N-1.
Let I_p consist of every inverted prefix/suffix pair

    (i,j), i<=p<j, x_i>x_j.

Write d_v(p;x) for its degree at physical vertex v and define

    Phi_p(x)=sum_(v=0)^(N-1) log(1+d_v(p;x)).       (GH1)

An actual exchange wholly inside one side only permutes the numerical
keys on that side. This permutes its vertices' degree list and preserves
each opposite-side degree. Hence Phi_p is EXACTLY unchanged. For a true
crossing exchange A=x_i>B=x_j, every prefix value except A and every
suffix value except B stays fixed. The prefix endpoint decreases and
the suffix endpoint increases, so its physical cross-inversion graph
only loses the genuine row/column hook described in ferrers-hook-deletion.md.
Thus Phi_p is nonincreasing over the ENTIRE ordinary exchange history,
including arbitrary changes of gaps, roles, strides, and checkpoints.

This also has a numerical form: in increasing rank order write whether
the current key lies in the prefix or suffix. A crossing exchange
removes a rim hook from this one binary-boundary Ferrers shape, while
an internal exchange leaves the shape unchanged. Physical cross edges
can reappear after internal permutations; their degree ENTROPY cannot
increase. The proof does not incorrectly assert global monotonicity of
the physical edge set.

## A true lower drop at every crossing

At a crossing A>B, put delta=A-B. Let r be the number of removed edges
at its prefix endpoint and ell the number at its suffix endpoint.
Their union has delta edges, so r+ell-1=delta. Let c,d be the endpoint
degrees AFTER the actual crossing. Other vertices only lose degrees,
and therefore

    Phi_p(before)-Phi_p(after)
      >= log(1+r/(c+1))+log(1+ell/(d+1))
      >= log(1+(delta+1)/(c+d+2)).                  (GH2)

The second inequality follows because one of r/(c+1),ell/(d+1) is at
least their weighted mean (r+ell)/(c+d+2). No upper bound on delta or
independence of the background swaps is used.

## Cofinite localization and one sparse-cut payment

Start at ONE actual checkpoint retaining every physical lag h>=C,
with C>=2. The ordinary finite cofinite-barrier argument gives

    |position(A)-A|<=C-1

at this initial checkpoint. This localization is used ONLY to bound the
initial potential. Individual insertion exchanges need not retain the
old gap orders, and no such intermediate assertion is required: GH1 is
monotone under every actual inversion exchange regardless of which old
orders its intermediate state holds. In fact the resulting subfee
remains true for any later sequence of ordinary inversion exchanges.

If (i,j) is any cross inversion at this initial checkpoint, then

    p-C+2 <= B < A <= p+C-1.

Every nonzero degree vertex consequently carries one of at most2C-2
numeric keys. Its degree is at most2C-3, giving the safe initial bound

    Phi_p(initial)<=(2C-2) log(2C-1).              (GH3)

Fix G>=1 and use only grid cuts p=tG-1 inside0,...,N-2. Assign each
actual exchange of physical length at least G to its FIRST crossed
grid cut, exactly once throughout the subsequent history. For a fixed
epsilon>0 call such an assigned event relatively thick when its actual
post-degrees at that assigned cut obey

    delta+1 >= epsilon*(c+d+2).                    (GH4)

GH2 pays at least log(1+epsilon) at its one assigned cut. Sum GH1 over
the fewer than N/G selected cuts and telescope it ONCE. All unassigned
crossings only provide additional nonnegative potential decrease.
Then the number of GH4 events in the whole subsequent execution is

    <= (2C-2) log(2C-1) floor((N-1)/G)
                         / log(1+epsilon)
    <= 2(C/G) N log(2C-1)/log(1+epsilon).          (GH5)

This is an actual all-input unweighted fee for the stated mixed-span
subclass, independent of the number of later passes or nodes. It can
be restricted to any desired later subset without restarting the
potential. The cut post-degrees in GH4 are global prefix/suffix degrees,
not fixed-role bank degrees. At THIS actual crossing they agree exactly
with the GD pre-exchange same-key depths:

    c = #{old suffix keys < B} = GD c_B(p),
    d = #{old prefix keys > A} = GD h_A(p).

Replacing A by B in the prefix and B by A in the suffix changes neither
of these two strict sets. Thus the SC and GH accounts use the same
event depths, with different actual payments.

At a true two-bank node C/G is bounded; at a true radix node it is a
pure arity coefficient. GH5 therefore gives an ambient linear times
logarithm payment for thick hooks alongside the actual-fee SC shallow
payment. The overlap between those two paid classes causes no problem:
one may assign an event to either applicable account. What remains
unpaid consists of events that are deep in the SC sense and thin in
the GH4 sense. The current note does not sum a new log-price at every
valuation and does not prove the required wholeword improvement.
