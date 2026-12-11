# Every fixed finite family of translated gcd checks leaves a costly support word

2026-10-28. All-size extension of the shifted-coset prefix proof. This is
a limitation of a specified conditional sampling family, not a lower on
every supported word or on unrestricted Shellsort minimax complexity.

## FSF1. Quantifiers and a fully feasible conditional law

Fix ANY finite set S of integer shifts, independent of N. At each paired
anchor selection require, for every s in S,

    gcd(p+s,q+s)^3 <= h,                             (F1)

where p is the previous anchor. There is no restriction on the first
anchor. Keep K=2^16, the original odd band J(h), pair q,q-2 and calendar
h_next=floor(Kh/(K+1))-2. For definiteness let

    B=|S|, M=max({|s|:s in S} union {0}),
    ell=bitlength(B+M+3), H_S=2^(480+48ell).

Run high pairs only while h>=H_S and then actual gap1. This defines a
strictly decreasing finite word on every input size, once nonempty
allowed sets are proved. The empty shift set is allowed.

At a reachable entry, p<4h and |s|<h, so p+s is positive and below8h.
The proved divisor inequality tau(z)<=2^24 z^(1/4) gives
tau(p+s)<2^25 h^(1/4). On an odd candidate list divisibility of q+s by
an arbitrary divisor d has frequency at most2/d+1/|J(h)|: the factor2
handles even d. A union bound over divisors exceeding h^(1/3) and over
the B shifts gives rejected fraction at most

    B[2^26 h^(-1/12)+2^43 h^(-3/4)] <2^-14.          (F2)

Indeed at H_S the two terms in brackets are2^(-14-4ell) and
2^(-317-36ell), and B<2^ell. Thus every allowed set is nonempty, and
uniform rejection sampling has expected fewer than2 draws. Applying
the GF nonnegative conditional-average argument preserves its drift
with delta1/4096,Bnoise2^87,A2^100. With all passes and final1 paid, this
law retains pointwise WORD mean O_S(NlogN) and a computable fixed-word
uniform-INPUT mean Theta_S(NlogN). No efficient offline minimizer is
asserted. The inherited all-support upper remains O_S(N^(3/2)).

## FSF2. An escape offset outside every checked translate

Choose the fixed odd number a=2M+3, put r=a+2, and let

    b=max({|a-s|:s in S} union {1}).

No shift equals a. For sufficiently large N choose D as the largest
power of two at most sqrt(N/(1024Kr)), with D>=H_S. Hence

    1024KrD²<=N<4096KrD², D=Theta_S(sqrt N).          (F3)

Let t be the first temperature <=64KrD; its value exceeds32KrD. Set c
to the least multiple of rD with c-a>=h_t. The target anchor c-a lies
in J(h_t), because its excess over h_t is less than rD while band width
exceeds32rD. Its companion is g=c-r and c<2h_t<=128KrD, N>=4Dg.

Seek earlier anchors in the class q=-a mod D and prescribe target c-a.
All these anchors are odd. The following uniform estimates prove that
the full prefix is feasible despite ALL checks F1.

## FSF3. Small scales are automatically admissible; large scales have positive density

For any previous and next anchors p,q in that class, the exact calendar
inequality from SC gives0<p-q<4h/K. Let G_s=gcd(p+s,q+s). Because
G_s divides p-q and gcd(G_s,D) divides a-s, it follows that

    G_s <= b (p-q)/D <4bh/(KD).                      (F4)

Thus ALL coset candidates satisfy ALL checks whenever

    64b³ h² <=(KD)^3.                               (F5)

The target h<=64KrD is in this regime provided KD>=2^18 b³ r².
Our cutoff guarantees this: r<=5*2^ell, b<=4*2^ell and
KH_S=2^(496+48ell) exceeds that bound.

At higher scales count rejected candidates inside the progression
Dm-a. It has M_C>=h/(2KD) elements through the target. If d divides p+s,
the congruence d|(Dm-a+s) either has no solution or has period
d/gcd(d,D). In the latter case gcd(d,D) divides a-s and is at most b.
Therefore a union bound over all shifts and the same actual previous p
bounds the rejected coset fraction by

    B[2^25 b h^(-1/12)+2^26 KD h^(-3/4)].            (F6)

Outside F5, h>(KD)^(3/2)/(8b^(3/2)). Substituting into F6 bounds it by

    2^30 B b^(9/8) (KD)^(-1/8) <1/2.               (F7)

For B=0 the bound is0. For B>=1 a sufficient exact condition is
KD>2^248 B^8 b^9, guaranteed by KH_S: B<2^ell, b<=4*2^ell make the
right side at most2^(266+17ell), below2^(496+48ell).

Thus at every preceding stage either all coset choices pass or at least
half pass. In particular the target fixed anchor passes after EVERY
such preceding history. This proves complete-prefix existence for all
sufficiently large N, for every fixed finite S.

## FSF4. One ordinary original survives that entire prefix and pays at the companion

Write A=c/r, an even multiple of D. Define distinct integer keys

    j_i=(-i) mod D,
    Y_i=i-A*j_i+A(D-1)/2,

restrict them to0<=i<N and rank ONCE. Distinctness follows from their
distinct residues mod D and Y_(i+D)=Y_i+D. This is a fixed original x
depending on N,S and target c, not on the randomly selected old anchors.

An anchor has residue -a, so a nonwrapping phase advance changes its
raw keys by q-aA. Its companion has residue -r, with change(q-2)-rA.
Wrapping adds a positive AD. Every earlier anchor exceeds c-a by at
least D, and D>r; thus earlier companions exceed c=rA. Both earlier
pass types are ordered in x. The target anchor is ordered too since
c-a-aA=2A-a>0. All their complete passes fix x exactly and still pay
their real comparisons/scans.

At target companion g=c-r, whenever j_i+rk<D,

    Y_(i+kg)-Y_i=-rk<0.                              (F8)

The finite rank compression preserves these simultaneous inversions.
Use at least N/(2D) complete starting D-blocks with endpoints in range
(N>=4Dg), all D/2 phases j<D/2, and1<=k<=floor(D/(2r)). Since D>=4r,
each block supplies at least D²/(8r) inversions. Actual complete insertion
counts these entry runner inversions as successful shifts, hence

    W_target>=ND/(16r)=Omega_S(N^(3/2)).             (F9)

No previous acquisition is granted for free, and no different inputs are
used for different rank or residue obligations. Any legal later sorting
completion keeps the already paid fee. It exists by F2 and actual final1.

## FSF5. Consequences, risk and limits

The event is in the conditional support by F5--7. Thus together with
the inherited upper, for every fixed finite S and all sufficiently large N,

    max_(supported w) max_x J(w,x)=Theta_S(N^(3/2)),
    J=W,C,TOTAL.                                    (F10)

This is a support maximum. The minimum over these same words remains
unresolved. It does not disprove useful deterministic selection or the
mean guarantee, and it is not an all-schedule minimax lower.

Conditionally along the event, at least h/(4KD) coset candidates remain,
against at most h/K odd band candidates. Each preceding step therefore
continues the event with probability>=1/(4D). The target choice has
probability>=1/((32r+1)D). If L=t+1, the chain rule yields

    Pr(E)>=((32r+1)D)^(-L), L=Theta_K(log N).

The original is fixed before this event. Taking p_N=2L in F9 gives
||TOTAL(w,x)||_(p_N)>=c_S N sqrt(D)=Omega_S(N^(5/4)). Thus no uniform
O_S(p_N NlogN) growing-order risk bound holds for this unchanged law.
No conclusion is drawn against every FIXED moment order.

S must be fixed independently of N. If the set or its offsets grow,
then r,b,H_S and all constants change; F10 does NOT supply uniform
square-root growth in that regime. This is precisely a limitation of
any fixed finite patch by translated gcd checks, not a rejection of
all possible chronological selection rules.

## FSF6. Verification

The independent verifier checks parameter inequalities for eight shift
sets, including empty, mixed-sign and million-sized offsets. It checks
the translated-gcd divisibility inequalities on actual adjacent production
blocks. Two finite original arrays are constructed and ranked once,
with all earlier real passes verified inert and charged-pass moves checked
by a separate exact phase-lag count. One history is executed to final
sorting; the other stops after its certified paid target. Toy physical
sizes calibrate these identities, not production drift constants.

All results are saved in the companion JSON. The universal finite-S
claim follows from F1--10, not enumeration of finitely many S. The main
all-schedule optimum remains active and unresolved.
