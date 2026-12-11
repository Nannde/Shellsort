# A complete odd-parent geometric package without a first full table

2026-10-27. Actual all-input prefix construction from true Fix(H,H+1),
with a proved uniform output and every kernel scan paid. This modifies
the existing FC/GC negative-base root stream and uses the existing
2-sorted/odd-parent short kernel. It does NOT achieve the desired
loglog saving: the proved total is quadratic logarithmic. Its purpose
is a concrete, fully priced alternative to IGA's unproved output bound.
No shared goal, handoff, index or frozen verifier is modified.

## OP1. Parameters, original entry and deterministic actual word

Let H=2^h, h>=3, and choose any 3<=t<=h. Put

    B=2^t, p=B-3, ell=B+3,
    J=min{j>=0:p^j>=H}, a=min{a>=0:3^a>=ell}.

The ACTUAL entry holds H and H+1, at ANY ordinary finite length n.
There is no completed first coefficient table. The initial known lifts

    G_(0,v)=2^v(H+1)=H*2^v+2^v, 0<=v<h,

are merely positive multiples of the actually held H+1 order. Write
c_j=(-p)^(-j) modH and r_(j,v)=c_j 2^v modH. For v>=h use r=0,q=0,
meaning a zero term in a positive identity, not a new physical gap.

For j=1,...,J, process v=h-1,...,0. All q_(j-1,v) are previously known,
and current q_(j,v+1),q_(j,v+t) have already been processed. Define

    k_2=(2r_(j,v)-r_(j,v+1))/H,
    k_ell=(ell*r_(j,v)-r_(j-1,v)-2r_(j,v+t))/H,

    q_(j,v)=max{1,
                 ceil((q_(j,v+1)-k_2)/2),
                 ceil((q_(j-1,v)+2q_(j,v+t)-k_ell)/ell)},
    g_(j,v)=H*q_(j,v)+r_(j,v).                       OP1

These are exact integer formulas, computed before the numeric input.
At this request execute the real fixed kernel

    3^(a-1)g_(j,v), ..., 3g_(j,v), g_(j,v),           OP2

omitting only globally vacuous gaps. Every original key remains in the
same actual array. The current higher v refers to the actual completed
endpoint of its own earlier kernel, not a favorable independent state.

## OP2. Both real parents and the entire kernel are paid

The residues obey

    2r_(j,v) = r_(j,v+1) + k_2 H,
    ell*r_(j,v) = r_(j-1,v)+2r_(j,v+t)+k_ell H.       OP3

The latter follows from c_(j-1)=(3-B)c_j and ell=B+3.
By OP1, both

    2g_(j,v)-G_(j,v+1),
    ell*g_(j,v)-G_(j-1,v)-2G_(j,v+t)

are nonnegative multiples of H. Thus 2g and ell*g are ACTUALLY held
before the request. The initial old G_(0,v) are genuine old multiples;
all other G are the actual targets completed earlier in this word.

Because ell and 3^a are odd and 3^a>=ell,

    3^a*g=ell*g+((3^a-ell)/2)*(2g)

is held by positive addition. During OP2 each target z=3^b*g has 2z
held from 2g, and 3z from the preceding request or this initial identity.
Hence EVERY executed kernel pass is actually matching. The first
surviving pass after vacuous omissions has the same real certificate.

Every pass is a multiple of g and the last is g, so the kernel's actual
endpoint is exactly F_g on its actual entry, for uneven original runners
as well. Its moves are pointwise no larger than direct g-sort by the
old runner-inversion argument. The actual whole prefix price is

    passes<=h*J*a,
    W<=floor(n/2)*hJa,
    scans=sum_(actual z)(n-z)_+<=n*hJa,
    C<=W+scans,
    TOTAL<=3n*hJa.                                   OP4

This includes all helpers; the high ell-parent is not a free near-g
order. Alternatively each module may be prescribed as one direct,
potentially NONMATCHING g-pass. Its real 2g and odd ell*g parents give
the old 2-sorted/odd-parent bound W<=n(ell-1)/4, C<=W+scans, so
TOTAL<=n[(ell-1)/2+2]. One can choose the direct or kernel version by
the better PREDETERMINED certificate. Both have exactly the same actual
macro endpoint; all later modules therefore agree at each checkpoint.
There is no pointwise comparison domination claim for the kernel.

## OP3. A uniform envelope for every actual requested lift

Define the integer, parameter-only envelope

    A_v=2^v * 2^ceil((h-v)/t), 0<=v<h.              OP5

For v>=h put A_v=0. Then

    A_(v+1)<=2A_v,
    2A_(v+t)=B A_v  when v+t<h,

and the second left side is zero otherwise. Also A_v>=2^v>=1.
The initial q_(0,v)=2^v are therefore <=A_v.

We have k_2>=0 and k_ell>=-1. For the latter write

    k_ell=(3r-r_old-r_far)/H + (Br-r_far)/H;

the first integer is >=-1 because r_old,r_far<H, and the second is
nonnegative. Induct on j and descending v, assuming all already known
q's are bounded by their A's. The doubled-parent requirement is <=A_v.
For the odd-parent requirement,

    q_old+2q_far-k_ell
       <= A_v+B A_v+1
       <=(B+3)A_v=ell*A_v.                           OP6

Thus OP1 gives q_(j,v)<=A_v for EVERY row, with no limit on ordinary
input length and no independent rank-cut optimization. In particular
all acquired odd roots satisfy

    g_(j,0)<=H(2^ceil(h/t)+1).                        OP7

This is the crucial improvement over the simple 3-parent lift envelope:
the original large high-valuation multiples never need to be assumed
small or independently replaced by completed near-H tables.

## OP4. Exact positive digit cover and actual output range

The ACTUAL output retains H and each odd g_(j,0), j=0,...,J. Use GC's
elementary negative-base digit lemma: sums sum_(k=0)^J b_k(-p)^k,
0<=b_k<p, form one consecutive integer interval of length p^(J+1).
Multiplication by the unit (-p)^J maps sums of the acquired residues
c_j to exactly these sums modulo H. Since p^J>=H, every residue modulo
H has a positive representation using at most (p-1)(J+1) acquired roots.

By OP7 every residue therefore has an ACTUAL held positive distance at
most

    M=H(2^ceil(h/t)+1)(p-1)(J+1).

With the genuinely held H order, this yields the conductor bound

    C_out<=M-H+1.                                    OP8

Every actual output is C_out-ordered, so each ordinary named key has
|position-rank|<=C_out-1. Its empirical signed displacement has mean
zero, so Hoeffding's bounded-interval estimate also supplies Gaussian
proxy at most (C_out-1)^2. This is a uniform hard output certificate,
stronger than a finite experiment or a variance-only estimate.

For any fixed t>=3,

    C_out=O_t(H^(1+1/t)*h),
    TOTAL=O_t(nh²).

In particular t>=3 gives exponent1+1/t<=4/3<sqrt2, with the logarithmic
factor absorbed by any fixed exponent slightly above1+1/t. For growing
t=floor(log_2 h) (when >=3),

    C_out=H^(1+O(1/log h))*poly(h)=H^(1+o(1)),
    J=O(h/log h), a=O(log h), TOTAL=O(nh²).           OP9

This closes BOTH the complete price and uniform output for a concrete
all-input early prefix. It remains a baseline price, not PST's required
nh²/(log h)^delta. Replacing every odd-parent kernel by its one-pass
endpoint would have scans O(nh²/log h), but its available move bound
contains ell=Theta(h); those two different prices cannot be combined.

The prefix does not complete children then forget the cross-modulus
constraints: all acquired odd roots and H remain genuinely held across
every subsequent phase, and all ordinary convex displacement stocks
remain contracted by the actual exchanges. Its endpoint is generally
not global sorting. The earlier Fix(B) completed-column image argument
therefore does not apply to this root-acquisition prefix.

## Fresh verification and remaining constructive task

The independent companion uses ordinary insertion and fresh residue
Dijkstra. It checks OP1--8 exactly, all true parents on the actual evolving
arrays, matching of each kernel pass, direct/kernel checkpoint identity,
the original-input entry acquisition bill separately, and the held output
conductor. No old verifier, frozen audit or semigroup oracle is imported.

Reproduce:

    python scratch-agent-oct27-global-build-odd-parent-geometric-package.py

The next genuine saving would need fewer executed ternary helpers or a
joint fee for several ell-parent acquisitions, while preserving OP7's
small actual roots. Counting only the direct root occurrences and using
OP4's compiled moves is invalid. This note does not assert that saving.

## OP5. Every completed root row has a paid hard checkpoint

The positive digit argument also gives a useful bound BEFORE all J rows
are finished. This applies equally to the fully compiled word, the whole
direct word, or the word that compiles the first row and makes every
later request directly: all these have identical actual macro endpoints.

At the actual exit of row j, including j=0 for the true original entry,
put

    Q_j=max(0,ceil(H/p^j)-p),
    M_j=Q_j*g_(0,0)+(p-1)*sum_(i=0)^j g_(i,0).

Then the ACTUAL held semigroup has

    max_r Apery(r) <= M_j,
    conductor <= max(0,M_j-H+1).                      OP10

To prove this, multiply all root residues by the unit (-p)^j modulo H.
The digit combinations, with each coefficient in{0,...,p-1}, give the
whole negative-base interval I_j of p^(j+1) consecutive integers. Adding
Q extra copies of g_(0,0) translates this interval by Q*(-p)^j. Adjacent
translated intervals overlap or touch because their shift magnitude is
p^j and their length is p^(j+1). The union over0<=Q<=Q_j is therefore
ONE interval of (p+Q_j)*p^j>=H consecutive integers. It meets every
residue modulo H, and every representing combination has actual distance
at most M_j. No subtraction of a physical held order occurs.

Thus, using OP7, the same original trajectory has the explicit envelopes

    D_j <= (H+1)*ceil(H/p^j)
              +(p-1)(j+1)*H(2^ceil(h/t)+1),
    max_key |position-rank| <= D_j,                   OP11

and all subsequent convex displacement stocks can use this actual entry
bound. The exact M_j is preferable to OP11 and may be minimized against
earlier retained bounds, since older orders remain held. This does not
assert that all these independent worst capacities are paid as moves.

The proposed first-row-kernel/rest-direct family is now a fully specified
fixed word. Its FIRST row costs at most3n*h*a. Its later scans cost at
most n*h*(J-1), and every later macro ends at exactly the original OP
checkpoint. OP10--11 therefore hold throughout. If W_later denotes the
actual joint successful shifts of this ONE later direct continuation,

    TOTAL <= 3n*h*a + 2W_later + 2n*h*(J-1).           OP12

For t=Theta(log h), both explicitly paid terms are
O(nh²/log h). Thus proving W_later=O(nh²/log h) for ALL original Fix(H,H+1)
inputs would make this SPECIFIC prefix satisfy PST. OP12 retains that
unproved obligation rather than assigning a fresh small input to each
row. The present proof only bounds it by the safe per-request ell-parent
fee. Affine inputs with most fees in the first row are correctly paid
by the compiled first row; they do not prove the later joint bound.

The expanded checker has now executed the fully compiled, wholly direct,
and first-row-compiled/rest-direct versions on each of5,979 common
original histories, checking identical endpoints after all36,348 macros.
It checks OP12 with the REAL later direct moves, and additionally checks
72 partial-row Apéry bounds by fresh Dijkstra. These hybrid histories
paid161,522 moves,6,315,682 comparisons and6,156,315 scans. Their later
direct continuation paid36,439 moves. The counts are finite consistency
checks; they do not prove the uniform joint continuation estimate.

## OP6. The sufficient whole-row target permits larger individual fees

There is another useful parameter choice, proposed by Root after the
baseline construction: choose t so B=2^t is comparable to h/log h,
so t=Theta(log h), ell=Theta(h/log h), J=Theta(h/log h). If EVERY actual
row of the direct OP word, on its TRUE retained entry class, could be
proved to satisfy

    W_row<=C n t ell,                                OP13

with one uniform constant, then all J rows would pay

    W<=C n J t ell=O(nh²/log h),
    scans<=nhJ=O(nh²/log h).

Their actual output already has the proved OP8 Gaussian/hard certificate
H^(1+o(1)). Hence this SPECIFIC direct word would satisfy PST's price
and output requirements. OP13 is strictly weaker than demanding constant
move cost at each node, or n h moves for each row. It accommodates the
known first-row affine examples with approximately ell/4 moves per key
in each of its first t valuation requests. That empirical shape is not
a proof of OP13 on arbitrary true entry profiles.

The row-entry class must be retained exactly: after the original entry
and any completed OP rows, the image is ALL inputs holding H,H+1 and
the earlier target gaps. The containment follows from ordinary order
preservation; every such input makes the whole preceding prefix inert,
so the reverse inclusion is exact. This allows legitimate row-pressure
inputs, but does not permit adding their independent worst fees across
rows. OP13 and OP12 remain two explicit, unresolved constructive gates
for the same fully specified all-input package.
