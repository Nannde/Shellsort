# One global Gray residue sweep, with actual fundamental acquisition

2026-10-17. New mutable fixed-word construction. This note keeps a
promising shared-column route separate from the half-conductor Gray
word. It proves legality and one safe closure property. Neither its
strong observed conductor compression nor its small observed actual
fee has yet been established uniformly.

Retain q and let w_r be the current q-Apery minima. For nonzero residue
r set

    L_r=max(ceil(w_(2r)/2),ceil(w_(3r)/3),r),
    g_r=r+q*max(0,ceil((L_r-r)/q)).

If g_r<w_r, it is the least current fundamental gap of residue r.
Otherwise that residue is skipped. Traverse the FULL q-residue list in
reflected-Gray order, once; at each residue recompute g_r from the
actually acquired semigroup and execute its full insertion pass. Its
2g_r,3g_r orders are genuinely held at this checkpoint. The exact
update is w'_s=min(w_s,g_r+w_(s-r)). Thus the construction is independent
of the ordinary sorting input and genuinely pays every new order.

An optional conductor stopping condition is checked from max w-q+1.
It is not inferred from a favorable test input. The code is
`scratch-route-global-word-continuation-residue-sweep.py`; the cyclic
priority version in `...-residue-acquire.py` permits further rounds if
an optional target has not yet been met.

## A guaranteed, deliberately weak closure property

For ANY traversal order, one full residue sweep reduces an entry
conductor c0 to at most ceil(c0/2). To see this, every entry hole
h>=ceil(c0/2) is fundamental at entry, because2h,3h>=c0. At the time
its residue is visited, either h is already held, or it remains
fundamental. In the latter case the chosen least representative g_r
is at most h; since h-g_r is a nonnegative multiple of held q, that
pass acquires h as well. Every such h is therefore held at sweep exit.

This does not prove the substantially stronger observed c_exit<q from
entry<q,q+1>. It also does not make the q-1 possible passes cheap:
the elementary guaranteed moves bound is only N(q-1)/2. Comparisons
and scans remain separately paid.

## Why the global order is being retained

At q16,...,2048, the cyclic-priority constructor reached its target
c<=q^1.35 within its FIRST residue traversal. It therefore does not
restart a new Gray search at every conductor band. The target prefix's
pass counts atq128,256,512,1024,2048 were34,56,95,144,254; scans can be
large. Actual canonical q-periodic same-word move densities were
4.03125,4.78125,6.96094,6.12109,7.08984. Sparse/fractal sources and
nonidentity legal residue-rank orders have been included in the
calibration module. These do not certify an all-input upper.

A full (unstopped) sweep atq8,16,32,64,128,256,512,1024,2048 had exit
conductors5,15,21,53,100,197,388,804,1588. The observed bound c<q also
survived several generalized helix entries<d,bd+1> withb2,4,8. The
stronger observed c<bd statement is still open. Root has now proved the
sufficient uniform c(d,R)<=Rlog2d postcondition in
`scratch-root-single-residue-sweep-conductor.md`. Thus the small-conductor
obligation for this construction is closed; its moves budget is not.
Under the even physical child reduction(d,b)->(d/2,2b), an inductive
c_child<=bd only supplies even gaps>=2bd. Odd gaps>=bd+1 become
fundamental, but even holes betweenbd and2bd are not covered by that
argument. This gap cannot be removed by declaring those even gaps held.

The intended positive mechanism is one common reflected residue tree
across all gap heights, coupled to the actual helix-child entropy or
directed rank-hook budget. The older per-column merger shortcut is
unavailable: registered481 proves a growing binary-merger move lower.
The global traversal must earn any benefit by sharing the real histories
of different columns, rather than assigning each column a free merge.
