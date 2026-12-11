# Canonical fold profiles, dominance, and exact action radius R(5)=121

**Provenance correction:** canonical profiles and R(5)=121 were already
proved in the registered Oct11 sources. The Oct28 runs below independently
recheck them; they are not a newly advanced mathematical boundary. See
`scratch-root-oct28-fold-authoritative-frontier.md` for the established
range through N1539 and the remaining first unresolved size.

2026-10-28. Exact state reduction valid for all finite action budgets,
with a newly completed finite capacity result. This is NOT an all-K
capacity theorem or an unrestricted Shellsort asymptotic solution.

## CP1. A leading gap makes the full profile redundant

Let w=(q,u) be a decreasing odd word ending1, q=2r+1. Its action is even,
and the centered remainder has magnitude<=r. On every e>=0,

    d=floor((e+r)/q),
    A_w(e)=d+A_u(|e-qd|)=d+A_w(|e-qd|).                (CP1)

The second equality holds because the leading q is inert on[-r,r].
Thus q and the r+1 values A_w(0),...,A_w(r) determine the action on
EVERY integer start, not only on a sampled interval. For budget K,
the saturated center min(A_w,K+1) still exactly determines the saturated
whole profile, by nonnegativity of d.

This supplies a lossless finite search key. At tested range[0,M] the
largest useful gap is<=2M-1, so r<M and the entire needed center fits.
The C++ search stores q and its saturated center, rather than retaining
an unbounded number of histories producing the same profile. Future
larger folds depend only on that profile; they never need forgotten
key labels or prior gaps in this exact2-sorted model.

Two further exact identities constrain its geometry:

    A_w(e+q)=A_w(e)+1 for e>=0,
    |A_w(e+1)-A_w(e)|=1,
    max_(0<=e<=q) A_w(e)=1+max_(0<=e<=r)A_u(e).        (CP1a)

The first follows by increasing the leading quotient by1 while preserving
the absolute remainder. For the second, induction starts with A_(1)(e)=|e|.
Between quotient changes, the absolute remainder follows adjacent integer
sites, so the suffix changes by exactly1 in magnitude. At a quotient
boundary the two remainders have the SAME magnitude r while the quotient
increases by1, again giving change1. The base q=1 is immediate. On[0,r]
the profile is A_u; on[r+1,q] it is1+A_u(q-e), proving the maximum formula.

One consequence useful for a prospective all-K induction: if a word with
leading q<=M is feasible at budget K on[0,M], then

    max_(0<=e<=r)A_u(e)<=K-1,
    q<=2R(K-1)+1.                                   (CP1b)

The hypothesis q<=M is essential. Leading gaps in(M,2M) can act on the
upper part of the tested interval, and this argument does NOT prove they
may be deleted. Applying CP1b to those gaps would be an unjustified route
to the conjectured exponential radius. Also, even when CP1b applies, the
affine periods consume additional budget; it does not by itself imply
R(K)=3R(K-1)+1.

## CP2. Valid dominance and why a ternary dictionary rarely helps

Suppose two suffixes u,v satisfy maxgap(u)<=maxgap(v) and
A_u(e)<=A_v(e) on[0,M]. Every common larger-gap prefix P has

    A_(P,u)(e)<=A_(P,v)(e), 0<=e<=M.                    (CP2)

Proof: P sends an initial e to the SAME residual z and accumulates the
SAME cost c in both histories. Centered folds do not increase magnitude,
so |z|<=M. Their full costs are c+A_u(|z|), c+A_v(|z|). Saturated
dominance gives the analogous exact implication for feasibility at K.
The maximum-gap condition makes the common larger prefix legal for both.

An explicit dictionary of known smaller-maximum words therefore permits
certified pruning. It is not an assumption of their optimality. Repeated
replacement is sound: the sorted descending gap vector decreases
lexicographically at the first replaced entry; there are only finitely
many legal subsets below2M, so a minimal feasible word cannot be lost.

However every word with leading gap q has A_w(q)=1. If another word has
all gaps<q, its action at q is>=2: action1 would mean exactly ONE nonzero
quotient of magnitude1 and final residual0, forcing that active gap to
equal the original magnitude q. Hence for q<=M no smaller-maximum word
can dominate it at budget K>=1. This explains why the initial ternary
dictionary alone made no difference in the interrupted search.

More precisely, for ANY decreasing odd word w, its positive unit-action
starts are exactly those executed gaps g such that either g is the first
gap or the preceding gap p satisfies p>=2g+1. Earlier gaps then leave g
inert, g itself consumes it in one step, and the residual stays0.
Conversely, before the unique paid action all earlier folds must be
inert, and the paid gap equals the original start. This proves the
description without enumerating fee profiles.

## CP3. Completed independent finite proof

The prior(K=5,M=122) attempts were UNKNOWN. With exact canonical memoization,
the C++ search exhausted the state graph and returned INFEASIBLE:

    actual recursive nodes640418,
    memoized signatures640450,
    repeated signatures skipped522733,
    dictionary dominance prunes33,
    observed run time0.76s.

It found the full feasible prefix121 with ternary word(81,27,9,3,1).
Timing is an implementation observation, not part of the theorem.

An independent rerun of the preexisting Python full-profile solver,
with NO canonical-center compression and NO dictionary dominance,
also exhausted its graph:640544 calls,640543 stored full-profile
states, INFEASIBLE in22.53s. Both include the proved immutable-boundary
guard BE2 and exhaustive next-gap range FP3. The input radius122 excludes
all larger feasible radii by restriction; gaps>=245 are inert and cannot
evade the finite search domain.

The ternary word has A(e)<=5 for all0<=e<=121, checked separately.
Thus the exact finite capacity is

    R(5)=121.                                         (CP3)

Together with the previously proved radii,

    R(1),...,R(5)=1,4,13,40,121.

The updated independent verifier repeats the Python infeasibility proof
and checks literal attaining rank-path histories. The hypothetical
formula R(K)=(3^K-1)/2 is STILL UNPROVED for arbitrary K. No K6 search
has been counted as completed. The first-hit counterexample from BE
still rules out the naive per-word induction, so these five terms are
not a substitute for an all-K argument.

## CP4. Checks and actual scope

`verify_root_oct28_fold_canonical_profile.py` independently checks CP1 on
all256 odd-gap subsets through17,25856 reconstructed values,256 unit-action
sets, and28719 common-prefix dominance cases. It imports neither searcher.
It additionally checks25856 affine-period identities and25856 unit-slope
identities. These finite checks audit CP1a's induction, not replace it.
The updated `verify_root_oct28_fold_prefix_search.py` crosschecks50 small
feasibility problems against ALL subsets and verifies the first five
capacities plus ordinary numeric attaining histories. Results are stored
as exact completed audits, separate from the old UNKNOWN observations.

This state compression belongs to the EXACT two-sorted fold model. It
does not identify general rank/residue histories merely because they
share a semigroup, nor does it compress actual comparisons to the same
action vector. The main deterministic Shellsort objective remains open.
The useful analytic next question is the geometry of the whole centered
low-action profile under increasing gap extension; global pointwise
dominance by smaller leading gaps is now known to be largely unavailable.
