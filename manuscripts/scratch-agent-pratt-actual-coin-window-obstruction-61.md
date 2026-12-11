# Two actual obstacles to coin-window partner reuse and source cancellation

2026-10-11. Independent actual counterexamples. Frozen files and shared
manuscript unchanged. This note uses the existing ordinary inversion
episode transfer rules; it does not introduce another general lineage
ledger or claim a matching uptake upper.

The canonical-face circuit gives one fixed final coin stock per wire,
but actual ranks are routed between those wires by nongreen comparisons.
The following actual events show why wire-local monotonicity and total
survival of backward-born stock do not close reuse.

## A wire can reverse rank direction in one unchanged coin window

At h=243, wire 4 begins at physical position 2587. Its initial canonical
face is {1024}, and its final face is {512,648,768,1152}. All of that
wire's Green steps have finished by q=512, after which its fixed physical
slot is 531. It takes no Green step between phases 384 and 288.

Nevertheless its actual ranks change in both directions:

| q | actual successful gate | actual endpoint ranks | left,right wire labels | rank on wire 4 |
|---:|---|---|---|---|
| 384 | 531,915 | 4,0 | 4,0 | 4 -> 0 |
| 288 | 243,531 | 5,0 | 5,4 | 0 -> 5 |

Both are actual nongreen successes, with distinct partners. At the first
gate wire 4 receives a lower rank from the right; at the second it
receives a higher rank from the left. The same canonical membership
window therefore supports partner exchanges with opposite rank directions.
A monotone actual-rank path on that fixed wire cannot pay all contacts.
This does not exclude a proof splitting incoming/outgoing flux or tracking
the actual token lineage across wires; it shows that such extra structure
is necessary.

## Some actual backward-born terminal inversions are later consumed

Use the full-root final-slot order from
`scratch-agent-pratt-final-slot-source-61.md`. At h=1024 there are exactly
two successful nongreen comparators backward in that order. They create
22 ordinary inversion episodes. Of those episodes, 12 are later killed
by forward comparisons and 10 survive to the terminal phase.

One exact episode begins at

* q=1944, physical endpoints 9445,11389;
* actual ranks 94,78;
* its newly born ordinary inversion pair is (83,78).

The episode is later killed at

* q=1458, physical endpoints 7180,8638;
* actual ranks 83,41.

The death is collateral: (83,78) is an intermediate-rank inversion killed
by swapping 83 with 41, rather than the comparator's direct pair (83,41).
There are no zero-net episode transfers among these 22 source-born
episodes at this particular input. All 12 deaths are collateral; none
is a direct endpoint-pair death.

Thus subtracting all terminal-backward stock as if it necessarily
survived would discard genuinely consumed stock. Conversely these
collateral deaths do not themselves establish 12 additional comparator
costs: a forward success may kill many inversion episodes at once.
A useful uptake bound must distinguish the comparison's direct payment
from collateral dissipation and credit the 10 terminal survivors.

The absence of direct source-episode deaths in this case is a finite
observation, not a universal theorem. The larger h=59049 diagnostic also
found only collateral deaths, with nonzero zero-net transfers, but this
note does not register that observation as a proved architecture rule.

## Independent execution audit and unresolved obstacle

`verify_agent_pratt_actual_coin_window_obstruction_61.py` uses the frozen
actual orbit and Green-wire interfaces. It replays the h=243 matching-first
schedule, checks both gates against actual phase outputs, and confirms
wire 4 has no Green step in the intervening window. It separately follows
only source-born final-order inversion episodes at h=1024 under the
existing transfer rules, verifies each surviving episode is an actual
inversion after every nongreen success, checks every phase against the
original trajectory, and asserts the precise birth and collateral death.
The verifier passes.

No monotone partner-reuse upper, universal prohibition of direct source
uptake, static-source infinite-family counterexample, or actual closed
recurrence has been proved. The concrete remaining obstacle is that
fixed coin memberships belong to wires while actual rank intervals move
between wires, and genuinely consumed inversion stock can disappear as
collateral rather than correspond one-for-one to comparator costs.
