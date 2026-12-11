# Exact scale separation and the residue obligation left by a forced suffix

2026-10-28. This is an all-size identity for the existing two-sorted
complete-insertion fold model, not an all-word capacity theorem or a
solution of unrestricted Shellsort. The old certificates remain frozen.

## SS1. Multiples of an odd scale separate exactly

Let L=2r+1 be odd. Let u be a descending odd word ending1 and let v be
a descending odd word ending1 whose leading gap is less than L. Write
Lu for the word obtained by multiplying EVERY gap of u by L, including
its final1, and set w=(Lu) followed by v. For every signed integer e,
write its unique centered decomposition e=Lx+t, -r<=t<=r. Then

    A_w(e)=A_u(x)+A_v(t).                              (SS1)

Proof retains the actual orbit, not just final remainders. At a gap Lg
with g odd, write x=gd+s with |s|<g/2. Since |t|<L/2,
|Ls+t|<Lg/2, so centered division of Lx+t by Lg has EXACTLY quotient d.
The physical next edge is

    (-1)^d [L(x-gd)+t].

Consequently its coarse coordinate follows the ordinary g-fold, while
its fine coordinate is only multiplied by the same sign. The paid fee
is |d|, exactly the coarse fee. After the coarse word's final1 (physical
gap L), the coarse coordinate is zero. Evenness of the remaining action
A_v removes the accumulated sign on t. Summing all paid fees proves SS1.

For any coarse radius R>=0, let S_u(R)=sum_(x=1)^R A_u(x), and let
S_v(r)=sum_(t=1)^r A_v(t). The full symmetric interval has a product
description, so SS1 also proves

    sum_(e=1)^(LR+r) A_w(e)
        = L S_u(R)+(2R+1) S_v(r).                    (SS2)

The two-sorted original-input rank path has edge coordinate equal to
the LOWER height of each unit step. Its whole move bill is half the sum
of the actions at these edges. Thus SS1 transfers directly to every
actual input in this class, with its original edge occupations retained.
It does not identify comparisons, scans, or intermediate arrays.

## SS2. Exact first-record and deficit recursion with a ternary fine tail

Take k>=1, L=3^k, r=(L-1)/2 and v=(3^(k-1),...,3,1). On its centered
interval the fine action is balanced-ternary digit weight. It has maximum
k, attains that maximum at BOTH endpoints, and has positive-half area

    S=k*3^(k-1).

For any word a define b_K(a)=min{e>=1:A_a(e)>K} and P_K(a)=b_K(a)-1.
For every K>=k, SS1 gives the exact equalities

    b_K(w)=L b_(K-k)(u)-r,
    P_K(w)=L P_(K-k)(u)+r.                           (SS3)

Indeed all earlier centered blocks have coarse action<=K-k and fine
action<=k. At b=b_(K-k)(u), the coarse action is exactly K-k+1 by unit
slopes, and the very FIRST fine coordinate -r already has fee k. That
start is therefore the first failure. For K<k, the failure occurs in the
initial center and equals b_K(v).

This also transports the area needed for actual worst moves, not only
the peak radius. Let b be the FIRST index of coarse action h>=1, and
write D_h(u)=h*b-S_u(b). The first index of action h+k in w is i=Lb-r.
There are the initial positive half-center, the full blocks1,...,b-1,
and ONE endpoint of block b. Therefore

    S_w(i)=L S_u(b-1)+(2b-1)S+h+k,
    D_(h+k)(w)=L D_h(u)+(b+1)S+h*r-k*(r+1).           (SS4)

The second equality follows by subtracting the first from (h+k)(Lb-r),
using S_u(b-1)=h*b-D_h(u)-h and kL=3S. Low records through k remain those
of v. Together these equations determine the whole first-record envelope
V_m(w)=max_(j<=m)[sum_(e=1)^j A_w(e)+(m-j)A_w(j)] from the coarse record
data. No fresh optimization of different blocks or ranks is involved.

For a known capacity bound P_(K-k)(u)<=c_(K-k), SS3 yields
P_K(w)<=L*c_(K-k)+r=c_K, where c_j=(3^j-1)/2. This is a valid conditional
recursion on the aligned class. Assuming a bound for arbitrary u without
proving it would still be assuming the missing all-height theorem.

## SS3. General gaps retain a real quotient-residue coupling

For ANY odd q, write q=Lg+a with 0<=a<L. The integer g need not be odd.
At the SAME signed current edge e=Lx+t define

    d=floor((Lx+t+(q-1)/2)/q),
    c=floor((t-a*d+r)/L), t0=t-a*d-L*c,
    x'=(-1)^d (x-g*d+c), t'=(-1)^d t0.               (SS5)

Then the true next edge is Lx'+t', its fine coordinate is centered, and
the true paid fee is |d|. This is just centered division applied to the
actual residual L(x-gd)+(t-ad), so it holds for every signed edge and
every finite history. The quotient d depends on the CURRENT fine phase,
and the carry c feeds that phase back into the coarse coordinate.

The low suffix being forced does not eliminate either dependence. For
example w=(11,3,1) has A_w(3)=1, so it obeys the exact unit-fee support
constraint preceding the forced gap3. Its tail is already (3,1). Yet

    A_w(6)=4,
    A_(3,1)(2)+A_(1)(0)=2.

Thus replacing the larger gap11 by its apparent coarse value3 and
discarding its remainder2 gives an incorrect cost. Its actual gap11
quotient even changes between centered fine phases of one coarse block:
e=5=3*2-1 has quotient0; e=7=3*2+1 has quotient1.

Nor can this word be replaced by ANY aligned word (3u,1) with equality
of all integer terminal costs: its asymptotic action slope is1/11,
whereas every aligned word has slope1/(3p) for an odd leading coarse gap
p. The canonical slope invariant makes equality impossible. This slope
argument alone does not exclude a cost-DOMINATING replacement. The later
companion `scratch-root-oct28-fold-alignment-domination.md` does exclude
the general all-input domination rule by a different all-size family;
weaker worst-over-inputs domination remains unproved and is not excluded.

At the actual m770 frontier, the established forced form
P followed by(81,27,9,3,1) allows every odd gap>=163 in P. It does not
force those gaps to be multiples of81. SS1--4 apply when they are such
multiples (use L81, v=(27,9,3,1)); SS5 is the remaining exact obligation
for the full candidate set. Independent coarse optimization after dropping
the carry is not a sound all-word induction.

## SS4. Verification and remaining scope

The independent verifier checks30048 signed complete actions,576 exact
first hits,480 record deficits,480 full-block areas,48160 general carry
steps and3738 literal complete-insertion histories. All pass. Its first
draft of the rank-path test used the wrong edge coordinate; that test
failed and was corrected to the previously proved lower-height convention
before the PASS audit was written. The algebraic scale formulas themselves
passed their independent direct-action checks without alteration.

The identities above are proved for all sizes; finite checks audit their
implementation. No new universal capacity, first-record deficit bound,
all-schedule asymptotic, or comparison/scans equivalence is claimed. The
main goal remains active and unresolved, including the unrestricted
worst-case deterministic upper or matching stronger lower. The finite
merger interval at m770 remains[4299,4300].
