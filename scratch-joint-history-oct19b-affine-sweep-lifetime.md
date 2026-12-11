# Same-input lifetime calibration for the genuine residue sweep

2026-10-19. Unregistered continuing construction work. This is an exact
ordinary-history diagnostic, not an ALL-input upper, and the use of affine
permutations is already present in older pressure tools. No old checker or
registered artifact was replayed or modified.

## AS1. A literal pressure input and its finite ordinary meaning

For q=2^J define, on all integer physical sites,

    X(qk+r)=qk-(q-1)r,       0<=r<q.

The residues X(r) mod q equal r, so X is a bijection of the integers and
X(i+q)=X(i)+q. It genuinely holds q. For r<q-1,

    X(qk+r+q+1)-X(qk+r)=1,

and at the wrap the difference is 2q+(q-1)^2>0. Thus it also genuinely
holds q+1. This is the common initial entry of the root's actual SR word.

Let a finite matching word have total gap length T=sum g. An output or
successful comparator at distance more than T from both ends of a finite
restriction depends only on that restriction's original keys. This is
the usual finite backward light cone of the actual fixed comparator
network; every one of these passes is matching because it has its true
retained 2g and 3g parents. Rank normalization preserves all comparisons.
Consequently long finite restrictions of X, rank normalized once at
entry, have the same interior complete history. The limiting ordinary
successful-move density is exactly the periodic density computed below.
This claim is for each fixed q and fixed SR word before taking N large;
it does not suppress a growing-q boundary term in a uniform estimate.

## AS2. An exact q-slot implementation

Store x_r=X(r). For a positive gap g put

    s=(r+g) mod q,       b=floor((r+g)/q).

The actual comparator is inverted precisely when x_r>x_s+bq. All
successful edges are disjoint, including their translated copies. For
each success update

    x'_r=x_s+bq,         x'_s=x_r-bq.

This is simultaneous on the old x. Distinct residues modulo q and the
sum of the q stored entries are preserved. If a pass has a_q successful
edges per period, its ordinary limiting fee is a_q/q per physical site.
The implementation checks endpoint disjointness at every actual pass.

The constructor itself is freshly evaluated from the exact Apéry vector
of <q,q+1>. For residue r it buys the least positive representative g
with 2g and 3g already held, and updates

    w'_u=min(w_u, g+w_((u-g) mod q)).

Since 2g is held, there is no missing k>=2 term in this update. No
ordinary cost is inferred from this arithmetic update alone.

## AS3. One input across all actual levels

The new standalone script `scratch_joint_history_oct19b_affine_sweep.py`
records the complete genuine word on this one source. Results are:

| q | passes | output conductor/q | W/N | W/(N log2 q) |
|---:|---:|---:|---:|---:|
| 32 | 28 | .656250 | 3.718750 | .743750 |
| 128 | 115 | .781250 | 5.773438 | .824777 |
| 512 | 465 | .757813 | 9.476563 | 1.052951 |
| 2048 | 1862 | .775391 | 11.477539 | 1.043413 |
| 8192 | 7451 | .777832 | 14.593628 | 1.122587 |

For q8192 the successive valuation-level fees divided by N are

    .5, .75, 1, .5, 1, 1, .9375, 1.0078125,
    1.646484375, 1.6201171875, 1.7841796875,
    1.44482421875, 1.4027099609375.

These are fees at the SAME successive input checkpoints. They do not
justify summing independently maximized root and child odd phases, and
they do not prove a uniform per-level constant. The observed shared
lifetime is useful positive design calibration, with the decisive
ALL-input coupling still open.

The separate fresh finite ordinary probe
`scratch_joint_history_oct19b_residue_sweep_lifetimes.py` constructs
linear extensions of the exact entry poset and makes only adjacent
numeric-label swaps between incomparable physical sites. It checks the
entry orders and actual matching endpoints, and records key-touch
quantiles and exact quadratic-displacement drops. It is exploratory,
not a replacement for an ALL-input proof or for the root's paid finite
transfer.

## AS4. What this does not discharge

The entire acquired child semigroup must remain in a prospective
lifetime proof. A small conductor or a small ratio of maximum to minimum
odd-phase gaps alone does not exclude the earlier genuine hard Gray
bicliques. The fixed-window phase notes already expose that boundary.
Nor may the q-periodic source family be substituted for all ordinary
inputs: the registered rank-path/critical-cycle bridges permit larger
periods and require their own paid passage to finite arrays.

The current target remains a shared actual service inequality for the
whole SR word, or a modified paid word with such an inequality. The
arithmetic conductor and this same-input diagnostic are supporting
tools, not a completion criterion.

## AS5. Two acquisition checks which narrow the constructive route

The script `scratch_joint_history_oct19b_fundamental_package.py` freshly
chooses, at each actual semigroup checkpoint, the fundamental acquisition
with largest genus decrease. To reach conductor <=q^1.35 from <q,q+1>,
q=32,64,128,256,512,1024,2048 required respectively

    9, 15, 18, 23, 31, 35, 43

one-scan passes. Their current interval-packing move certificates are
respectively

    4.48485, 7.47386, 9, 11.48640, 15.49735, 17.48637, 21.49639.

The certificates use exactly the actual held intervals around each
selected fundamental gap, with no free reference acquisition. Nearly
every selected gap retains price one half. These finite numbers establish
no lower bound, but provide no evidence that simply replacing the SR
priority by independent largest-genus-drop choices shares the missing
lifetime stock. No large parameter search or asymptotic claim follows.

Also, the tentative conductor sharpening c<=R cannot be inferred from
an even-child completion followed by ARBITRARY odd-residue order. For
q16,R17, first complete exactly twice SR(8,17). Then visit odd residues

    7,9,3,11,1,15,5,13.

The actual least-fundamental odd word is

    23,25,19,11,15,21,13,

and its exact output conductor is21>R. This does not contradict the
proved O(R log q) postcondition or any Gray-order assertion. It only
prevents discarding the real Gray prefix while attempting that stronger
arithmetic induction.
