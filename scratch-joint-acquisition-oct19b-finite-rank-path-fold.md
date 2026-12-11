# Finite held-rail folding with the actual marked move cost

2026-10-19. Unregistered constructive continuation. The classical
q-core / abacus interpretation is already in root section 522, and
the periodic NUMERICAL-window folding is registered in section 229.
The present finite binary boundary coordinates have a different sign
and weak walls. The marked q=2 specialization below is an explicit
form of the existing common-rank-path method. Root section 273 ALREADY
establishes the actual two-rail fold and paired-edge action; section 481
explicitly reuses it. FW2--3 are a one-edge specialization of that
existing result, not a new two-rail theorem or a new asymptotic estimate.
All prefixes and all actual passes remain paid.

## FW1. Exact finite binary q-held output as a weak alcove lift

Let a finite LOW set be a prefix on every physical q-rail. Write
n_a for its LOW population on rail a, and t_a=a+q*n_a for the first
HIGH site on that rail, allowing an infinite HIGH padding solely to
specify the boundary. Padding changes no occupied LOW output site.
For gcd(q,g)=1 set

    a_j=j*g mod q,   y_j=t_(a_j)-j*g,   P=q*g,  0<=j<q.

The complete binary g-pass has q-held output. Its boundary coordinates
are the unique lift z of the multiset y mod P having the same sum and

    z_0>=z_1>=...>=z_(q-1)>=z_0-P.

Then t'_(a_j)=z_j+j*g and n'_a=(t'_a-a)/q. Equal residues and weak
walls are permitted; the lift is a cyclically cut sorted multiset.

To prove the invariants without assuming a periodic numerical array,
suppose one adjacent cyclic wall is violated. For nonwrap neighbors
a=a_j,b=a_(j+1), the violation is t_b>t_a+g. Replace

    t_a by t_b-g,      t_b by t_a+g.

The difference t_b-t_a-g is a positive multiple of q. This replacement
exchanges LOW/HIGH pairs separated by g between the two physical
q-rails, preserving the LOW count in EVERY g-runner. The two sets of
sites exchanged are disjoint. Both rail prefixes remain prefixes.
In y coordinates this simply swaps two adjacent coordinates. The wrap
wall gives the same swap with opposite translations by P.

Every such legal binary inversion correction reduces finite LOW
moment, so it terminates. All walls holding is exactly g-heldness:
the first HIGH site on a must have a HIGH g-successor on b, or
t_b<=t_a+g. The endpoint is therefore g-held with exactly the original
g-runner LOW counts. Those counts uniquely specify the output of a
complete binary g-pass. This proves the actual endpoint formula, not
a choice of a convenient simultaneous core.

For an explicit lift, sort reps R increasingly in [0,P), and write

    (sum y-sum R)/P = q*c+h,  0<=h<q.

Take the ascending list

    (R_h,...,R_(q-1),R_0+P,...,R_(h-1)+P)+c*P

and reverse it to obtain z. The formula is O(q logq). If a tied residue
straddles the cut, the conserved sum fixes how many copies acquire the
additional P; no choice of numerical key order is involved.

## FW2. Closed triangle wave for the actual two-rail rank path

For a 2-held ordinary input with distinct keys, reveal keys in increasing
numeric order. Let h_r be (# revealed EVEN-rail keys) minus (# revealed
ODD-rail keys), with h_0=0. Each key is one edge of this SAME walk.
For odd g=2d+1 the complete pass sends all thresholds simultaneously to

    h'_r=f_g(h_r),
    f_g(h)=d+1-abs(((h+d) mod (2g))-g).

This is independent of the total revealed population. One direct
derivation removes the common consecutive LOW prefix of length
2*min(e,o). For h=e-o>=0 the residual LOW sites are
0,2,...,2h-2. If h=u*g+s, 0<=s<g, each g-runner has u LOW sites,
with one extra on residues 2k modg, 0<=k<s. Compaction puts all sites
below ug LOW. The residue parity sum is s for s<=d+1 and g+1-s
otherwise, multiplied by (-1)^u, plus the parity imbalance of the ug
prefix. This is precisely f_g. Adding g EVEN LOW sites adds one LOW
to each g-runner, so the compacted set becomes a leading g-site LOW
prefix plus the old set shifted by odd g. Hence f(h+g)=1-f(h), which
extends the same expression to negative h.

The g-held condition is exactly -d<=h_r<=d+1 at every rank cut. Thus
the odd held gaps of a 2-held checkpoint form a single upward tail.
This is actual heldness; it does not assert that two general held gaps
imply their difference or their gcd held.

## FW3. The full ordinary insertion move count, including nonmatching passes

Charge each inversion to its LARGER key in its ORIGINAL input g-runner.
If the newly revealed key lies in the EVEN rail and its post-reveal
height is h, its smaller ODD keys to the physical right in that same
g-runner have indices

    j=i+d+k*g,   k>=0.

Their number is max(0,floor((d+1-h)/g)). If the newly revealed key
lies in the ODD rail, the mirrored count is
max(0,floor((h+d)/g)). Therefore the literal complete insertion pass has

    W_g(x)= sum_(EVEN rank edges) max(0,floor((d+1-h_r)/g))
           +sum_(ODD rank edges) max(0,floor((h_r+d)/g)).

Every initial g-runner inversion is counted exactly once, and insertion
sort makes exactly that many successful shifts. No matching hypothesis
is needed for this formula. It includes full runner sorting rather than
only net key displacement or parity change.

For a genuinely matching pass every key moves at most once. Hence the
same W_g also equals half the number of rank-walk edges whose slope
is reversed by f_g. The full formula above is needed when a key can
cross repeatedly within the pass.

## FW4. Exact marked affine-row formula for growing q

For gcd(q,g)=1, use the same cycle order a_j and set u_j=y_j/q.
These are integers, because a_j-jg is divisible by q. At a rank edge
whose newly revealed key lies in rail a_j, use the POST-reveal vector u.
That key's contribution as the larger endpoint of an initial g-runner
inversion is exactly

    c_j(u)=sum_(k>j) max(0,1+floor((u_k-u_j)/g))
             +sum_(k<j) max(0,floor((u_k-u_j)/g)).

To verify it, the key's physical site is p=t_(a_j)-q. In rail a_k the
positive g-multipliers are m=k-j when k>j and m=k-j+q otherwise,
followed by increments q. Smaller keys in that rail end just before
t_(a_k). Counting p+mg+l*qg<t_(a_k), l>=0, gives exactly the displayed
floor. The k=j term is zero because the q-rail is already sorted.
Summing c_j along the ORIGINAL rank path is therefore the exact full
pass W_g, including every successful shift. This is a closed boundary
coordinate specialization of the registered common-rank-path method;
it does not add independently chosen marked maximizers.

When q and g are both large and close, whereas all rail populations
are at most d, u_j is a bounded perturbation of a decreasing linear
list. Only nearby boundary coordinates can contribute. The helper
orders h*g act on this same boundary arrangement. Bounding the total
marked affine-row service for MANY rough cores remains the actual
joint-acquisition obligation; the endpoint sorting formula alone does
not make a full insertion pass cost O(N log d).

## FW5. Scope and constructive continuation

FW1 is a finite binary realization of an abacus/core operation, not a
replacement for the marked rank path. Section 522 correctly warns that
forgetting the eligible marked rail loses actual fees. FW3 keeps that
rail as the sign of each real rank edge, and keeps the same path through
successive folds. It does not independently maximize thresholds.

The two-rail description alone does not give a sublogarithmic merger
fee. In particular a very small first odd gap can have large full
insertion cost; replacing it by its final parity changes is invalid.
The broad constructive task is a growing-rail, whole-word fold-and-cost
bound with genuinely shared parent acquisition. No final worst-case
MOVE or comparison improvement is claimed here.

Fresh standalone scratch_joint_acquisition_oct19b_binary_alcove_fold.py
checked 1,001 finite binary passes (q2..14, coprime g1..18), 1,200
ordinary two-sorted passes at N8/16/25/48, and 282 general q-held marked
passes (q2..11, coprime g1..15). It compared the full literal insertion
endpoint, ALL two-rail rank-cut heights, and the exact actual W formulas.
The run terminated successfully. It imported no frozen verifier.
