# Global inversion-degree entropy has only logarithmic outside-rank regeneration

2026-10-19 root positive derivation, ongoing research. This is a common
actual-history budget; its success weights are not bounded below by a
constant, so it is not a new unweighted Shellsort complexity upper.
No Lean verification or external priority claim. No frozen artifacts ran.

Use the inversion graph whose VERTICES ARE FIXED NUMERIC KEY LABELS,
not fixed physical sites. Let d_a be the number of ordinary inversions
involving key a and put H(x)=sum_a log(1+d_a). This entropy can increase
under a complete ordinary gap pass. Its positive production, however,
has the following sharper actual outside-rank source.

For a true inverted exchange of a>b at physical i<j, let ell,k,h count
the physically internal keys below b, between b and a, and above a.
Let p,q count the numeric-intermediate keys physically left of i and
right of j. Write o=p+q=a-b-1-k. Keys numerically outside [b,a] and
physically outside [i,j] contribute the same common amount C to both
endpoint degrees. Direct pair counting gives EXACTLY

    d_a =C+ell+k+1+q,      d_b =C+h+k+1+p,
    d'_a=C+h+q,            d'_b=C+ell+p.                 (DE1)

Every physically internal numeric-intermediate key c has d'_c=d_c-2;
all other nonendpoint degrees remain unchanged. Thus the change is a
two-endpoint load redistribution plus true deletions, not arbitrary
degree changes of the whole graph.

First remove k+1 from each endpoint degree. The reduced degree factors
are C+1+ell+q and C+1+h+p. Redistributing ell,h then produces factors
C+1+h+q and C+1+ell+p. The ratio of final to reduced products is

    [(C+1+h+q)/(C+1+h+p)]
       *[(C+1+ell+p)/(C+1+ell+q)] <= 1+o.              (DE2)

Indeed if q>=p the second factor is <=1 and the first is <=1+q-p;
the other case is symmetric. Consequently, with the REAL pre-exchange
degrees, the entropy drop satisfies

    H(before)-H(after)
      >= (k+1)[1/(d_a+1)+1/(d_b+1)]
          + sum_(internal b<c<a) log[(d_c+1)/(d_c-1)]
          - log(1+o).                                  (DE3)

The removed endpoint logarithms are at least (k+1)/(d+1), by
-log(1-u)>=u. Internal terms have d_c>=2 and are well-defined.
These formulae hold for every inverted exchange, regardless of gap,
held orders, or whether complete insertion is currently at a microstate.

For ANY actual inversion-exchange history, summing DE3 gives one
global ledger. For a full sort its final entropy is zero and
H(entry)<=N log N, so

    sum_successes (k+1)[1/(d_a+1)+1/(d_b+1)]
      + sum_successes sum_(internal b<c<a)
                    log[(d_c+1)/(d_c-1)]
        <= N log N + sum_successes log(1+o).            (DE4)

The sum on the right only charges nonunit numerical exchanges, and
in fact only their numeric-intermediate keys OUTSIDE the physical
exchange interval. It is at most sum log(delta), delta=a-b, but can
be substantially smaller when the actual inside-rank refund is large.
No independent input or rank-wise maximum appears in this inequality.

For unit numerical span, k=o=0 and the entropy drops by exactly
log[(d_a+1)/d_a]+log[(d_b+1)/d_b]. For a real example of production,
x=(1,2,...,2t+1,0), gap t+1, has exactly one successful complete-pass
exchange, of span t+1. Its two endpoint degrees change from (1,2t+1)
to (t,t). Entropy production is log[(t+1)/4], of logarithmic size.
Thus ordinary global H is not a silently monotone stock.

DE4 pays true shallow-INVERSION-DEGREE traffic and every internal
deletion with a positive amount. It does NOT pay each deep unit action
by one: its endpoint weights can be O(1/N). These degrees are also not
the fixed-physical-cut depths in the earlier cut entropy notes. A useful
unweighted bound still requires a proved sparse-support/Gray/transport
mechanism converting the degree-weighted ledger into actual counts,
or a different signed potential with a genuine access inequality.
The logarithmic production alone must not be promoted to
W<=O(N log N)+O(sum log(delta)); that assertion is unproved.

Fresh independent pure companion scratch_root_oct19_degree_entropy.py:
6,382 actual inverted exchanges, all permutations through N6 and random
ordinary N10/20/40. All exact endpoint and middle degree identities and
the INTEGER product inequality DE2 pass; floating logs only calibrate
the derived bound and are not used as its proof. Terminal exit0.
This tool is not a final-order result; research and the goal remain active.
