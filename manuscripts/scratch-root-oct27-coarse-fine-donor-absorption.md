# One coarse inversion pays at most one fine certified birth

2026-10-27, solo continuation of the paid quadratic packet core. Unregistered,
not Lean verified. This joins the coarse successful exchanges to PC7's
signed fine transport on ONE original history. It does not prove that the
resulting common cost is small for an optimal schedule.

## DA1. The exact disappearance of coarse inversions

Use the original coarse array z, its full fixed gap word Q, and the same
coarse wires and within-packet partial orders as PC1--7. A real coarse
success exchanges colors a>b at sites i<j. Count sites strictly between:

    m_e=#{i<k<j:b<z_k<a},
    t_e=#{i<k<j:z_k=a or z_k=b}.

For ordinary strict inversions of the COARSE array, allowing repeated
colors, the exact drop is

    drop Inv_coarse = 1 + 2m_e + t_e.                 DA1

The own inversion disappears. A strict intermediate color deletes two;
a color equal to either endpoint deletes one. An outside color transfers
an inversion or leaves its count unchanged. Sites outside[i,j] have net
zero effect. This is a literal microexchange formula and therefore also
sums over complete nonmatching insertion passes.

## DA2. Fine transport uses only the same-color donors

Let j_e be the signed change of the TWO affected within-packet banks B
caused by this external coarse exchange. Only a same-color packet wire
strictly inside[i,j] can change its relative physical order with a moving
endpoint. For each such wire its contribution to j_e is in{-1,0,1}:

* +1 if a certified relation becomes physically inverted;
* -1 if a certified inversion becomes ordered;
* 0 if that pair is not certified.

Hence, for every actual event, without taking absolute values,

    j_e <= t_e,
    r_e := 2m_e+t_e-j_e >=0.                        DA2

There is an explicit one-to-one local funding for the +1 case. If the
large endpoint of color a moves right past an a-colored wire c, and the
certificate says endpoint<c, the new certified fine inversion is at(k,j).
The old coarse inversion at the SAME physical pair(k,j), between c and
the b endpoint, has just disappeared. It is its donor. For the b endpoint
moving left, the analogous donor is the old pair(i,k). Different +1
contributions use different physical donor pairs; the two packets cannot
share a donor. Negative contributions are retained as additional rebate.

Thus each same-color donor contributes0,1,or2 to t_e-j_e:0 when its unit
funds a new certified fine inversion,1 when there is no certified pair,
and2 when an old certified fine inversion also disappears. This is not
a charge of one unit per coarse MOVE: a coarse move can delete many
inversion pairs. It is a charge of at most one unit per actual donor.

## DA3. A single global certificate explains the cancellation

Form one global strict partial order Pglob on current physical coarse
wires. Include every cross-color order: a wire of smaller coarse color
is below every wire of a larger color. Within each color include exactly
the current PC-certified partial order. This union is transitive: color
order is total between packets, and a path leaving a color cannot return
to it through increasing colors.

Its physically inverted relation bank is precisely

    Bglob = Inv_coarse + sum_packets B_packet.

At the original input all packet orders are empty, so Bglob starts at
Inv_coarse(z). Every coarse success is a FORCED comparator of Pglob;
its global bank drop is1+r_e. Every fine certified forced success is
another forced comparator; its drop is1 plus its PC7 rebate. An unresolved
within-packet comparator uses the PC min/max order update and has the
nonnegative bank loss already counted by L. This proves that the local
donor bookkeeping is one global order-certificate calculation; it does
not add independently optimized coarse and fine histories.

## DA4. Exact full-word common fee, with only nonnegative rebates

Let W_0 be real coarse moves, F_W the paid forced fine moves, L the total
bank loss at unresolved fine gates, R the excess drop at forced fine gates,
and D=sum_coarse_events r_e. Let z_end and B_end denote the actual terminal
coarse array and the sum of terminal packet banks. Then

    G_W := W_0+F_W
       = Inv_coarse(z)-Inv_coarse(z_end)-B_end-D-L-R.      DA4

All subtracted quantities are nonnegative. This identity holds for
incomplete prefixes as well; their terminal terms must not be dropped
as though the arrays were already sorted. For complete sorting words,
the two terminal terms are zero.

This absorbs PC7's external signed flux into the same coarse inversion
drop which generated it. In particular there is no width multiplier on
a coarse move, no positive-part overcount of signed flux, and no separate
initial inventory granted to the fine banks.

Every ordinary input x refining z still has

    W_Q(x)=G_W(Q,z)+U_W(x),
    0<=U_W<=E=sum_packets binom(packet_size,2).

For actual comparisons let R_forced_root count the coarse and certified
fine successes at insertion runner roots. Then exactly

    G_C = G_W + S(Q)-R_forced_root,
    C_Q(x)=G_C(Q,z)+U_C(x),  0<=U_C<=E.              DA4c

The root term is evaluated on the SAME history. Actual scans S(Q) are
unchanged. The more precise core-dependent bounds from PC3 remain valid.

## DA5. What a productive construction must now prove

For a proposed legal all-N word Q_N and target A(N), a sufficient
same-input move bound is

    D(Q,z)+L(Q,z)+R(Q,z) >= Inv_coarse(z)-A(N)
    for EVERY original coarse arrangement z,                 DA5

using the actual entire execution. It gives W_Q(x)<=A(N)+E.
For comparison or TOTAL targets, keep S(Q) and R_forced_root in the
same expression rather than optimizing those terms on other sources.
When d=o(log N), PC5 makes E=o(Nlog N), retaining the final problem's
unrestricted word quantifiers and leading asymptotic scale.

DA5 is not yet proved for a schedule improving the known optimum bounds.
Its usefulness is that the alleged fine recharge is no longer a second
unrelated cost: it has exact donors and explicitly retained rebates.
The remaining task is a uniform large-rebate theorem or a construction
that guarantees one, together with the required scan bill.

This proof concerns one chosen rank partition. Independently constructed
ledgers for several nested partitions may reuse donors. Summing them
requires a further unique assignment or shared global certificate; no
unpaid all-scale summation is asserted here.

## Reproducibility

The pure analyzer in `scratch_root_oct27_known_order_transport.py` was
extended with literal coarse inversion drops, per-event donor counts and
DA4; its older audit was not overwritten. New driver
`scratch_root_oct27_coarse_fine_absorption.py` checks5232 complete or
incomplete small histories through N6, with21638 actual moves and772
forced fine moves, and three larger actual Gray fibers. All passed.

For the N129,width12 ordinary attainer already saved by the common-rank
optimizer, the same full history gives

    Inv_coarse(z)=3945,
    W_0=245, F_W=19, G_W=264,
    sum 2m_e=1948, sum t_e=1752, sum j_e=190,
    D=1948+1752-190=3510,
    L=166, R=5,
    3945-3510-166-5=264.

Its fine unresolved moves are443, so total moves707. The actual comparison
bill is3589 and scan bill3018. These are one-source exact checks, not
worst-case or asymptotic estimates. New mathematics is unregistered and
not Lean verified; the final goal remains active.

## DA6. Small rebate implies a genuinely sparse permutation rectangle

For a coarse success, return to its ACTUAL distinct fine endpoints A>B
at i<j. Let h_e count fine keys strictly inside both intervals:

    h_e=#{i<k<j:B<x_k<A}.

Among the same-color donors, let p,n,u count respectively positive,
negative and zero certified-bank contributions. Thus t=p+n+u and j=p-n.
A positive contributor is certified numerically OUTSIDE[B,A]; a negative
contributor lies strictly inside. A zero contributor may or may not lie
inside. Strict intermediate coarse colors always lie inside. Therefore

    h_e=m_e+n+u_inside <=m_e+n+u
        <=2m_e+2n+u=r_e.                              DA6

So a coarse event with rebate<K has at most K-1 actual permutation points
inside its position-by-rank rectangle. This is a statement about the real
ordinary source at that time, with all outside history retained.

In particular r_e=0 implies h_e=0. Its ordinary inversion count drops
exactly one, even when A-B>1. Such a transposition is a downward cover in
the strong Bruhat order. It generalizes the adjacent-rank return class
to mixed-rank empty rectangles. The converse is not asserted: an empty
actual rectangle can still have positive certificate rebate from unknown
same-color relations.

The current fresh checks include3538 small-history zero-rebate coarse
events,1150 of them NONUNIT in fine ranks, and verify DA6 for EVERY coarse
event, not just the zero case. Thus this class is not an adjacent-rank-only
specialization. These counts remain finite calibration.

The terminology is classical. Postnikov's *Quantum Bruhat graph and
Schubert polynomials* identifies upward length-one edges with Bruhat
covers: https://math.mit.edu/~apost/papers/bruhat_schubert.pdf . Its
shortest-path switching results are NOT imported as a Shellsort bound:
the quantum graph permits steps other than legal inversion exchanges,
and it does not require globally complete, input-independent gap passes.
Any useful schedule conversion would have to establish and pay those
additional requirements. No such conversion has been proved here.

## Relation to the existing triple-cancellation identity

For a completed word let T_actual be the ordinary sum of the h-values
over ALL actual fine successes, I_fine0 the within-packet initial inversion
count, and U_W the retained uncertain fine successes. Combining DA4 with
the existing exact identity W=Inv(initial)-2T_actual gives

    D+L+R=2T_actual+U_W-I_fine0,
    |D+L+R-2T_actual|<=E.

Thus rearranging the whole-word identity alone is not a new complexity
estimate. The additional usable content is the local, unique donor
allocation and DA6's actual sparse-rectangle condition. Further work
must prove a schedule-dependent packing/large-rebate result, not merely
rewrite this same total identity again. In particular controlling only
zero-rebate events would not pay the positive-but-small rebate classes.
