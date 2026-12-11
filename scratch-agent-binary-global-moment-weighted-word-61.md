# Binary global moment amortizes the certified weighted word

This note concerns binary inputs only. It uses the NEW jointly weighted-
spectral-and-AL3 finite family from
scratch-agent-weighted-band-spectral-upper-61.md. It does not transfer the
spectral property to arbitrary AL3-only words or to the pinned mixed-word
candidate. It does not give a distinct-rank running-time theorem.

## Exact identity for every binary complete pass

For any binary array b, let Z be its number of zero bits. Counting each
global inversion by its zero endpoint gives

    I_1(b)=sum_{zero i} i-Z(Z-1)/2.

During a complete gap-g sort, the number of zeros is conserved. Each
inverted g-adjacent 10 exchange moves its zero left by g and decreases the
global zero-position sum by g. The number of such exchanges in a complete
pass is exactly the initial chain inversion count I_g. Consequently

    I_1(b)-I_1(Q_g b)=g I_g(b).                        (M)

This exact all-binary identity requires no retained sortedness. It is the
d=1 case of the charge-square identity, whose single charge is conserved
and whose quadratic change therefore vanishes. It is stronger here than
using arbitrary-target charge at a larger fixed d.

## Certified static capacity and one actual trajectory

At an old-anchor m with the full weighted old-band window retained, the
height interface proved in scratch-agent-binary-history-charge-interface-61.md
and the existing weighted selection give

    I_1 <= Nm(8/lambda_w+1/2)
        <= C Nm f(m),
    f(m)=exp(2 sqrt(log log m)).                      (S)

The actual binary state satisfies all these retained gaps: complete Shell
passes preserve earlier sortedness. No different stage source is selected.

For all passes g in the next band [m/2,m), (M) implies

    sum_passes I_g <= (2/m) sum_passes Delta I_1.

Take descending dyadic m_b and V_b=I_1 at the actual band starts. The
between-band rescaling identity from the history interface gives

    sum_b (1/m_b)Delta_b I_1
      <= V_0/m_0 + (1/2)sum_{b>=1} V_b/m_b.

Apply (S) at every controlled band. Since f(m) is increasing eventually,
and there are O(log N) bands, their combined number of insertion shifts
is

    O(N sum_b f(m_b))
      = O(N log N exp(2 sqrt(log log N))).            (C)

The r_m passes within each band share this one potential drop; they are
not each charged a fresh static capacity.

## Uncontrolled windows and comparison budget

Use exactly the near-top treatment already proved for the weighted family.
Its unavailable old-band windows lie in only
O(sqrt(log log N)) top dyadic bands. In a band m=N/2^u (or P/2^u for
P=2^floor(log2 N) and an arbitrary physical N), the elementary per-pass
capacity is O(N 2^u). There are O(log N/log log N) phase gaps in each such
band, and 2^u<=exp(O(sqrt(log log N))). Their combined shift bound is

    O(N (log N/log log N) exp(O(sqrt(log log N)))),

which is o(N log^2 N/log log N), for every fixed constant in that O term.
The existing fixed small cutoff is treated by its retained consecutive
gap pair and fixed semigroup conductor, costing O(N).

For controlled bands, (C) is also o(N log^2 N/log log N), since

    exp(2 sqrt(log log N)) log log N / log N -> 0.

Thus on every binary input the jointly weighted-spectral-and-AL3 refined
word has shifts o(B(N)), and insertion comparisons O(B(N)), where

    B(N)=Theta(N log^2 N/log log N)

is its mandatory pass budget. This uses the existing existence theorem
for that refined family; it is not a new unconditional certificate for
another candidate family. Nor does thresholding establish the same shift
bound for general numerical permutations: integrating (M) pays key-span
inversions, and introduces the numerical span scale into the initial and
static capacities.

The exact identity (M) is exhaustively checked on every binary array of
length 1 through 12 and every fitting gap by
verify_agent_binary_global_moment_61.py. The history-interface verifier
checks the static binary bridge and the rescaling identity independently.
