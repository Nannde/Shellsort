# Arbitrary-order matching is not descending-equivalent

For `N=12`, take the distinct gap word

```
  8, 6, 4, 2, 5, 3, 1.
```

Track the prefix additive closure `S` (truncated below 12). At each inserted
gap `q`, `q` is absent from `S`, and every in-range `2q,3q` is already in
`S`:

* `8,6` are vacuous (`2q>=12`);
* `4` has `2q=8` (and `3q=12` out of range);
* `2` has `4,6`;
* `5` has `10=4+6` and `3q=15` out of range;
* `3` has `6,9=4+5`;
* `1` has `2,3`.

Thus this arbitrary-order word satisfies the all-input matching criterion at
every pass. Its mandatory budget is
`(12-8)+(12-6)+(12-4)+(12-2)+(12-5)+(12-3)+(12-1)=55`.

Sorting the same selected gaps descending gives
`8,6,5,4,3,2,1`. At gap `5`, the larger-gap prefix semigroup contains `8`
and `6` but not `10`; hence `2q` is absent and the matching criterion fails.
The representation `10=4+6` in the arbitrary order genuinely uses the
smaller gap `4`, which is delayed by descending reordering. Therefore a DP
whose state stores only the semigroup bitmask can optimize cost (future
transitions depend only on the closure), but it cannot be used to assert that
all reachable selected gap sets admit descending order; distinct histories
with the same or related closures must be retained for such a claim.
