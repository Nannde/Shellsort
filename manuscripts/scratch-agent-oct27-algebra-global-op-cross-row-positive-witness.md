# Complete positive cross-row witnesses for inert odd kernel levels

Date: 2026-10-27. This supplies explicit arithmetic representations for
KP inert deletions, using only actual completed OP macro endpoints.
It does not prove enough uniform deletions to improve the complete fee.

## RW1. A witness with one old same-valuation endpoint

Fix an OP request (j,v), coefficient c=c_j, and endpoint g=G_(j,v).
All current endpoints G_(j,w), w>v, have really been completed. Every
old endpoint O=G_(l,v), 0<=l<j, is truly retained; initial l=0 denotes
the positive multiple 2^v(H+1), not a freely completed near-H table.
Let n=3^b be the kernel level being considered, and put K=2^(h-v).
Set

    a=c_l*c_j^(-1) mod K,
    s=(n-a) mod K.

Both n and a are odd, so s is even. Write its ordinary binary expansion
s=sum_(i>=1) epsilon_i 2^i and define the physical positive distance

    A(l;n)=G_(l,v)+sum_(i>=1) epsilon_i G_(j,v+i).

It has exactly the same residue as n g modulo H. All summands are
actually held BEFORE this kernel level. Consequently

    n g>=A(l;n) implies n g is held,                  (RW1)

with the explicit identity n g=A(l;n)+mH for integer m>=0. The entire
pass can then be omitted pointwise, preserving the original OP macro
endpoint and its final conductor. This is not a negative gap identity
or a residue-only parent test: the physical inequality is essential.

The ratio a is explicitly (3-2^t)^(j-l) modulo K, so RW1 has no unknown
data dependence. Searching l from 0 through j-1 uses no H-dimensional
Apéry array and proves a valid skip whenever it succeeds. At most
O(jh) integer operations per kernel level suffice by direct bit scanning.

## RW2. A stronger odd-multiplicity witness

For any positive odd m with m G_(l,v)<=n g, replace

    s=(n-m a) mod K,
    A(l,m;n)=m G_(l,v)+sum epsilon_i G_(j,v+i).

The same argument proves n g held whenever n g>=A(l,m;n). Combining
different old rows gives the analogous positive representation. These
are constructive sufficient tests, not an assertion that one old row
is always optimal or that all actual semigroup representations have
this form. In particular lower-valuation old endpoints may combine
into a useful higher-valuation residue.

## RW3. Complete price of this pruning rule

A second, explicitly multi-row positive witness is the Pascal cone.
Write a=3-B and choose 1<=d<=min(b,j). The identity 3=a+B gives

    3^b r_(j,v)
      =3^(b-d) sum_(k=0..d) binomial(d,k)
                       r_(j-k,v+t(d-k)) mod H.       (RW2)

The k=0 term is a strictly higher current valuation, while every k>0
term is an actually retained old row; indices at least h are zero.
All binomial coefficients are nonnegative. Therefore if the same
physical endpoint sum is at most 3^b G_(j,v), RW2 is a complete positive
representation plus a nonnegative H multiple, and the helper pass is
genuinely inert. The initial row k=j is the true positive-multiple
initial basis, not a completed near-H table. The companion Pascal
witness driver checks the physical inequality and exact congruence.
It supplies a cone-shaped family of actual cross-row representations;
no independent entry states are combined.

Run the original OP literal order, deleting only initially held gaps,
identical previously completed physical gaps, and helpers certified by
RW1 (or by the strengthened RW2). Every deletion is genuinely inert.
Therefore if K_actual helpers remain, the ACTUAL full conditional fee is

    TOTAL<=3n K_actual, scans<=n K_actual.

The first acquisition is unchanged and actually paid; the original OP
uniform output proof remains valid. A claimed saving would require a
uniform sufficiently small K_actual, not simply the existence of many
cross-row representations.

## RW4. Finite checks and the unresolved count

The companion binary-row-witness driver computes all original lifts
and exact positive integer identities in RW1. At h=16,t=4 it prunes
raw240 to152, equal to the independent full-current-Apéry pruned count.
At h=32,64,128,256 with t=floor(log_2h), surviving counts are respectively
604,2061,8629,35216. Their ratios to h^2 remain around .5--.6; these
finite observations are not an all-size count theorem. No larger table
is pursued as a substitute for the missing analytic saving.

The Pascal-cone sufficient rule alone survives 160/638/2111/8828/35823
helpers at h=16/32/64/128/256. It provides no stronger observed order
than the binary correction witness. These are finite diagnostics of
sufficient representations, not lower bounds on full positive closure.

This interface identifies actual cross-node sharing rather than merely
altering the old envelope. To improve it one needs many additional
representations, for example joint old-row combinations, a positive
digit box with a much cheaper covering cost, or a compiler that obtains
different nonmultiple endpoints. Whole direct-row fee remains another
route, but cannot borrow matching move bounds from deleted kernels.
