# Actual runner normalization and finite-seed acquisition with paid scans

2026-10-19. A new whole-input acquisition theorem, combining the actual
runner transport estimate below with CB7--9. It is not yet a new final
unrestricted Shellsort asymptotic bound. No frozen registration is edited.

## LR1. Normalize the actual key sets, without inventing local inputs

Let x be one ordinary length-N input and K>=1. For residue r, index
its physical runner by k=0,...,n_r-1. For the actual key a in that
runner, let k_a be its physical runner coordinate and ell_a its rank
among THIS runner's actual numeric key set. Set the real target

    t_a=(a-r)/K.

Pairing increasing real targets t with the increasing integer list
0,...,n_r-1 minimizes every sum of convex distance costs. In
particular, for any convex nondecreasing phi on [0,infinity),

    sum_a phi(|ell_a-t_a|)
          <=sum_a phi(|k_a-t_a|).                     (LR1)

Here ell is the sorted index, not an assumption that t itself is a
local integer rank. This rearrangement pays exactly that distinction.
Minkowski for any p>=1 gives

    [sum_a |k_a-ell_a|^p]^(1/p)
      <=[sum_a |k_a-t_a|^p]^(1/p)
          +[sum_a |ell_a-t_a|^p]^(1/p)
      <=2[sum_a |k_a-t_a|^p]^(1/p).

Sum over the real runners and use |k_a-t_a|=|position(a)-a|/K:

    sum_all_runners |k_a-ell_a|^p
          <=(2/K)^p sum_all_keys |position(a)-a|^p.   (LR2)

For a hard global displacement cap H the bottleneck version of
the same increasing matching gives |k_a-ell_a|<=2H/K for every key.
None of these bounds optimizes or replaces the runner's input.

## LR2. A collective exponential moment, not separate worst runners

Suppose a paid actual checkpoint has

    sum_a exp(c |position(a)-a|/R)<=A0 N,

with fixed positive c,A0 and R>=1. Put d=max(1,R/K) and E_a=|k_a-ell_a|.
Triangle inequality, Cauchy--Schwarz, and LR1 with convex exponential
give, first per actual runner and then summed,

    sum_a exp(c E_a/(2d))
      <=sqrt{sum_a exp(c|k_a-t_a|/d)
                  sum_a exp(c|ell_a-t_a|/d)}
      <=sum_a exp(c|k_a-t_a|/d).

Since Kd>=R, the right-hand side summed over runners is at most A0N.
Thus

    sum_all_runners exp(c E_a/(2d))<=A0 N.             (LR3)

There need not be an A0 n_r bound on each separate runner. Only
the collective actual-input bound is used in what follows.

## LR3. Acquire K by one short genuine word on all its runners

Choose h=ceil(C0 d log(2d)) with C0 sufficiently large (depending
only on c,A0) and integer m>=8h. Fix ANY word w_m sorting every
ordinary length-m input, with A_m=max_z W_(w_m)(z) and P_m passes.
Execute the actual global word

    K*w_m=(Kg:g in w_m),

deleting only gaps >=N. Each actual runner undergoes exactly w_m
on its actual rank-normalized key set. Its final gap1 therefore
sorts the entire runner, even when its length exceeds m. The final
global output is EXACTLY the ordinary complete K-sort output.

Apply CB8 separately to each actual runner, using the same m,h,w_m.
Its hard-reference term is n_r A_m/(m-4h); CB3a has removed the
endpoint term at arbitrary runner length. The tail error is
32 sum_(E_a>h) E_a^2. By LR3, summed over ALL runners this is
O(N d^2 exp(-c h/(4d)))=O(N). Consequently the full actual acquisition
has the bound

    W_(K*w_m)(x)<=2N A_m/m+C N.                       (LR4)

This includes every actual success in the nonmatching final K-pass
and all earlier scaled passes. It is neither a semigroup price nor
a matching approximation. Unlike a full recursive parent compiler
out to N, it has only P_m passes and real scan count at most N P_m.
For comparisons, C<=W+B and B<=N P_m therefore imply

    W+C+B <=4N A_m/m+2N P_m+C'N.                     (LR5)

Taking the ordinary finite Pratt word on m gives A_m/m=O(log^2 m)
and P_m=O(log^2 m). Since log m=O(log(2d)), both moves AND actual
comparisons/scans of the exact K-acquisition are

    O(N log^2(2+R/K)).                                (LR6)

The bound is independent of N/K. The fixed word depends on N only
through deleting truly vacuous gaps. The references and actual local
rank sets are used for analysis, not to choose the executed word.
Initial R-scale localization is still a paid hypothesis.

## LR4. Scope for the full-word construction

LR6 strengthens the earlier localized anchor acquisition by paying
the scans as well as moves. It can replace any genuine direct
K-request at an exponential checkpoint, while preserving that
request's exact output, so later original main checkpoints remain
unchanged. The resulting word need not be matching; compiling it
again may restore matching but would lose the short scan bound.

This does not by itself improve the final asymptotic order: a full
construction must still produce the successive localization scales
and jointly pay its cross-residue mixers. In particular, treating
all requested anchors as independently reaching new scale K would
be false. Research continues with the complete same-input history.

## LR5. Independent normalization checks

A fresh literal check enumerated every input permutation through
length7 and 5,000 random length8 inputs. Across 69,406 distinct
(actual input,K) cases, the summed runner-square displacement obeyed
K^2 Q_local<=4Q_global. The all-size theorem is the rearrangement
and Minkowski proof LR1--2, rather than finite extrapolation.
