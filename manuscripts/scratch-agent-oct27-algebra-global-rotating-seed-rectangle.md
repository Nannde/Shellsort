# Rotating residue seed rows with real complete matching parents

2026-10-27. New positive seed-prefix option for RS/VS. This is a complete
input-independent legal module. It changes the fixed-coefficient SS5
rectangle; no lower ordinary fee or improved final order is asserted.
Inverse-three lineages themselves are already present in older PM work;
this note's scope is their explicit same-H seed-grid parent realization.

## RT1. A whole seed collection before valuation cleanup

LetH=2^h,B=2^b,C=BH withH-order andoldtailC ACTUALLY held. Pick any fixed
odd coefficientc_top moduloH. Processq=B/2,B/4,...,1. The first row uses
c_q=c_top; every subsequent row uses

    c_q=3^(-1)c_(2q) moduloH.

Forv=h-1,...,0 define

    r_(q,v)=(c_q2^v modH) in{1,...,H-1},
    g_(q,v)=qH+r_(q,v),

and execute its complete insertion pass. Skip vacuous/held gaps only.
Every chosen residue has valuationv, so each row visits all valuations
once. This is a deterministic finite word fromH,B,c_top before any input.

## RT2. True positive parent identities, including top boundaries

At a fixedq andv<h-1, twice the current residue is the current row's
higher-valuation residuer' pluskH, wherek is0 or1. Thus

    2g_(q,v)=g_(q,v+1)+(q+k)H.                            (RT1)

The higher-v gap has really completed. Atv=h-1,2r=H, so2g is a positive
multiple ofH and is already held.

For every nonfirstq-row,3r_(q,v)=r_(2q,v)+jH forj in{0,1,2}. Therefore

    3g_(q,v)=g_(2q,v)+(q+j)H.                            (RT2)

The previous row's same-v gap has really completed. At the first row,
3g>=3BH/2>=C, so its3-parent belongs to the true oldtail; no fictitious
previous-row residue choice is needed. RT1/RT2 prove every actual pass
matching on the same ordinary current state. The gaps remain>=H.
All scans and comparisons are literal. The safe seed module cost is
O(Nh(1+b)) in each of moves, comparisons and scans; there arehb requests.

At the finalq1 row allf_v=H+r_(1,v) are held. These are a legitimate VS
seed table. Now process the general valuation stages, higher first, with
any fixed prescribed residue order and actualq1 closure. VS2 uses these
already acquired seeds to supply3g and2g+h, while the completed higher
stages supply the higher-valuation summands. This means the entire seed
collection is legally PREACQUIRED before the general stages, unlike a
naive arbitrary rough seed preacquisition lacking2parents.

The final seed table has one common coefficientc_final across valuations,
but that coefficient ROTATES between physicalq-rows. It is not the old
constant3d grid. An adversary can choose another input, so destroying one
fixed bit-reversal trajectory would not establish an all-input fee.

## RT3. Cross-row aliases and honest remaining task

These residues follow an inverse-three orbit inZ/H; the orbit may be short
at small conductors. No independence ofq-rows or characters is asserted.
The older PM phase-alias warning still applies if one tries to regard
normalization carries as independent random branches. All chosen rows
are deterministic and their actual ordinary rank traffic remains to pay.
RG5 applies inside a row because valuations strictly descend and actual
passes match, but cannot reset its singleton supports for free acrossq.

A useful next target is a real joint packet/endpoint budget exploiting
RT1/RT2's rotating locations, or a paid change ofc between macroblocks
that creates true fresh root choices. Whole TOTAL cannot improve merely
by reducing moves here, since its hb full pass scans remain present.
RS5 requires a genuinely smaller-support replacement or another complete
architecture with its comparisons/scans fully counted.
