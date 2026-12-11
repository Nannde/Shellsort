# Held occupancy gives persistent span-weighted original-pair collisions

2026-10-19. Consequence of the all-size majorization proof in
scratch-joint-history-oct19b-held-occupancy-majorization.md. This is
a permanent pair-population stock, not yet an actual move payer.

Fix a held gap q and integer D>=2. For original numeric keys u<v,
let c_x(u,v)=1 when their CURRENT physical positions are congruent
modulo q, and zero otherwise. Define

    C_(q,D)(x)=sum_(u<v) (1-(v-u)/D)_+ c_x(u,v).

Then every subsequent COMPLETE legal gap sort satisfies

    C_(q,D)(Q_g x)<=C_(q,D)(x).                       HC1

Proof: partition original numeric ranks into length-D consecutive
blocks using a uniformly shifted integer origin. For a fixed block
I, its q-runner populations k_r have sum |I|. Majorization makes
sum_r binom(k_r,2) nonincreasing. Sum over blocks and average the
same shift. An original pair at distance delta belongs to one block
with probability (1-delta/D)_+, giving exactly HC1. Truncating the
end blocks introduces no artificial keys. The stock concerns the
same actual input and is persistent through arbitrary later words.

More generally, every nonnegative mixture of triangular weights
(1-delta/D)_+ supplies one such stock. This permits fixed numeric
span localization without reissuing a population maximum per pass.
For example sum_D a_D C_(q,D), a_D>=0, remains nonincreasing for the
entire later word. All actual effects are retained.

For interpretation, this is stronger than the unweighted number of
q-runner original pairs at one chosen numeric block size: close
original-key collisions cannot be regenerated in aggregate without
an actual compensating decrease elsewhere in the SAME weighted
pair stock. It is not pairwise monotonicity; individual pairs may
join a runner after other pairs separate.

There is a precise symmetry limitation. If every original key's
q-residue is transformed by one common permutation of the q residues,
all these stocks remain unchanged. Conversely, suppose the squared
population sum is unchanged for EVERY original numeric interval.
For F(a,b)=sum_r binom(k_r([a,b]),2), the discrete second difference

    F(a,b)-F(a+1,b)-F(a,b-1)+F(a+1,b-1)

is exactly c_x(a,b), for a<b. Equality of every interval stock
therefore preserves the entire equivalence relation of original
keys by q-residue, so the new residue labels differ from the old
ones by a single permutation on occupied classes. Scalar interval
population entropy alone cannot pay this class-permutation motion.
An actual transport or comparison mechanism is still needed to
charge it, as well as a quantitative admission for strict mixing.

For the actual DA order g>=q=K, however, the common-permutation
equality case is rigid: it forces Q_g x=x. Each full finite q-runner
is a sorted list before and after. Preservation of its entire original
key set up to a residue permutation sends it to a runner of identical
capacity and preserves the normalized index of every key. Thus each
key's total displacement is the difference of two residues, of absolute
value less than q. The same key stays in its original g-runner under
Q_g, so that displacement is a multiple of g. When g>=q it is zero.
Hence a NONIDENTITY actual acquisition g>=K strictly decreases at
least one integer original-interval quadratic-population stock.
This removes the equality symmetry for that literal acquisition but
still gives no uniform quantitative stock gain per successful exchange.

Even for a SMALL I, its own entire collection of interval stocks need
not admit its internal moves. Explicitly q=2, x=(0,3,1,4,2,5) is
q-held. The complete g=3 pass makes just the exchange of keys3 and2,
giving (0,2,1,4,3,5). For I={2,3}, both occupancy vectors are(1,1),
and all subinterval stocks inside I are unchanged. Compensation is
visible only in a wider numeric context: even I={1,2,3} keeps its
q-populations(2,1), while I={0,1,2} changes from(3,0) to(2,1)
and strictly flattens.
Thus a proof charging a selected I--I subbill must retain outside
numeric context; the ALL-interval rigidity result cannot be applied
to I alone. This is an actual held permutation, not an abstract route.

The analogous held interval entropy also gives a monotone common bank

    Psi_q(x)=sum_(original intervals I) |I|^(-2)
                                  sum_r k_r(I) log k_r(I).

Every term is nonincreasing under complete future sorts by HM4.
This bank does NOT have a proved constant move admission. Fresh
discovery scratch_joint_acquisition_oct19b_harmonic_interval_probe.py
finds isolated adjacent-numeric-key actual successes at q=4,8,16,32,64
with W/(Psi_before-Psi_after) about4.87,13.89,29.58,48.21,116.53.
Thus the initial random bulk ratios around2--4 must not be promoted
to a uniform fee. A wider external context can be necessary even for
one actual success, and its harmonic weight can be small. These are
only finite calibrations; no asymptotic lower statement is used.
