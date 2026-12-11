# Actual complete-pass routing entropy

2026-10-27. A same-original-law whole-history payment lemma. This is not
the missing coupled-bank service theorem. Root checked the proof and
suggested the immutable conditional-auxiliary form below. Unregistered;
no old audits or shared indexes are changed.

Let E have any fixed original input law on ordinary permutations of n
distinct keys. Every sample follows the same actual word, with arbitrary
gaps, repetitions, and complete insertion passes. Give each original key
an immutable finite color c_E(key). The color may depend on E. Let Z be
any immutable sample-level auxiliary, including a function of the
original parameters. The same Z is used throughout the history.

At an actual pass entry, choose an independent uniform position I. Let
C be the color of its key, and let J be that same key's position after
the complete g-pass. Define the signed integer runner displacement

    M=(J-I)/g.

For each E, the map I to J is a permutation, so J is uniform and
independent of (E,Z), just as I is. Consequently the color localization
entropies before and after this pass are exactly

    xi_before=H(C|I,Z),   xi_after=H(C|J,Z).

They satisfy the finite, actual-pass bound

    |xi_after-xi_before| <= H(M|Z)
        <= log_2(3)+E|M|
        <= log_2(3)+2 E W_g(E)/n.                 (RE1)

All expectations use the one original input law and the one actual
current prefix. No new law, independent maximizer, or new random input
is chosen at this pass.

Proof. Subtract the common H(C|I,J,Z) from both conditional entropies.
The resulting nonnegative terms are bounded, respectively, by
H(J|I,Z) and H(I|J,Z). Both are at most H(M|Z), since J=I+gM and
I=J-gM. Thus their difference in absolute value is at most H(M|Z).

Use the probability code pi(m)=2^{-|m|}/3 on the integers. Conditional
Gibbs inequality, averaged over Z, gives H(M|Z)<=log_2(3)+E|M|.

Finally, sorting a runner moves every key to its actual final position.
Its total net runner displacement is at most twice its entry inversion
count: realize the output by adjacent inverted exchanges in that
runner; each exchange contributes two units of path length, while net
displacement is at most path length. The entry inversion count is
exactly the successful-shift count of complete insertion, even if its
predecessor comparisons adapt to the input. Hence, sample by sample,
sum_I |M|<=2 W_g(E). This proves RE1.

The proof uses actual endpoint transport; no redundant comparator in a
fixed sorting network is charged to the insertion comparison count.
For g>=n the pass is inert and both entropy change and M vanish.

For any whole history of P nonvacuous passes, RE1 also bounds the total
variation, not merely the signed telescoping sum:

    sum_t |xi_(t+1)-xi_t|
        <= P log_2(3)+(2/n) E sum_t W_t.          (RE2)

This does not permit summing RE1 independently over many auxiliary
prefixes or colors without paying the corresponding multiplicity. A
vector color has one joint entropy; its conditional chain-rule atoms
may redistribute, and their separate absolute variations are not
bounded by RE2 for free.

For CB's raw law, the immutable color raw_key mod q starts deterministically
at physical residue I mod q, so xi_initial=0. In the final sorted array,
all but at most 2D boundary sites have the common raw key equal to the
position. Thus xi_final<=(2D/n) log_2 q. This is a genuinely payable
localization currency, but attaching CB's fractional inverse-load
surplus to changes of this currency is still unproved. RE1 alone does
not bound the coupled coupon loss, and no new universal complexity rate
is claimed here.

Fresh independent verification used 546 actual finite checkpoints,
n=2 through14, nine original permutations per law, all gaps below n,
and immutable auxiliary Z=sample_index mod3. It checked both conditional
endpoint entropies, the exact signed displacement distribution, the
integer entropy code, and the true complete-pass inversion count.
The separate output is
scratch-agent-oct27-joint-geometry-routing-entropy-audit.json.

## A fully paid whole-word corollary on the same CB law

There is also an unconditional, modest export. It is a standard-order
Omega(n log n) comparison lower, not an improved universal rate, and
must not be confused with the still-unpaid K-squared coupled demand.

Use as the immutable color the raw integer key itself. Write

    eta_t=H(raw_key_at_current_uniform_site | current_site).

Initially, at site i=tq+r, this is the entropy of
sum_j chi_j(r) E_j. Since E_0 is independent uniform on q/2 integers,
conditioning on all other parameters shows eta_0>=K-1. This conclusion
holds at EVERY original site, including the finite boundaries.

The raw displacement bound |raw_key-current_site|<=D is preserved by
every actual inverted exchange: exchanging inverted keys only shrinks
their numerical interval at the two physical endpoints. Thus every
current position's raw color has at most 2D+1 possible integer values.
At final sorting, CB's actual common bulk is raw_key=i except for at
most 2D boundary positions. Hence

    eta_final <= epsilon=(2D/n) log_2(2D+1).

RE2 immediately gives the unrestricted same-original-law theorem

    P log_2(3)+(2/n) E W_total >= K-1-epsilon,       (RE3)

where P counts only effective gaps g<2D. Any larger gap is inert in
every sample throughout the whole history because the two endpoint
raw keys cannot be inverted at distance at least 2D. All original
vacuous and ordered passes remain in the actual word; ignoring their
zero motion in this inequality does not erase their scans or comparisons.

For CB's n=64 K^2 q^3, every counted pass has at least n-2D>=n/2
root comparisons. Also actual comparisons dominate actual W. Therefore

    E C_total >= n(K-1-epsilon)/(2+2 log_2(3)).     (RE4)

The same original law works for every fixed word, arbitrary repetitions
and order, and one ordinary sample attains its average lower. Since
log_2 n=3K+O(log K), RE4 is Omega(n log n). This is no advance over
the classical universal information lower; it is a completed baseline
export on precisely the law being considered, rather than an assertion
that every scalar interface already yields a stronger bound.

There is a useful diagnostic distinction: the coupled distance bank
has K(K-1)/2 initial units, while this single actual local entropy has
only O(K) units. It is invalid to apply RE3 separately with all original
parameter prefixes and sum the K different lower bounds. The colors at
one site expose correlated functions of those parameters, and the
joint conditional chain rule counts their information once. Any
K-squared export must still prove additional arithmetic/runner service
capacity beyond RE3.
