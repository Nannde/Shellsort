# Uniform threshold-path mass is not a whole-color payer

2026-10-19. Fresh scope result for the live constructive search. It does not refute nonuniform/history-dependent priors or the proved balanced-field initial estimate. No frozen verifier was run.

For every nondecreasing threshold field t let F_x(t) be its original logarithmic fee, with zero constant error penalty. Define

    Z(x)=sum_t exp(-F_x(t)).

The balanced-field proof gives one t with F_x(t)<=2q, so Z(x)>=exp(-2q). Also Z(x)<=#fields. Therefore log(#fields)-log Z is a nonnegative O(q) initial bank; at an entry with no forward inversion, F=0 for every t and this bank is zero.

Despite these valid properties, its total conditional drift over the actual complete Ferrers colors can be negative. At q=32 take

    L=[3,29,21,2,57,27,24,31,23,8,12,20,10,22,11,13,
       6,32,35,14,4,59,5,18,16,15,19,46,25,7,9,0]
    R=[38,37,48,17,58,53,55,41,47,62,43,33,51,39,26,34,
       61,52,44,60,54,63,45,50,28,42,30,49,56,36,40,1].

Every L_i<R_i. With each color d=1,...,31 applied separately to this same entry, as all actual comparisons (i,i+d), direct computation gives

    log Z(entry) = 45.62602754623786,
    sum_d [log Z(post_d)-log Z(entry)] = -5.4623754309448955,
    total actual successful comparisons across these colors = 76.

Thus uniform path summation does not repair the already-false hard-minimum whole-color drift. This is a whole-color statement, not merely a bad isolated gate. The example was found by the live C++ candidate search and independently recomputed in Python using literal post-color arrays and stable log-sum-exp over all paths.

Fresh implementation: scratch_joint_acquisition_oct19b_soft_threshold_probe.py. The dynamic program starts with one unique boundary state, [0,-infinity,...], so it does not accidentally multiply each path by its first threshold plus one.

The expanded-interval representation remains exact, as does its exp(-2q) compatibility lower bound from the balanced construction. A future mass payer needs a different prior, an actual-history update, or an additional reserve; linear initial mass alone does not imply service drift.
