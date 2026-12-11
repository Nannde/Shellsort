# A bounded-degree actual fold can amplify a single short cross-packet edge

2026-10-28. Boundary for the new induced-packet support witness proposed
by the global agent. Removing outside carriers is valid and useful,
but does not make the UNSIGNED refinement refund payable by the number
or original-rank span of cross-child swaps. The exact signed HR9 surplus
must still be retained. This is not a lower bound on optimal Shellsort.

## RA1. An explicit ordinary input with true 4-order

For even k>=2 define the permutation of 1,...,k

    P_k = (2, 4,1, 6,3, ..., k,k-3, k-1).

For k=2 the middle list is empty. Its inversion graph is exactly the
path with vertex order

    2,1,4,3,6,5,...,k,k-1.

Indeed its inverted pairs are (2,1), and (v,v-3),(v,v-1) for even
v=4,...,k. There are k-1 edges. At every physical site i, with indices
starting at one, |P_k(i)-i|<=2.

Start with P_k followed by k+P_k, then exchange the last key of the low
block, k-1, with the first key of the high block, k+2. Denote the result
by x on n=2k sites. Equivalently,

    x = (P_k without its last key, k+2, k-1,
         k+P_k without its first key).

The low and high induced inversion graphs remain their original paths.
There is exactly ONE cross-child inversion, (k+2,k-1), of original rank
span 3. It joins the two path endpoints, so the full inversion graph is
a single path, with maximum degree exactly 2. The two exchanged keys
now have displacements +2 and -2; all others keep theirs. Therefore x
holds every gap g>=4: x(i+g)-x(i)>=g-4>=0, and distinctness makes the
inequality strict. In particular 4-order is a genuine entry property.

The completely executed fixed word (4,1) sorts this SAME original
ordinary input. Its 4-pass is inert but has its real comparisons and
scans; the 1-pass performs exactly n-1 successful shifts. No analytical
packet restriction is executed as a numerical sort.

## RA2. Balanced refinement refund versus actual coarse transport

Take parent packet I={1,...,2k}, with singleton origin supports before
the 1-pass. This example has no outside carriers, so full-component and
induced-I-component support witnesses coincide. The actual inversion
graph is connected; its analytical whole-fold union gives every named
key all 2k origins. The potential increase is exactly n log_2 n.

Now restrict to the two balanced, contiguous original-rank children
{1,...,k} and {k+1,...,2k}. Every key's support shrinks from 2k to k,
so the exact HR2 refund is

    R = n,
    cross-child actual moves = 1,
    sum of cross-child original-rank spans = 3.       (RA1)

These identities hold for arbitrarily large even k, with the uniform
true colour parameter B=4 and degree bound U=2. Hence there is no bound

    R <= C(B,U) * (cross moves + cross rank span)

with finite C(4,2), even for one actual fold, one balanced split, and
the reduced induced-packet witness. They also disprove a charge by
cross-child Q-drop alone, since that drop is exactly 2*1*3=6.

This does NOT disprove a bound containing an additional O(n) allowance,
a bound averaged over a prescribed common random rank offset, or a
small SIGNED net over a particular entire word. It only identifies why
raw refunds cannot be assigned solely to the physical cross-child
events that connected large internal components.

## RA3. The exact signed ledger already contains the compensating surplus

At the selected 1-pass all entry supports are distinct singletons, so
the OD colour-overlap debt D is zero. With U=2 and E=n-1, the actual
HR8 surplus is

    S = n log_2 n - (n-1).

After refinement the final potential is n log_2 k. Thus HR9 gives

    (Psi_final + R + D - S)/2
       = [n log_2 k+n-n log_2 n+n-1]/2
       = (n-1)/2 = E/U.

The large raw refund is therefore not new unpaid work in this example:
the pass's over-union had already created even larger surplus. Dropping
S and then trying to recover R from the sole cross-child swap loses
the relevant cancellation. This example strengthens the need for HR9's
signed formulation while leaving the induced-support improvement intact.

The standalone companion verifier constructs the actual array, records
every complete-insertion key pair, checks the path graph and genuine
4-order, and compares the support/refinement and transport identities.
Its finite checks illustrate the formulas; RA1--3 prove the unbounded
family directly.
