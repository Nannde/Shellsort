# Short positive-parent matrices: exact fresh digits and the physical bill

2026-10-19. Active construction record. This isolates a genuine fresh-digit
mechanism while keeping its unresolved relation-rank lemma and word budget
explicit. It is not an improved whole-word asymptotic estimate.

## PM1. Literal parent identities at a fixed physical scale

Let B=2^b>=4, K divisible by B^(j+1), and the actual entry hold K and
D real old gaps

    G_i=K+B^j a_i,  0<a_i<K/B^j,

with a_i odd. A row M_r has either2 or4 distinct1 entries. Write its
row length ell_r. Select rows using ONLY a_i mod(2B), and require

    sum_i M_(r,i) a_i = B (mod 2B).                         PM1

Fix an odd constant p>=11. There is a unique child residue modulo K,

    p G'_r = sum_i M_(r,i) G_i  (mod K),

and choose its literal representative G'_r in [K,2K). Since every old
G_i<2K and ell_r<=4, the representative obeys

    p G'_r = sum_i M_(r,i) G_i + m_r K,  m_r>=0.           PM2

Thus pG'_r is genuinely held from actual nonnegative parents. Because
K is divisible by B^(j+1), PM1 gives

    G'_r=K+B^(j+1)b_r,
    b_r = p^(-1) [sum_i M_(r,i) a_i/B]
                        (mod K/B^(j+1)),

and b_r is odd (while the remaining modulus is even). The division by B
is a normalization of the RESIDUE, not a literal decrease of G'_r.
All old and new physical gaps remain of size K. A child physically
smaller by B instead would generally have the parent pB*G', for which
the constant-odd-parent compiler cannot be invoked for free.

## PM2. A full mod-two row rank preserves independent high digits

Condition on ALL original low residues l_i=a_i mod(2B), and select an
(D-1)-row matrix M satisfying PM1 with rank_(F2) M=D-1. If the old
a_i were independent uniform odd residues at their current modulus,
write a_i=l_i+2B u_i. The remaining u_i are independent uniform at
the remaining power-of-two modulus, unaffected by selection of M.
The child quotient vector has the form

    b = constant + 2 p^(-1) M u.

A full-rank mod-two minor is odd and hence invertible over EVERY
remaining power-of-two modulus. Therefore the D-1 children are jointly
independent uniform ODD residues at the new normalized modulus.
This is an exact surjection statement, rather than an assumption of
independent Fourier samples after shared-parent conditioning.

The same conditional law would iterate while at least two low bits
remain and each success event depends only on currently exposed low
digits. A fixed root dictionary and all its successful selected matrices
can then be compiled into an input-independent word. Failure probabilities
and dictionary acquisition must still be paid, not skipped.

## PM3. The real short-relation rank obligation

Every allowed row has even weight, so rank at most D-1 is mandatory.
For a four-term row and z_i=(a_i-1)/2 mod2, PM1 (B>=4) also implies

    row dot z = 0 (mod2).

Thus four-term rows ALONE generally have rank at most D-2. A two-term
row satisfying PM1 instead has row dot z=1, and can supply the missing
dimension. The concrete unproved target suggested by root is that for
independent uniform odd low residues, with

    B of order D^2/(C log D),

the four-term rows span {1,z} perpendicular with high probability,
and at least one opposite two-term pair exists. The latter would
upgrade the rank to D-1. The dependence among all additive quadruples
has to be controlled; counting their mean is not a rank proof.

The fresh script scratch_joint_history_oct19b_positive_parent_rank.py
enumerates literal2/4-term rows and computes binary rank. Twenty samples
each at (D,B)=(32,64),(64,128),(128,512) attained rank D-1. At D16,B16
one of20 failed, so the implementation does not silently condition on
success. These data motivate, but do not establish, a uniform lemma.

## PM4. The current whole-word bill prevents a conclusion

PM2 truly reduces the dictionary size by one per valuation promotion.
Retaining t successive promotions without replenishment thus needs
D>=t+1 initial independent roots. Acquiring ALL children uses

    (D-1)+(D-2)+...+(D-t) actual child requests.

Without an additional genuinely held2G' parent, a constant odd p only
gives the MP5 compiler, with O(log(2+R/K)) scans per request at actual
hard radius R. The resulting t^2 log(R/K) bill can exceed the existing
t log^2(R/K) independent-stage compiler. Even a direct matching price
would leave Theta(t^2) requests. Root acquisition at the actual entry,
the conductor/mixing gain, and cross-scale reuse are all separate.

Consequently fresh conditional high digits alone do not improve the
whole word. A useful continuation must either pay these children from
one common actual move stock (for moves only), inherit another coprime
physical parent at the correct deadline, or obtain the needed target
directions from substantially fewer acquired rows. This note records
the exact mechanism and bill so that no residue division or independent
image assumption is mistaken for such a construction.

## PM5. Closed explicit matrix from covered odd classes

The rank obligation has a simple rigorous alternative to sparse random
quadruple rigidity. It uses B of order D/log D rather than D^2/log D;
both still have log B asymptotic to log D. Repeated occurrences of an
old parent in a positive sum are allowed and carry their true integer
coefficient.

Assume B=2^b>=8 and that the low residues a_i mod(2B) cover ALL B odd
classes. Choose one representative index for each odd class a. On those
classes form the two graph edges

    S(a)=B-a,        T(a)=B-3a                 (mod 2B).

The edge S is represented by the real positive row a+S(a); the edge T
by3a+T(a). Their integer low-residue sums are B mod2B, their row lengths
are2 and4, and their mod-two incidence is an ordinary graph edge.

This graph is CONNECTED. On odd units, S is multiplication by B-1,
and S composed with T is multiplication by3. Modulo2B=2^(b+1),3 has
order2^(b-1)=B/2: v_2(3^(2^k)-1)=k+2 proves this for k>=1 by factoring
the next square, starting with3^2-1=8. Its subgroup has residues1 or3
modulo8, whereas B-1 is7 modulo8. Thus3 and B-1 generate all B odd
units, and the S,T graph reaches every vertex from1.

Take any fixed spanning tree of this graph. Its B-1 associated rows
have rank B-1 over F2. For every extra original index i of an already
represented class a, append the positive row

    2 a_(representative a) + a_i + a_(representative T(a)).

Its sum is again3a+T(a)=B mod2B; modulo2 it joins the new index i to
the existing representative T(a). Appending these leaf edges gives a
connected tree on ALL D original indices. Consequently the D-1 rows
have exactly the full rank required by PM2, with every row length2 or4.
This is an explicit construction, with no random additive-rank premise.

For independent uniform odd a_i mod2B, the only hypothesis is coupon
coverage, whose failure probability is at most

    B(1-1/B)^D <= B exp(-D/B).                              PM3

Choose B to be the largest power of two at most D/(C log D), for an
absolute C>=10 and sufficiently large D. Then B>=D/(2C log D), and
PM3 is at most D^(1-C). Selection inspects only the low2B digits.
PM2 therefore implies an exact independent-uniform-odd next dictionary
of size D-1, conditional on every successfully selected low layer.

Over at most D0/2 promotions from an initial dictionary of size D0,
all current D lie in [D0/2,D0]. A union bound on PM3 is O(D0^(2-C)).
The product of the promoted bases has logarithm Theta(D0 log D0),
until the remaining modulus is exhausted. Thus D0 of order
log K/loglog K is sufficient for this particular sequence of genuine
conditional fresh-digit promotions. It still needs its literal root
acquisition and the physical bills of PM1/PM4.

The fresh covered_matrix function in
scratch_joint_history_oct19b_positive_parent_rank.py implements this
spanning-tree construction. One hundred independently shuffled covered
dictionaries for B8 through128 checked every positive integer row,
target congruence, and full binary rank; the largest matrix had255 rows.
The proof above, not these finite checks, gives the all-parameter result.

PM5 replaces the missing rank lemma at the smaller sufficient B. It
does not solve PM4: the children still live at physical scale K unless
an additional real division or smaller-gap compiler is paid. The next
positive task is to use this coherent dictionary in one whole acquired
word with a genuinely improved sum of requests, helpers, and moves.

## PM6. A literal shrinking clock and a large-coefficient separator

There is also a correct physical shrinking version of PM1. At clock K,
old G_i=K+a_i have odd a_i. Set q=K/B, expose a_i mod2B, and use the
same PM5 matrix. Let G'_r be the representative in[q,2q) satisfying

    pB G'_r = sum_i M_(r,i)G_i  (mod K),
    p G'_r = sum_i M_(r,i)G_i/B (mod q).

Since p>=11 and sum_i M_(r,i)G_i<8K, the literal identity is

    pB G'_r = sum_i M_(r,i)G_i + m_rK,  m_r>=0.          PM4

Its parent multiplier is EVEN pB. The independent high-digit law
survives, and the scale does shrink by B, but MP5's constant odd-parent
price does not apply to PM4. A new q anchor or another small coprime
parent must be acquired, and the usual independent small-kernel
compilation costs O(log^2 B) at a hard scale of order K. With D of
order log K/loglog K and Theta(D) clock ticks, the resulting
Theta(D^2 log^2 B) baseline returns the quadratic logarithm.

For the same reason a uniform O(log B) total exact single-child merger
cannot be inferred from parents of size B times the child. On a child
runner one can embed arbitrary length-B permutations for which all
such parents are vacuous. Poonen's lower bound then applies to this
independent merger. Additional JOINT old-dictionary constraints or a
shared child service are essential.

Nevertheless PM4 has a useful formal property. Treat the old G_i and
K as independent formal generators, and suppose a mixed child/old
identity has child coefficient vector c:

    sum_r c_rG'_r + sum_i d_iG_i + eK =0.

Substitute PM4 and compare formal old-generator coefficients:

    M^T c + pB d =0.

The full mod-two row rank makes the map M^T injective modulo B: its
odd minor is invertible over Z/BZ. Thus c=0 modB. Any nonzero such
formal mixed identity has at least one child coefficient of magnitude
at least B. Short constant-coefficient parent circuits therefore do
not arise for free from PM4, in contrast to constant-multiplier
lineages.

This is a separator for formal parent identities only. The ACTUAL
integer roots can satisfy additional numeric relations, and symbolic
origin paths can span many helper bands. Neither those genuine
relations nor the untracked other-band history may be discarded.
Using the separator in a common whole-clock origin or traffic bank is
the live positive direction, rather than another isolated compiler.
