# Constant-density ordinary primary cores with growing anchor separation

2026-10-19. Scope calibration for positive constructions. This does not
supply a new global lower bound or a reason to stop the research.
It strengthens the finite NI realization by retaining many cores in ONE
ordinary input, including a uniform displacement bound.

Let K=4m>=4, d>=1, Q=dK+1. On residues r=0,...,K-1 partition
X={0,2,...,2m-2}, Y={2m+1,2m+3,...,4m-1},
A={2m,2m+2,...,4m-2}, B={1,3,...,2m-1}.
Choose a permutation f of0,...,K-1 with f(A)=[0,m),
f(X union Y)=[m,3m), and f(B)=[3m,4m). The middle labels may
be assigned in ANY chosen numerical order. Define the infinite lift

 b_r=f(r)-K                 (r even),
 b_r=f(r)-(d+1)K            (r odd),
 z_(aK+r)=aK+b_r.                                      (DP1)

All raw values are distinct; indeed the lift contains every integer
exactly once because f is a residue permutation modulo K.

The lift holds K. It holds Q as well: for even r, Q maps r to r+1
without residue wrap, and its inequality reduces exactly to
f(r)<=f(r+1), true because X precedes B and A precedes Y in rank.
For odd r the shift to the next even residue has an additional positive
2dK in its rank difference (and more at the last residue), so the
inequality is automatic. The same check holds every Q+kK, k>=0.
Every even gap >=2Q holds: it preserves parity and its raw increment is
its positive K-quotient times K plus a difference of f labels; the latter
has absolute value <=K-1. Every odd gap >=3Q holds as well: the adverse
parity shift costs at most dK+(K-1), below that gap's available quotient.
Thus DP1 fixes the FULL NI old support

 K*N0 union {even h>=2Q} union {Q+kK:k>=0}
          union {odd h>=3Q}.                           (DP2)

For each integer l, selected physical sites are

 X_l={(l+1)K+2i:0<=i<m},
 Y_l={(l+d+1)K+2m+1+2j:0<=j<m}.                         (DP3)

Their raw numerical keys are exactly lK+f(X union Y), the consecutive
middle interval [lK+m,lK+3m). Execute any ONE fixed ordering, or fixed
restriction, of all gaps

 G={Q+2a:1<=a<=2m-1}.                                  (DP4)

Every gap is matching because its double is even >=2Q and its triple
is odd >=3Q. Its even-source to odd-sink edges have the following form.
Write an even source as (l+1)K+r. Its raw key is lK+f(r). If adding
1+2a does not wrap the residue, the target raw key is lK+f(r+1+2a);
if it wraps, the target is (l+1)K+f(r+1+2a-K), which is higher than
EVERY source key of core l. Without wrap, an A source is low and a B
target is high. Hence an inversion can occur only from X_l to Y_l.
An odd source to even sink is ordered by its additional positive 2dK.

It follows that ALL l-cores are simultaneously isolated throughout the
same complete bank. Once swaps start, source values only decrease and
sink values only increase; the low/high/wrap barriers remain valid. On
each core the literal transcript is exactly the same K_(m,m) diagonal
comparator word, with its arbitrary prescribed middle numerical order.
No component receives its own schedule or a reset input.

For a finite ordinary array, restrict DP1 to sites0,...,MK-1 and compress
all raw values by numerical rank. All retained inequalities and all
comparison outcomes survive this monotone relabeling. Every core with
0<=l<=M-d-2 has all its sites present and has its ENTIRE raw numerical
period present (both its even and odd representatives). Its 2m middle
keys are therefore still consecutive ordinary ranks. There are at least
M-d-1 such cores, giving selected density

 (M-d-1) 2m/(MK) = (1/2)(1-(d+1)/M).                  (DP5)

Taking, for example, M>=8(d+1) gives an absolute positive density,
uniformly for growing d; M/d may also tend to infinity.

The compressed ordinary array has maximum displacement O(Q), uniformly
in M. Before compression raw value minus physical site is b_r-r, of
absolute value <=(d+2)K. If all values of a finite list differ from their
physical indices by at most D, its compressed rank differs from each
index by at most 2D: count values below a selected raw value using the
interval [value-D,value+D]. Thus D_ordinary<=2(d+2)K<=6Q. Every
expdisp-Q moment is consequently at most C_c N, with an absolute C_c.

This rules out a generic dilution principle based only on K,Q-held
orders and a strong displacement-Q entry: one isolated core costs
physical width Theta(Q), but many cores can SHARE that width by a
single periodic population. It does not rule out a fee proved from the
additional SAME generated history of a particular affine grid or DE
word. Those actual-history constraints remain the positive target.

Fresh literal checks: {'bank_checkpoints': 1080, 'successes': 12468, 'simultaneous_cores': 4480}. K through24, d through8; every old order, uniform displacement cap, isolation, and every selected core transcript checked. These indexing checks are separate from the all-parameter proof above.
