# A common fixed word for independent unknown exponent trees

2026-10-27 continued construction. This broadens CK from prescribed
coefficient magnitudes at each level to independent unknown exponents
at EVERY original tree node, retaining an actual low-participation
move bound. No ALL-input acquisition or optimum claim is made.

## UX1. Original class and word choices are independent

Fix k>=1, errorE>=0, and the permitted root translation bound. At node
(j,r),0<=r<2^j, choose independently an exponent0<=d_(j,r)<=k-j,
a sign s_(j,r) in{-1,+1}, and an even delta_(j,r) with |delta|<=2E.
Its coefficient is

    c_(j,r)=s_(j,r)3^d_(j,r)+delta_(j,r).

Use exactly TO's original child-translation recursion

    T_(j+1,r)=T_(j,r)-2^j(c_(j,r)-1)/2,
    T_(j+1,r+2^j)=T_(j,r)+2^j(c_(j,r)-1)/2.

Oddness of every c supplies the true dyadic-residue bijection. The
inverse position map restricted to [0,N), then rank-standardized, is
the ordinary input. This permits different magnitudes at different
nodes of the SAME level, in addition to independent signs and errors.
A prescribed displacement bound is

    D=Tmax+(1/2)sum_(j<k)2^j(3^(k-j)+2E+1)=O_E(3^k)

for Tmax=O_E(3^k). No coefficient, exponent or sign is supplied to
the sorting algorithm or used in choosing a gap.

Choose fixed digit depth h>=1. Define b0 by3^b0>=16(E+1), and
B as the least integer>=2 with B^h>floor(k/2). For every exponent
a>=b0+2, let b(a)=b0+(a-b0 mod2). Write (a-b(a))/2 in baseB and
let t(a) be twice its highest nonzero whole digit block. Thus
t(a)=2u B^s,1<=u<B, and2<=t(a)<=a-b0. Its rough core is
r_(t(a))=(3^t(a)+1)/2.

At physical level j, K=k-j, execute the fixed list

    for a=K down to b0+2:
        2^j r_(t(a))3^(a-t(a))
    then 2^j times descending powers3 strictly below
        3^min(K,b0+1)+2E+1, ending2^j.

Process levels j=k-1 down0. The formal original program may have
O_E(k²) passes, but all targets belong to the same shared rough
dictionary of size at most1+h(B-1). Only its actual participation,
not formal pass count, will enter the main move bound.

## UX2. Why every actual node follows the right exponent automatically

At query exponent a, a node currently having exponent d<a is inert.
Indeed its |c-1| is at most3^(a-1)+2E+1, whereas the requested scalar
gap q_a=(3^a+3^(a-t(a)))/2 is at least3^a/2. Since
3^a/2-3^(a-1)=3^(a-1)/2>2E+1 for a>=b0+2, its true gap order holds.

If its current exponent is exactly a, CK1/CK2 apply with the same
original delta: true2q_a and3q_a parents, a genuinely active matching
pass, and exact update

    s3^a+delta -> -s3^(a-t(a))+delta.

No node has exponent above a: initially d<=K; all previous queries
either were inert or reduced its exponent, and the descending query
list does not skip an integer. Thus all nodes have the actual parent
orders simultaneously. The finite-size matching is provided by BM
when needed; the infinite program itself already is matching.

Along a node's trajectory, t(a) removes the highest nonzero baseB
digit block of a-b(a). Subtracting its even t does not change the
parity-dependent base b. There are at most h such blocks. Therefore
that node is active in at most h queries, irrespective of the number
of earlier inert queries. Its residual exponent is at most b0+1.
The prescribed O_E(1) powers3 cleanup then truly normalizes c to1.
Its entire level has at most h+C_E active passes for that node.

Each active infinite pass swaps one pair of child classes in every
period and moves each key of that parent once. Inactive passes do not
move it. Equal-and-opposite child translations preserve the EXACT
predetermined TO parent mean. Hence after each level the whole actual
position map equals the predetermined original parent-offset map,
and supplies the next level's premise. Induction reaches the increasing
root translation with no independent-stage source selection.

## UX3. A participation version of the boundary compiler

The BM core proof does not require W_A<=pM/2 to be sharp. Suppose its
reference program instead proves that each named infinite original key
participates in at most H successful swaps. Core/core successful shifts
use two core endpoints and are transferred EXACTLY by §345 at actual
pass entries. Therefore, for M=(N-2D)_+,

    W_A<=M H/2.

Every extra BM helper remains inert on the same infinite reference,
so it adds zero core/core work. Every actual compiled finite pass
is matching, so its boundary work is at most e=min(N,2D). The exact
whole-word bound is consequently

    W_compiled <= floor(MH/2)+min(R_E(initial),eT).     UX1

This is a whole actual-history endpoint participation count. It is not
the binary rank-span sum and does not count each threshold independently.

UX2 proves H<=k(h+C_E) for this unknown-exponent tree program. The
rough dictionary uses at most1+h(B-1) cores, so RU gives

    T<= [1+h(B-1)] P(2D)=O_(E,h)(k^(2+1/h)).

All original formal queries and all compilation helpers are included.
Scans are the actual exact sum over those T distinct executed gaps,
and C_key<=W+scans. Thus, for every allowed original node assignment,

    N>=C_(E,h)3^k k^(1+1/h) => W=O_(E,h)(Nk),
    scans,C_key=O_(E,h)(N k^(2+1/h)).                  UX2

This keeps CK's proved resource range while admitting independent
unknown exponents at all q-1 tree nodes. It does not infer that an
arbitrary q-sorted input has this numeric/physical residue structure.
No such all-input class acquisition is supplied by the construction.

## UX4. Fresh reproducible complete histories

Run:

    python scratch-agent-oct27-global-build-unknown-exponents.py

The new checker imports only this task's new mutable implementations,
not old project verifiers or their audits. It writes its own new
unknown-exponents-audit.json. It generates each node's exponent
independently, runs the complete infinite common word, checks every
real double/triple parent, and compares EVERY level endpoint with
the predetermined original parent offsets. Original named-key residues
carry actual participation counters across all passes; each level's
and the complete key participation counts are retained.

Completed54 periodic profiles throughk9, errors0/2 and digit depths1/2/3.
Twelve full finite ordinary histories throughk6 used the same fixed
word for all node choices and paid70677 literal moves. The actual
compiled finite states are compared after every target module with
direct insertion; real matching/parents, helper core fee0, initial
reserve and scans are checked. The stronger participation version UX1
is checked on those full histories as well. One k6 case N4655,D1159
has27 original precompletion passes,54 compiled passes,W28986,
C250469,scans221598, and actual maximum infinite key participation16
against the prescribed cap48. These are finite checks, not inferred
growth rates. UX1/UX2 follow from the exact activation/digit argument.

This program is a new broad source-class construction and a reusable
whole-word participation interface. A final unrestricted improvement
still needs a same-input bound for the actual profiles outside this
class, or a paid all-input replacement, with comparisons/scans retained.
