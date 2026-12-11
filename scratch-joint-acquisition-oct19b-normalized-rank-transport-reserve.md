# A normalized rank transport reserve on real fixed-role components

2026-10-19. Constructive auxiliary reserve for a genuine fixed-role bank. It is not a move bound for the whole bank or Shellsort. The counterexample scopes at the end are essential. No frozen registered verifier is run.

Suppose one actual history has fixed physical source slots S and sink slots T, every real success exchanging source value A with sink value B<A. Thus source values decrease and sink values increase. The paid sumset bank or a macroband gives this setup; its acquisition is separate.

Choose any FIXED partition of physical slots into groups C such that no actual success in the whole history crosses between groups. The groups can be entry inversion-graph components. More strongly, for analysis they can be the connected components of the final actual success graph: this partition may depend on the whole realized history, but it does not modify the algorithm or reset the potential. Each group's original key set is conserved throughout that history.

In a group C of size n>=2, relabel its conserved keys by relative ranks 0,...,n-1. Source and sink populations need not be equal. For each cut v=1,...,n-1 let

    a_C(v)=#{source slots in C with current rank >=v},
    b_C(v)=#{sink slots in C with current rank <v},
    m_C(v)=min(a_C(v),b_C(v)),
    s_C(v)=min(v,n-v).

Define

    Psi_C = sum_(v=1)^(n-1) m_C(v)/s_C(v),
    Psi = sum_C Psi_C.                                            (NR1)

Since b_C(v)<=v and a_C(v)<=n-v, m_C(v)<=s_C(v). Hence

    0<=Psi_C<=n-1,    0<=Psi<=number of slots.                      (NR2)

No vertical pairing, contiguity of C in physical or numeric order, retained-image distribution, or uniform fiber is assumed.

## Exact real decrease

For a successful gate in C, let its relative ranks be A>B. At every cut B<v<=A, the source's high indicator and sink's low indicator both disappear. Thus both a_C(v) and b_C(v) decrease by exactly one and so does m_C(v). At other cuts neither count changes. Therefore

    Psi_before-Psi_after = sum_(v=B+1)^A 1/s_C(v).                 (NR3)

This identity is pathwise and additive for a simultaneous matching as well: if several real successes cross one cut, both counts decrease by their number. It avoids the nonadditive harmonic-population batch correction of the variational field. Telescoping gives

    sum_actual_gates sum_(v=B+1)^A 1/s_C(v) <= number of slots.     (NR4)

The lower bound 1/s_C(v)>=2/n shows that gates whose relative rank span is at least epsilon*n have a genuine O(n/epsilon) whole-history bill in C. Small relative spans are not paid at unit rate.

The formula is also a separable weighted transport potential. Since a_C(v)-b_C(v)=|S intersect C|-v is constant, min(a,b)=(a+b-|S intersect C|-v|)/2. Thus NR1 differs by a constant from one half of a weighted sum of source ranks minus the same weighted sum of sink ranks. This explains its exact matching additivity.

## Vertically held balanced full bank

For the full q-column bank with L_i<R_i and relative ranks 0,...,2q-1, the global version has an improved initial bound Psi<=q. If v<=q, every R<v has its paired L<v, so 2 b(v)<=v. If v>=q, every L>=v has its paired R>=v, so 2 a(v)<=2q-v. Consequently m(v)<=s(v)/2 and each summand is at most 1/2. The weaker NR2 suffices when components do not contain the vertical mates.

On the q=128 negative harmonic-V witness stored by root, the full-bank reserve has entry value 20.04830103399692 and sum of actual separate-color decreases 199.37399428324272. The candidate V has total decrease -16.52089117600633 there, so this reserve would offset that particular negative example with coefficient greater than 0.082864. This numerical observation is not a combined-potential theorem.

## Why global normalization is insufficient

A fixed coefficient times the full-bank reserve cannot be assumed to repair every local negative-drift pattern. Rank- and spatially ordered disjoint copies of a fixed-size negative pattern retain their local variational deficit, whereas central copies receive the global weight 1/Theta(q) per numeric cut. Their reserve drift is suppressed as the surrounding number of copies grows. Local normalization by conserved components avoids this particular obstruction.

Components can still be joined by one or a few successful bridges, making the relative rank normalization much coarser. Splitting a group and renormalizing later can increase Psi and is NOT a free potential reset. A future proof must charge every such increase, for example through actual coalescing edges or a weighted hierarchical cover. The existing coalescing-success O(N log N) bill does not automatically imply that all renormalization costs have that bound.

The final-success-component variant is an analysis partition frozen from time zero. It does not dynamically split or merge, so NR1--NR4 stay exact; it also does not eliminate a genuine giant component. This reserve is a possible additional rankprofile bank, not a solution of the remaining large-context service problem.

For a randomized color schedule, that final partition depends on the future schedule. Its pathwise identities cannot be inserted as though the partition were independent of the next random color. Another counterfactual color can have a success crossing the realized final partition. A conditional next-color generator can safely use entry inversion components, or another partition already known to be closed under all remaining possible inverse edges. Alternatively one needs a uniform theorem valid jointly for all such partitions; no anticipatory conditioning is free.

Fresh check scratch_joint_acquisition_oct19b_normalized_rank_check.py replayed 180 actual macroband histories, with 1,860 successes and 5,752 frozen final components, verifying NR3 at every success and NR2 at entry. The largest active component had size 43. Zero failures; no frozen registered module was imported.

## NR5. Arbitrary fixed physical groups with entry numeric cuts

Conservation can be removed if the cuts are frozen at entry instead of being the current group's relative ranks. Take ANY fixed set C of physical source/sink slots, with n entry keys sorted z_0<...<z_(n-1). For v=1,...,n-1 choose a fixed numeric cut tau_v with exactly v entry keys below it. Set

    a_C(v,t)=#{C source slots with current value >=tau_v},
    b_C(v,t)=#{C sink slots with current value <tau_v},
    Psi_C(t)=sum_v min(a_C(v,t),b_C(v,t))/min(v,n-v).

At entry the same count bound gives Psi_C(0)<=n-1. At every real fixed-role success, source values can only decrease and sink values can only increase. Thus every a_C and b_C separately is nonincreasing, even if the other endpoint is OUTSIDE C and foreign keys enter C. Consequently this potential is nonincreasing on the whole actual history for arbitrary physical groups. It has no external-update injection.

For a gate whose two endpoints lie in C, both counts decrease at precisely those fixed cuts tau_v between its new source key B and old source key A; its exact decrease is sum_(B<tau_v<=A) 1/min(v,n-v). A one-endpoint external gate has a nonnegative decrease but need not lower the minimum even when one of its two counts drops. These are direct monotonicity statements and do not require a closed component.

For a family of fixed groups in which each physical slot occurs at most r times, the total initial bank is at most r times the number of slots and every real external update remains favorable. In particular, a fixed hierarchy of row-index windows costs only one linear bank per level. This is a legal whole-history stock, not a reset at every window visit.

The remaining admission issue is real: current keys at both endpoints may be foreign to C and lie inside a gap between successive entry cuts. A successful internal swap can then cross no entry cut and consume zero of this stock. Source/sink monotonicity does ensure B and A lie inside the entry range of C for an internal gate (A is at most its source's entry value; B is at least its sink's entry value), but that does not prevent this entry-cut gap. Future proofs must pay these unresolved within-gap events or import contexts; replacing entry cuts by freshly reranked current keys would destroy the external monotonicity just proved.

The checker was extended to NR5: a fresh run covered 180 histories, 1,849 successes, 900 arbitrary open physical groups and 3,344 one-endpoint external updates. It checked monotonicity at every update and the exact fixed-cut drop at every internal gate, with zero failures. The extra random groups change the subsequent random stream relative to the earlier closed-component-only run; both counts describe actual separate completed runs.

## NR6. Paying for every newly imported reference key

The entry-gap issue can be removed with a paid dynamic reference set, although this still gives no unit move admission. Keep C fixed physically and maintain Z_C, the set of all numeric keys that have ever occupied C. Initially this is its entry key set. Before an external gate first imports a new key z, insert z into Z_C and rebuild the reference rank cuts at the sorted keys of Z_C; use the same normalizer min(v,|Z_C|-v). All current keys in C belong to Z_C.

Insertion increases the stock by at most ONE. To see this, every previous interior cut survives. If the new key is below that cut, its old rank v becomes v+1 and the reference size n becomes n+1, so min(v+1,n-v)>=min(v,n-v). If the new key is above it, the new normalizer is min(v,n+1-v), again at least the old one. Its population numerator has not changed during insertion, so every old summand decreases or stays fixed. There is exactly one new interior cut. At that cut the numerator is at most both the number of reference keys below and the number above, because every current key belongs to the reference set. Its summand is therefore at most one. The new-key insertion need not be conflated with the real external comparison, whose change is subsequently nonpositive by NR5.

It follows that for arbitrary actual history, with these explicitly paid refinements,

    sum real decreases of Psi_C <= |Z_C(final)|.                  (NR6)

The right side counts DISTINCT group/key visits, rather than the number of external comparisons or total repeated visits. For a family of fixed physical groups the budget is the sum of these distinct memberships. This is a true same-history ledger; it does not assume independent imports or rerank current keys for free.

Every internal success now crosses at least one reference cut, since its two endpoint keys are already in Z_C. Its exact decrease remains the weighted sum in NR3 with these reference cuts. The smallest possible weight is only 2/|Z_C|, so eliminating zero-cut events does not turn NR6 into a constant charge for every success. A final service theorem still needs actual rank-span mixing or a way to share the distinct-membership bill across useful groups.

Fresh NR6 extension replayed the same 180 histories and 900 arbitrary physical groups, including 2,565 first-import reference insertions. Each insertion increased the stock by at most one; each subsequent real update was nonincreasing; every internal gate crossed a reference cut with its exact weighted decrease; and the cumulative real decrease was bounded by the final reference-set size. Zero failures.
