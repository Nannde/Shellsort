# Exact mixed-rank packet programs with one paid external history

2026-10-27, solo. Unregistered; not Lean verified. Continuation of CP's
paired-rank return skeleton, at the user-restored CT1/BRN3/UG stage.
This removes the restriction to unit-rank events from the representation.
It does not prove that the resulting packet programs are cheap.

## MP1. Arbitrary consecutive rank packets, on the original fixed word

Partition ranks0,...,N-1 into consecutive intervals I_1,...,I_r of sizes
d_1,...,d_r. Fix ONE coarse original array z containing d_j occurrences
of packet color j. Fix the entire legal gap word Q, with all original
acquisition, helpers and suffix passes included. Run complete insertion
on z, retaining all LOW/HIGH and other packet events.

Use CP1's fixed proof-network expansion of each complete pass. Assign an
initial wire identity to every physical site. At unequal-color successes
route wires with the coarse colors; at equal-color comparators keep wire
identities fixed and record a comparator on the two wires of that packet.
Record also chi=1 iff this gate's left physical endpoint is not a runner
root. The resulting finite directed weighted comparator program is K_j.
Its wires are the d_j INITIAL sites of packet j, even when they later
travel to different physical locations. The program is determined by
z and Q, independently of all fine label orders inside every packet.

K_j may point in either direction in the initial wire numbering. Erasing
directions, turning it into an ordinary fixed gap word on d_j sites, or
discarding events outside the packet would change the model.

## MP2. Exact fees, endpoint and source compatibility

Give packet j an arbitrary relative input permutation pi_j of0,...,d_j-1.
Let w_j(pi_j) count its successful program comparators and c_j(pi_j) count
them with their recorded chi weights. Let W_0,C_0 be literal coarse
insertion costs, and S=sum_(g in Q)(N-g)_+.

For the ONE original permutation obtained by assigning these relative
orders at z's initial packet sites, exact whole-word costs are

    W = W_0 + sum_j w_j(pi_j),
    C = C_0 + sum_j c_j(pi_j),
    scans = S.                                             MP2

The endpoint is also reconstructed exactly: evaluate all local programs,
then put their final wire values at the final coarse wire positions.

Proof by the fixed gate sequence. At an unequal-color gate, the sign is
independent of all pi_j. If successful it swaps exactly the coarse wires
and their carried fine values. At an equal-color gate, only K_j changes
its values, by that exact directed comparator. Thus the representation
matches the fine execution gate by gate. All padded gates after an actual
insertion stop make no swaps, so successful gates equal actual shifts.
The real comparison formula C=W+S-Root and cancellation of cross-color
root successes give the chi-weighted identity, exactly as in CP2.

The inputs pi_j are independent choices at distinct original sites.
There is no intermediate reinitialization. This proves the compatibility
needed below, rather than assuming that separately chosen worst phases
have a common preimage.

## MP3. Exact conditional joint optimization and INPUT distribution

For fixed nonnegative alpha,beta,

    max_(x projects to z) [alpha W_Q(x)+beta C_Q(x)]
      = alpha W_0 + beta C_0
          + sum_j max_(pi_j in S_(d_j))
                         [alpha w_j(pi_j)+beta c_j(pi_j)].       MP3

Choose each local maximizing pi_j and assign its ranks to the prescribed
original packet sites. This constructs a literal ordinary input attaining
the RHS. For TOTAL add S and take alpha=beta=1. This statement does NOT
replace a local max of alpha*w+beta*c by alpha*max w+beta*max c. The latter
needs a common local attainer, proved in CP for size two but not presumed
here for larger packets.

Under uniform original INPUT conditional on z, all pi_j are independent
uniform permutations. The exact unnormalized joint spectrum factors:

    Z_z(X,Y)=X^W_0 Y^C_0 product_j
                  [sum_(pi_j) X^w_j(pi_j)Y^c_j(pi_j)].           MP3b

This is a product of kernels from the SAME coarse history. The kernels
must be recomputed if z or Q changes; they are not universal independent
block worst cases. Uniform original input projects uniformly onto these
coarse words because every fiber has prod_j d_j! elements.

## MP4. A globally paid smoothing bound (a corollary of section307)

For completeness, two permutations on a fixed packet differing by one
adjacent numeric-label transposition have identical program decisions
until those two labels meet. At their first mutual comparator the two
runs coalesce. Their local move costs differ by exactly one (or zero if
they never meet); comparison costs differ by at most one, with that
gate's chi. Consequently for any two fine inputs in the SAME coarse fiber,

    |W(x)-W(y)| <= sum_j binom(d_j,2),
    |C(x)-C(y)| <= sum_j binom(d_j,2).                          MP4

For maximum packet width d, the bound is <=N(d-1)/2. It is paid once on
the entire actual word, not once per pass or per physical band. The
adjacent-label Lipschitz theorem is already registered in section307;
MP4 is its use here, not a new independent Lipschitz result.

In particular coarse classes of width O(log N) retain worst moves and
comparisons up to additive O(Nlog N) by evaluating one fixed lift in each
class. This does not make the coarse set small and does not eliminate the
return cost on that chosen lift. No new asymptotic upper follows.

## What the two-wire solution contributes

When d_j=2, K_j collapses exactly to its sequence of comparator directions.
Equal consecutive directions after the first have no cost. A direction
change costs one move and its gate's chi comparisons. CP gives the whole
local spectrum in closed form, including every external regeneration.

For d_j>=3, noncommuting directed comparators remain. The program keeps
their chronology, common original labels and actual root flags. An
all-size bound for these programs must use their origin in the true Q/z
history. Bounds for a generic directed comparator program cannot simply
be assumed: directions can repeatedly force already processed labels
to exchange. The gap-word acquisition and scan costs are not reduced by
this proof representation.

This is therefore a precise place to seek genuinely multi-step cancellation
or a new schedule that restricts packet programs. It addresses the mixed
history left unpaid before the quoted conversation sentence, instead of
optimizing a local semigroup tile in isolation.

## Independent finite validation

New `scratch_root_oct27_mixed_packet_router.py` compiles the coarse wire
programs, evaluates local permutations, convolves their JOINT spectra,
constructs local-to-global attainers, and compares full endpoints and
fees with literal complete insertion.

702 coarse fibers,35472 fine histories (N2..7, widths3/4, including an
incomplete word), and2808 weighted joint attainers all passed. Another
48 larger original/attainer histories through N129 used the real compiled
Gray constructor. Only pure constructors were imported; no registered
verifier or audit was rerun.

Example: N129,Gray bits5,packet width4. The same original coarse arrangement
has33 packets, of sizes4,...,4,1. Only769 local permutations are enumerated
(32*24+1), in place of the fiber's24^32 fine assignments. Coarse fees are
(W,C,S)=(319,3272,3018). The sampled fine input costs(462,3411,3018).
MP3 constructs a genuine input attaining conditional max(W+C)=4011,
with fees(535,3476,3018). The exact conditional maximum TOTAL is7029.
This is not a maximum over all original coarse arrangements.

The general proof, not these finite tests, supports MP1--4. Final
worst-case matching bounds and the uniform-INPUT TOTAL target remain
unresolved. No result here is a final-completion certificate.
