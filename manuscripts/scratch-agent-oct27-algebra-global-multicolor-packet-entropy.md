# Multicolor packet entropy for complete sparse-anchor rows

2026-10-27. Positive extension of FP's whole-fold support proof, rather
than a new entropy inequality. FP is
`scratch-agent-oct27-algebra-global-direct-fold-packet-entropy.md`.
The increment removes its 2g-held premise by using a genuine B-color
entry inversion graph. It applies to the actual nonmatching sparse
anchor row. It does not supply the remaining common coarse-event fee.

2026-10-28 status correction: MP's row theorem and the integrated global
fine-event bound remain valid, but the fixed-unit theta1/4 SC word now
has a proved SAME-input whole-history lower larger than its intended
fee. See `scratch-root-oct28-sparse-cooling-whole-word-boundary.md` and
the lower lane's arbitrary-row-order extension. Its coarse term cannot
be made uniformly small at that false target. MP remains applicable to
other actual multicolor words, including different residue coefficients;
its fine certificate alone does not pay them globally.

## MP1. General actual-row statement

Consider an actual finite row of complete insertion passes g_1,...,g_m.
For every i choose integers d_i>=1 and B_i>=2 such that:

* g_i is divisible by d_i, and g_i/d_i is a unit modulo B_i;
* every EARLIER pass in this row has gap divisible by B_i d_i;
* the actual entry to pass i genuinely holds B_i g_i;
* its named-key ENTRY runner-inversion graph has maximum degree U_i.

The degree bound may use any true retained-order certificate and is
chosen before the original input. Actual prefix acquisition is separate.
The row ledger starts after any prefix/anchor pass that does not meet
the displayed divisibility premise. Actual outside-key motion during
the row is retained; unrelated extra passes cannot be inserted without
checking the same divisibility premise.

For any fixed set I of k original named keys at row entry,

    sum_i W_II(i)/U_i <= (k/2) log_2 k.             (MP1)

Zero-degree passes have no swaps and are omitted from the quotient.
With U=max U_i, this gives W_II<=U k log_2(k)/2. Values for k=0,1 are0.
All W_II are ACTUAL ordinary insertion shifts, not adjacent inverted
edges or binary projected costs.

## MP2. Multicolor component payment

As in FP3, give each I-key its own singleton origin and give outside
keys the empty set. At each whole pass, form connected components of
its actual ENTRY named-key inversion graph. Each entry runner inversion
is swapped once by complete insertion and no other named pair swaps.
Union all entry supports in a component and assign that union to every
key in it as an analytical over-union.

For the current pass, earlier actual motion and earlier support unions
preserve every origin's residue modulo B_i d_i. All positions in one
current component agree modulo d_i. Color them by their quotient modulo
B_i. Same-color positions in a current g_i-runner differ by a positive
multiple of B_i g_i, hence are already ordered. The actual inversion
graph is B_i-partite. Moreover the entry origin unions S_c of different
colors are disjoint. Within-color supports may overlap; no false
disjointness assumption is made there.

Write a_c=|S_c|, S=sum_c a_c, n_c=#(I-keys of color c in this component),
and n=sum n_c. Every I-key's old support is contained in S_c and retains
its own distinct origin, so a_c>=n_c. If n>0, the increase of

    Phi=sum_(key in I) log_2 |support(key)|

is at least

    sum_(n_c>0) n_c log_2(S/a_c)
      >= n H_2((n_c/n)_c)
      >= 2(n-max_c n_c).                           (MP2)

The first entropy inequality is the nonnegativity of relative entropy
between p_c=n_c/n and q_c=a_c/S. The second follows as follows. If
p_max>=1/2, merging all other colors gives binary entropy at least
2(1-p_max). If p_max<=1/2, entropy is at least -log_2(p_max), which is
again at least2(1-p_max). Empty colors cause no division by zero.

Every I/I inversion edge has an endpoint outside the largest I-color,
so its count is at most U_i(n-max n_c). It is therefore at most
(U_i/2) times the ACTUAL analytical Phi increment in this component.
Sum components and divide by U_i. Phi starts at0, never decreases,
and is at most k log_2 k because every support uses the original k
labels. This proves MP1. Arbitrary outside-key participation in the
stated row remains in the real component graph throughout the proof.

## MP3. Paid sparse-anchor application, including partial top digits

Let H=2^h and B=2^t. Suppose the actual old completed table at anchor
R H, R>=2 a power of two, contains R H+2^(jt) for every jt<log_2(RH),
and suppose R<=B. First execute the current H-pass, paying it from its
own legitimate entry bound. Start the origin ledger AFTER this pass.
Now execute g_j=H+d_j, d_j=2^(jt)<H, in descending j.

For a non-top j with B d_j<H, the actual old and current positive
identities give

    B g_j=(R H+B d_j)+(B-R)H,
    (B+1)g_j=(R H+d_j)+(H+B d_j)+(B-R)H.           (MP3)

The current higher gap H+B d_j has already completed. If B d_j>=H,
then B d_j is an H multiple, so B g_j is held directly from H and the
same second identity uses the held H-multiple H+B d_j. This covers a
partial highest digit exactly. The old R H+d_j is a genuinely retained
old-table generator; a radix transition without that generator requires
its own separate proof or paid treatment.

Thus the current entry holds both B g_j and (B+1)g_j. The coefficient
semigroup <B,B+1> has B(B-1)/2 positive holes. An entry key can have
at most one inversion partner in either direction at each missing
runner distance. Therefore the safe degree bound is

    U_j<=B(B-1).                                  (MP4)

All earlier row gaps are divisible by B d_j. Also H/d_j is a positive
power of two, so g_j/d_j=H/d_j+1 is odd and is a unit modulo B, even
for a partial top digit. MP1 therefore applies without requiring 2g_j.
The anchor H itself need not be divisible by B d_top; this is exactly
why it was separately paid before the row ledger began.

## MP4. Actual packet fee and the remaining global term

Partition the ORIGINAL numeric ranks into width-d packets, using any
one offset. MP1 gives W_internal<=U n log_2(d)/2 for that actual row.
Averaging the offset puts a swap of original rank span delta into the
coarse class with probability min(1,delta/d)<=delta/d. Since an actual
g-swap drops Q=sum(position-rank)^2 by2g delta and all row gaps>=H,

    W_row <= (U/2)n log_2 d + Delta Q_row/(2H d),
    TOTAL_row <= U n log_2 d+Delta Q_row/(H d)+2nm.  (MP5)

Here Delta Q_row is the ACTUAL shared decrease of that row, not a fresh
worst-case Q per target. All comparisons/scans are paid by the actual
complete pass list. The H-anchor cost remains separate.

In the SC theta=1/4 production plateau, R<B eventually and B=O(h^(1/4)).
For d=h^A with fixed A>0, the fine term per stage is O(n sqrt(h) log h).
Summed over O(h_0/log h_0) stages this is O(n h_0^(3/2)), below the
intended O(n h_0^2/log^2 h_0) scan scale. This is a genuine paid upper
for the FINE events, with its ordinary original-key quantifier intact.

The remaining term sum_stages Delta Q_row/(H d) is not proved affordable.
Its physical H denominator cannot be discarded, nor may each row be
assigned an incompatible extremizing input. FD's costly tensors have
large actual Q release and are consistent with MP5. The new interface
therefore isolates the unresolved shared coarse bill on the true
nonmatching rows; it does not revive the disproved SC7 per-stage bound
or close the main deterministic worst-case objective.

## MP5. A real odd parent and degree bound for every scale ratio R

The B-color premise itself does not need R<=B. For any R, the already
completed higher current gap gives

    B g_j=(H+B d_j)+(B-1)H,

with the same H-multiple interpretation at the partial top. To obtain
a coprime second parent for an arbitrary old/current ratio R>=2, set

    k=ceil((R-1)/(B-1)),  L=1+kB.

Then gcd(B,L)=1, and the actual positive identity is

    Lg_j=(R H+d_j)+k(H+B d_j)+(L-R-k)H.            (MP6)

The last coefficient equals 1+k(B-1)-R>=0. Its old and current terms
have genuinely completed. Therefore the current entry holds both Bg_j
and Lg_j at EVERY such ratio; no old negative H coefficient is used.

The two-generator coefficient semigroup <B,L> has
(B-1)(L-1)/2 positive holes. Paying at most two inversion directions
per missing distance gives the valid cap

    U<=(B-1)(L-1)=B(B-1)ceil((R-1)/(B-1))
      < B(R+B-2)=O(B(R+B)).                        (MP7)

For R<=B this recovers MP4. For R>B it can be substantially smaller
than a quadratic R bound, while preserving the same true B-color
support proof and MP5 packet/coarse formula. It is an all-size degree
certificate, not a replacement of an actual full pass by a fractional
coefficient operation. The original prefix and all scans remain paid.

## MP6. A smaller explicit hole count from the two actual physical parents

There is a stronger degree certificate than using just the coefficients
B,L. Write a candidate runner distance z=Bq+r with 0<=r<B. The ACTUAL
old parent O=R H+d and current higher parent F=H+B d give

    z(H+d)=r O+q F+[(B-1)q-(R-1)r]H.             (MP8)

Thus every such z with (B-1)q>=(R-1)r is already held. All potentially
missing positive runner distances are contained in the finite list

    z=Bq+r, 1<=r<B,
    0<=q<ceil((R-1)r/(B-1)).

Its cardinality is

    T(B,R)=sum_(r=1..B-1)ceil((R-1)r/(B-1)),
    U<=2T(B,R)=B R-1-gcd(R-1,B-1).                (MP9)

The bound pays both possible inversion directions; it does not assume
the source/sink property that was available under 2g-order. In
particular R=2 gives T=B-1 and U<=2(B-1), rather than B(B-1).
MP8 works at the partial top as well, since F is then an actual held
H-multiple. It uses physical old/current generators with nonnegative
coefficients, rather than treating their signed difference as an order.

Either MP7 or MP9 can be used in MP1--5. Their minimum, or an exact
current-semigroup missing-distance count, is legitimate. None changes
the unresolved common coarse traffic term.

The closed form in MP9 is the classical rational floor-sum identity:
with n=B-1,a=R-1, the n points ar/n have gcd(a,n) integer values, and
pairing r with n-r evaluates their floor sum. For B=2^t,R=2^r it reads
U<=B R-2^gcd(t,r). No new priority claim is made for that floor sum.

## MP7. The existing degree-relative potential also extends to B colors

FP6's alternative potential was

    phi_U(s)=s                    for s<=U,
             U(1+ln(s/U))         for s>=U.

For a common cap U>=1, the same actual multicolor components give

    W_II<=k[phi_U(k)-1].                           (MP10)

Indeed let S=sum a_c=|union| and let n_c count I-keys in color c.
The component's potential increment is at least
sum n_c[phi_U(S)-phi_U(a_c)]. If S<=U this is
sum n_c(S-a_c)>=sum n_c(n-n_c), which covers twice the number of
I/I edges. If S>=U, the derivative is at least U/S everywhere on
(0,S], so the increment is at least

    U[n-sum_c n_c a_c/S]>=U(n-max n_c),

which covers the I/I edges by their degree bound. Telescope over the
whole actual row. This reuses FP6's degree-relative potential and
extends its two-color proof; it is not a new general entropy method.
The actual rank-packet consequence is

    W_row<=n[phi_U(d)-1]+Delta Q_row/(2H d).

It can be minimized with MP5 and the quadratic packet cap. The common
coarse bill remains present and is not paid by this internal-packet
improvement.
