# Live wholeword marker route: numeric and weighted smooth orders

2026-10-17. Unregistered working log. This is an active construction and
proof search; sampled bounds are never claimed as all-input theorems.
The earlier bank/rounding interfaces are not treated as completion.

The current stronger positive target is a direct marked-rank-edge upper
on the WHOLE paid smooth prefix, for every legal q,q+1 chip state. Such a
pointwise bound would automatically control every actual ordinary rank
path without independent threshold maxima. In particular
m_prefix(a,r)=O(logq) uniformly would pay the whole prefix O(Nlogq).
This has not been proved.

## Actual implementation and source universe

For one legal chip state z of total q+1, form lower counts a_r by
z_r=1+a_(r-1)-a_r, with the genuine wrap correction. The legal next-rank
markers are exactly r with z_r>0. The complete actual underload update is

    e_r=a_r-a_(r-s)-t-1_(r<s),  g=tq+s,
    u_r=(e_r)_+,
    a'_r=a_r-u_r+u_(r+s),
    left=1[e_marker>=0], right=1[e_(marker+s)>0].

All q marked candidates are followed simultaneously through the ONE
actual binary trajectory, retaining only legal initial markers for
reported maxima. The underload equality belongs to ordinary successful
left action; it is not discarded as a zero-flow event.

smooth-directed.py uses the numerical descending smooth prefix with
q<=g<q(q-1), deleting only gaps already held by q,q+1. Each actual parent
2g,3g is already held or was completed earlier. The implementation asserts
that the two directions cannot coexist. The ordinary rank-edge meaning
comes from the existing exact underload theorem.

The weighted alternative degree-directed.py orders the SAME smooth gap
set by degree a+2b, then numerical g, both descending. Both parent degrees
are larger, so the complete matching interpretation is still genuinely
legal. This is a different actual fixed word, not a repricing of the
numeric trajectory. Within a degree the gaps have ratio3/4. A degree3
alternative is included as a second exact executable word.

## Adversarial finite exploration

marker-hill.py mutates actual nonnegative integer chips while preserving
total q+1 and scores the complete marked wholeword action. It accepts
small deteriorations during exploration, but every reported source is
replayed by the same deterministic actual trajectory. It never chooses
gaps according to the source.

Numeric-order two-restart runs found marker fees5,8,9,11,14 at
q64,128,256,512,1024. Later runs at q2048,4096,8192,16384 found14,17,18,21.
Weighted-degree2 runs at q1024,4096,16384 found11,12,14. These finite
findings neither prove O(logq) nor exclude eventual larger growth.

The simple exact source family

    z_r=0 for r<q/2,
    z_r=2 for q/2<=r<q-1,
    z_(q-1)=3

was tested through q=2^20. Numeric-order maximum marker action was44 at
q2^20; a single numeric dyadic band had5 actions there, and6 at q2^19.
Weighted-degree2 gave maximum marker action19 at q2^20; one degree layer
reached4 at q2^19. Thus neither the numeric-band nor degree-layer
'constant at most3' heuristic survives even this simple family.

No statement here is a lower for the unrestricted optimum. These are
specific real histories used to constrain a positive proof of one word.
The direct wholeword O(logq) target remains compatible with these data.

## Exact phase issue exposed by the trajectories

band-hill.py found a true full-prefix q4096 trajectory with same-band
moving events

    L6912,R6561,L6144,R5832,L5184,R4608,L4374.

All four left events have e_marker=0. Therefore strict binary flow cannot
be substituted for ordinary marker cost, even after the genuine old
smooth-prefix acquisition. The source is stored for deterministic replay.
strict-tie.py separately counts e>0 and e=0 actions; both can contribute
logarithmically in sampled growing histories. A proof must cover both.

The direct gradient potential based on cyclic -popcount has wholeword
rank-edge residuals about O(logq) in samples, but most troublesome edges
have gradient -1. Consequently this elementary potential currently adds
no substantial theorem beyond the still unproved maximum marker bound.
It is not presented as a max-plus dual certificate.

## Continuing analytic directions

1. Use the weighted-degree temporal geometry to constrain regeneration
   of marked cumulative-load gradients. MS1--4 give exact left/right
   direction and total CDF displacement g, but reset and stationary terms
   must remain in the ledger.
2. A coalescence account needs all initial HIGH sites, not just the q
   legal frontier markers: most real charged events do not merge two of
   the latter. The already registered ordered first-collision forest is
   the correct exact model. However nonfrontier ghost rank additions can
   violate matching parents, so their fees cannot use the simple U3
   left/right formulas. Infinite ghost mass also cannot receive free
   small-to-large credit; an actual finite span or weighted resource is
   required.
3. Combine one-time numeric L1 periodic rounding with the periodic
   wholeword marker construction. The exact periodic reference is useful
   only if its fee and the shared entrance error are both controlled;
   small entropy alone is insufficient.

The executable routes remain active. No registered file, old verifier,
Lean source, or guide is modified or rerun by these experiments.
