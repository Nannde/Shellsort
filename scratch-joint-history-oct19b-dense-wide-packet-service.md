# Dense actual service with bounded held-occupancy entropy loss

2026-10-19. A boundary for using the permanent HM stock as a move fee.
The construction is consistent with the positive thin-span service
theorems, which use arithmetic restrictions on the actual support.

For a held q define

    Psi_q(x)=sum_nonempty_numeric_intervals_I |I|^-2
                 sum_(r mod q) k_r(I) log k_r(I).

HM proves this is nonincreasing after every complete future pass.
The following family shows that neither a constant move admission nor
a quadratic W^2/N admission follows from this monotonicity, even for
one matching pass and constant hard displacement over q.

## DP1. The actual input

Fix m>=2, q=2m, N=4m. For j=0,...,m-1 put the following two keys in
each physical q-runner, with its smaller key first:

    runner 2j:     (m+2j+1, 3m+j),
    runner 2j+1:   (j,       m+2j).

The array consists of all first entries, followed by all second
entries. The packets partition exactly the ranks {0,...,4m-1}.
Thus the input is q-held. Its maximum displacement is exactly m+1.

Execute the literal complete g=q+1 pass. A runner has at most two
physical positions. Exactly the edges starting at even sites 2j
are inverted, and they exchange ranks m+2j+1 and m+2j. Consequently

    W_g=m=N/4,

every successful pair has original numeric span one, and all the
successful exchanges are disjoint. Both 2g and 3g are initially
vacuous. The finite boundary is part of the calculation.

## DP2. Exact interpretation of Psi

Each q-runner has two keys a<b. Its contribution is

    2 log(2) F_N(a,b),
    F_N(a,b)=sum_(0<=lo<=a, b<=hi<N) (hi-lo+1)^-2.

Changing its smaller endpoint a to a-1 decreases this weight by

    sum_(hi=b)^(N-1) (hi-a+1)^-2 <= 1/(b-a).

Changing its larger endpoint b to b+1 has the analogous bound. In
DP1 every packet has b-a>=m. The pass extends one endpoint of every
packet outwards by exactly one. Therefore

    0<=Psi_q(x)-Psi_q(Q_g x)<=4 log(2).

The left side is the ENTIRE all-interval stock loss, not a loss for
just selected small intervals. Since N/q=2, any purported bound

    W_g <= C[(N/q) poly(R/q)+Delta Psi_q]

with uniform C and a fixed polynomial fails. So does

    W_g^2/N <= C Delta Psi_q.

Taking m arbitrarily large proves both claims. The contexts of these
many swaps overlap in numeric rank, so counting them as rare isolated
contexts would be incorrect.

## DP3. Scope inside an actual word

When m is even, both parity subsequences of this input are increasing;
all even gaps are already held. The descending odd sequence
2m+1,2m-1,... produces many further matching span-one successes. This
is a familiar parity mechanism, rather than a new unrestricted
Shellsort lower bound. In particular, a support rule excluding short
mixed additive relations need not contain such a progression.

The valid conclusion is that a shared activation fee must use the
actual arithmetic support/history or a stock observing more than
interval occupancies. Adding N as a single startup does not by itself
explain repeated activation. No completed word is inferred here.

Fresh check: scratch_joint_history_oct19b_packet_staircase_probe.py
verifies the literal passes and the closed two-row interval weights
for m through 4096. The proof above is independent of the computation.
