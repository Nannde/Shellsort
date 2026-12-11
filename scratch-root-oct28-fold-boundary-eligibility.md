# A necessary boundary condition for every bounded-action merge word

2026-10-28. Analytic refinement of FP2--4. This is an all-size necessary
condition and exact search improvement, not an asymptotic solution.

Let u be a decreasing odd suffix ending1, and prepend q=2r+1 larger
than its existing gaps. At input edge r the q-fold is inert. At r+1
it has quotient1 and output r. The exact actual-action identities are

    A_(q,u)(r)=A_u(r),
    A_(q,u)(r+1)=1+A_u(r).                            (BE1)

Every subsequently prepended odd gap p>q is at least2r+3. Its centered
fixed interval contains r+1. ALL larger outer gaps therefore leave that
starting edge unchanged before it reaches(q,u); BE1 remains true after
any such extension. If the target interval includes r+1 and the cap is K,
every extendible branch MUST satisfy

    A_u(r)<=K-1.                                    (BE2)

Together with FP3 this requires the next half-gap center to lie before
the current first bad start AND in the suffix's lower-cost sublevel set.
It does not require the next gap to improve the first bad point. The
saturated profile retains exactly the information BE2 needs.

The Python and C++ searchers apply BE2 before constructing the new profile.
Independent all-subset enumeration still agrees in50 small tests. The
completed exclusions at(K,M)=(1,2),(2,5),(3,14),(4,41) now use1,3,17,582
nodes respectively. The exact radii1,4,13,40 are unchanged.

## A tempting first-hit induction is false

For one fixed word define b_K(w)=min{e>=1:A_w(e)>K}. The conjectured
optimal radii might suggest proving b_K(w)<=3b_(K-1)(w)-1 for every word.
This is FALSE: the same complete word w=(49,19,15,7,1) has

    (b_1,b_2,b_3,b_4,b_5,b_6)=(2,3,4,15,26,75).

At K=4,15>3*4-1=11. The costs are exact centered quotients on that same
history. This does not refute a bound on the OPTIMUM radius R(K), including
the still-unproved(3^K-1)/2 formula. It shows that a valid induction cannot
replace the optimum by each word's first-hit statistic; the spatial
arrangement of lower-cost sites must be retained.

## Current exact-search boundary

The C++ implementation explores the same exact transitions in a different
branch order and without memoization. At(K=5,M=122), the100000000-node
budget was exhausted both before and after the new guard; the final
attempt reported100000001 calls and UNKNOWN in25.27s. It did NOT establish
infeasibility or R(5)=121. The known ternary word(81,27,9,3,1) separately
gives a construction on starts<=121. The best prefix seen in an interrupted
traversal is not the global optimum and is not used as an upper bound.

Subsequent completed work supersedes ONLY that pending status:
`scratch-root-oct28-fold-canonical-capacity.md` proves R(5)=121 by a
canonical-profile exhaustive search and an independent full-profile
Python rerun. The interrupted attempts above remain UNKNOWN observations;
their node counts are not the basis of the later infeasibility proof.

`verify_root_oct28_fold_boundary_guard.py` checks159 exact boundary
identities,636 larger-gap extensions, and the first-hit counterexample.
It reports PASS. The earlier literal ordinary-input attainer checks remain
valid for the unchanged action formula. No all-K conclusion is inferred.

The remaining obligation is an invariant involving the complete low-action
sublevel set or its interval geometry, rather than only its first missing
point. Until that gives a uniform radius bound or a cheaper whole word,
this branch remains unresolved. The broader deterministic Shellsort goal
stays active and cannot be closed by BE2.
