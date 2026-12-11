# A common rough word for independently varying tree offsets

2026-10-27 solo continuation. Unregistered, not Lean verified. This is
the actual-state extension of SA beyond a single coefficient per level.
It does not assert that arbitrary permutations have this tree geometry.

## TO1. Independent original parameters at every tree node

Choose k, prescribed centers M_j and radii E_j as in SA, and a root
translation T_(0,0). At every node(j,r), 0<=r<2^j, choose INDEPENDENTLY
an odd coefficient c_(j,r) with ||c_(j,r)|-M_j|<=2E_j. Set a=2^j and
define the two child translations by

    T_(j+1,r)   =T_(j,r)-a(c_(j,r)-1)/2,
    T_(j+1,r+a) =T_(j,r)+a(c_(j,r)-1)/2.           TO1

Thus their average is the original parent translation, and their
normalized separation is c_(j,r). Define the actual original integer
key-position map, period q=2^k, by

    P(m)=m+T_(k,m modq).

It is a bijection. Inductively r+T_(j,r) gives distinct residues modulo
2^j. Child physical residues reduce to their parent's residue modulo a,
and their difference modulo2a is a*c_(j,r), which is odd times a. Thus
each parent splits into exactly the two distinct child residues. At the
leaf level P is a permutation of residues modulo q, with integer lifts.

There are q-1 independently chosen coefficients, rather than k shared
ones in SA. In particular even with exact magnitudes this includes2^(q-1)
sign assignments. Parameters generate original states; the sorting word
does not read any of these choices or make per-node decisions.

## TO2. One fixed stage simultaneously normalizes all actual nodes

Use exactly the SA2 word, in decreasing j. The inductive state at entry
to level j is

    P_current(m)=m+T_(j+1,m mod2^(j+1)).            TO2a

The premise is true at the original leaf level. For a particular parent
r modulo a, the keys r+a(2n+s) have positions

    r+2an+T_(j+1,r),                    s=0,
    r+2an+a+T_(j+1,r+a),                s=1.

They exhaust one PHYSICAL a-chain. Distinct parent nodes exhaust
distinct such chains, by the proven residue bijection. After translating
and dividing by a this is the real two-chain map (2n,2n+c_(j,r)).

The common scaled SA stage acts separately on all these physical chains,
with the SAME prescribed gap choices. Its coarse step has true double
and triple orders in EVERY chain; its fixed cleanup establishes c'=1
in EVERY chain despite independent signs/errors. The two child offsets
change by equal and opposite amounts throughout, since every active
infinite matching swaps one key of each child. Their average remains
T_(j,r), and c'=1 says that their final offsets are equal. Thus both
are exactly T_(j,r), giving

    P_after_level_j(m)=m+T_(j,m mod2^j).            TO2b

This is an equality of the entire actual position map, not a statement
only about its averages or a collection of separately optimized nodes.
It supplies the next level's inductive entry. At the root the output
is the increasing translation m+T_(0,0).

This proves that the higher-order normalization can be genuinely acquired
by the fixed word even when offsets vary independently across all lower
residue branches. SA's common-per-level coefficient was unnecessary.

## TO3. Uniform finite-array costs and ordinary perturbations

If |T_(0,0)|<=Tmax, the original raw values have displacement bound

    D=Tmax+(1/2)sum_j 2^j(M_j+2E_j+1).

Every leaf translation is within this bound by TO1, and inverse values
have the same displacement bound. Use an integer ceiling for D if desired.
Let p=sum_j[1+ceil(log3(2E_j+4))]. RC3's locality and boundary accounting
applies without any finite matching assertion. Restrict the inverse map
to [0,N), rank-standardize, execute the common word and final gap1:

    W <= Np/2+8D^2(p+1)^2,
    scans <= N(p+1), C<=W+scans.                    TO3

All constants are independent of the q-1 actual node choices. With fixed
E, centers M_j=3^(k-j), radii truncated as in SA, and Tmax=O_E(3^k),
one has p=O_E(k), D=O_E(3^k). For N>=C_E(k+1)^2 9^k this is
O_E(Nk) TOTAL on this whole original tree class. The same word also has
the SA5 paid extension to nearby ordinary inputs in numeric-label rank
distance; no new distance theorem is claimed.

The restriction still matters: original numeric rank classes must map
to physical dyadic residue classes as in TO1. An arbitrary q-sorted
array does NOT satisfy this. Obtaining q-order only sorts the keys
already in those chains and does not force their numeric residues.
Nothing here supplies that rank-allocation property for a general input.
This is the precise next all-input interface, not a free acquired premise.

## Fresh complete-history verification

scratch_root_oct27_tree_offset_collapse.py samples each node's coefficient
independently. For216profiles through k9 it verifies the residue bijection,
all actual parents, and equality to the PREDETERMINED parent offsets after
every level, with196656level/site checks. Fifteen actual finite histories
of length20000 pay836594moves including terminal cleanup and check2089316
raw finite/interior equalities. The word is shared across all choices at
each fixed prescribed profile. All commands completed successfully.

These checks support the algebraic TO1--3 proof. They do not prove that
the class covers all permutations, or give a matching worst-case bound
for unrestricted Shellsort schedules. Main goal remains active.
