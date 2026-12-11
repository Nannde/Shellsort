# The odd-fold action is an integer up/down walk

2026-10-19. Independent auxiliary fact for construction research. This is
not a growing-arity upper bound, does not settle the whole ordinary
history fee, and is not a substitute for the global positive task.
No frozen registration or verifier was touched.

For a positive odd q=2r+1, the exact two-sorted fold on an integer rank
edge e has nearest quotient d=floor((e+r)/q), edge image

    E_q(e)=(-1)^d (e-q d),

and unit action |d|. For any finite odd word ending in 1, let A(e) be
the sum of the actual quotient fees along this ONE deterministic edge
trajectory. The following statements concern this exact action; they
do not assert that different rank edges or different physical scales
may choose independent initial arrays.

## An all-size shape constraint

The action is even, A(0)=0, A(e)>0 for e!=0, and for every e>=0,

    A(e+1)-A(e) is either +1 or -1.                 (FW1)

In particular A(e) is an integer up/down walk, A(e)=e mod 2, and its
first crossing above a proposed budget cannot be skipped by a jump.

Proof. The last 1-fold alone has A(e)=|e|. Suppose the suffix action B
is even and satisfies FW1, and prepend q. On e>=0 put

    d=floor((e+r)/q),  f(e)=|e-q d|.

Then A(e)=d+B(f(e)). Away from a nearest-quotient boundary, d is
unchanged and consecutive f values differ by one, so FW1 follows
from the suffix property. At a boundary e=dq+r and
e+1=(d+1)q-r, the two f values are both r while d increases by one.
The action difference is therefore exactly +1. Reflection shows
evenness on negative edges. A nonzero edge cannot end at zero
without a positive quotient at some step. This proves all claims.

## The action-one spikes are necessarily lacunary

Now suppose the word is strictly decreasing, q_1>...>q_L=1. A positive
integer e has A(e)=1 if and only if it is one of the word gaps q_i
and every earlier gap exceeds 2e:

    e=q_i,   q_j>=2q_i+1 for every j<i.             (FW2)

Indeed the total positive integer fee one means that all earlier
passes are inert, exactly one quotient has absolute value one, and
its resulting edge is zero. Thus that pass has gap e. Conversely the
stated earlier inequalities make every earlier quotient zero and
the e-fold then kills the edge for fee one. For a decreasing word it
suffices to check q_(i-1)>=2q_i+1 when i>1.

Listed in increasing order, these positive action-one edges therefore
satisfy a_(j+1)>=2a_j+1, with a_1=1. Consequently

    #{1<=e<=R:A(e)=1} <= floor(log_2(R+1)).         (FW3)

The bound on the spikes is attained by a finite decreasing Mersenne
word (...,15,7,3,1). This does not make that word minimax optimal at
higher action budgets.

FW1--FW3 are constraints on an actual fold word, available when
designing a growing-arity merger. They prove neither a universal
Omega(log R) maximum-action lower bound nor an o(log R) construction.
In particular they do not promote the finite pure-three optima, nor
replace the proved completed-binary lower by a stronger assertion.
