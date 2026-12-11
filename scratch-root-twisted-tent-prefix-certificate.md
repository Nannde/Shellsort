# Exact two-slope admission and universal prefix-fixed source certificates

2026-10-14. Root continues after section353, alone. This generalizes the
nonlinear tent witness to arbitrary finite input-independent gap words,
including nonmonotone orders and repetitions. It is a source-certificate
family and a necessary condition, not a matching all-word complexity lower
or a uniform actual-cost upper. No Lean verification or priority claim.

## Exact cyclic drop, without independent phase maxima

For positive integers d>=2 and a,b>=1 define

    F(u)=min(a u,b(d-u)), 0<=u<d.

For EVERY s in0,...,d-1,

    max_u [F(u)-F((u+s) mod d)]=min(b s,a(d-s)).

Proof: the cyclic forward one-step decrease is at most b, including the
wrap d-1->0. Following s steps gives at most bs. The backward one-step
decrease is at most a, including 0->d-1, and the complementary d-s steps
give at most a(d-s). For s>0 the root u=d-s, whose target is0, attains
both-constraint minimum EXACTLY by definition of F. For s=0 both sides0.
All integer slopes and all periods are included. No continuum rounding or
sampling of the tent peak is needed.

Choose any integer t coprime to d and use f_r=F(t r mod d), S=sum_r f_r,
v_r=d f_r-S, X_i=i+v_(i mod d). Then X is a genuine integer-Z bijection
with conserved mean0: all v_r share the residue -S mod d. Every old gap
g is sorted on this ONE source if and only if

    c_g=floor((g-1)/d) >= min(b s_g,a(d-s_g)),
    s_g=(t g) mod d.

This is section332's exact directed cone specialized to a TWO-SLOPE
nonlinear family. Multiples of d have s_g=0 and are automatically inert.
The same source satisfies all older gaps simultaneously. Translation of
the tent root changes none of these admission inequalities, but does not
permit independently selecting a new source at each pass.

For fixed a,d,t and a nonempty actual prefix, the largest permitted b is
therefore exactly

    b_max=min floor(c_g/s_g),

where the minimum ranges over old gaps with s_g>0 and c_g<a(d-s_g).
If there are none, b is unbounded. If b_max=0, no positive-b tent is
admitted. This is an analytic family maximum, not an optimization over
all prefix-fixed permutations or all actual paid fibers.

## Every fixed word admits a rigorous test at each real checkpoint

Let Q=(g_1,...,g_P) be ANY finite positive fixed word and choose a stage
j with target q=g_j. It need not end in1 or complete sorting. Choose d>=2
with gcd(q,d)=1, and t=-q^(-1) mod d. Thus the target advances one
physical q-chain step by -1 in the twisted color coordinate. Let a,b be
positive integers with a d>q and assume the exact old-prefix inequalities
above hold for ALL g_1,...,g_(j-1). Set

    L=floor(b d/(a+b)), Vbar=a d^2,
    N>=8a d^2.

Initialize the one finite input by restricting X to0,...,N-1 and rank
compressing ONCE. Every actual older pass, in its given order and including
repetitions and connectors, is genuinely inert. Its comparisons are paid
as scans. The target input is the same original source.

For each twisted root color u in0,...,L and k in1,...,u, its later
physical partner i+kq has color u-k without wrap. Both colors lie in the
linear ascending side of F, giving numerical inversion span

    X_i-X_(i+kq)=(a d-q)k>0.

There are L(L+1)/2 such distinct inversion pairs per period. Their spans
are <=a d^2=Vbar, and |v_r|<=Vbar. Every color corresponds to one numeric
residue since the common-residue map is a permutation. Larger original
numeric roots in[2Vbar,N-Vbar) have at least N/(2d) copies of each residue:
floor((N-3Vbar)/d)>=N/(2d) under N>=8a d². Smaller partners are protected
in[Vbar,N-Vbar). Reuse section345's actual numerical-core transfer, or
direct initial position agreement since the entire prefix is inert. Thus

    W_q>=N L(L+1)/(4d),
    W_Q>=W_q, C_Q>=W_Q.

This is a whole-word lower on one genuine finite input for arbitrary word
orders and repetitions. It does not SUM source certificates at different
stages or periods. Maximize their resulting bounds instead.

If b>=a, then L>=floor(d/2). For even d the certificate gives W_Q>=Nd/16;
for every d it gives W_Q>=Nd/32 (odd periods require the floor correction).
Hence an O(NP) worst-move bound with constant C forces, for every d>32CP satisfying
the size and coprimality conditions, at least one genuine earlier gap to
VIOLATE the exact tent admission test. An empty static ramp inventory does
not establish this stronger condition. Conversely violating a particular
tent condition does not prove low cost or pay the prefix.

## Relation to earlier sources and remaining scope

Section353 is the special case t=1,a=3,b=B,q=2d-1 with a degenerate
two-direction prefix. The formula also allows twists for targets not equal
to -1 mod d, thus checking many more real rank/residue alignments. Arbitrary
old-order admission in this theorem does not impose a dyadic backbone.
Periods not coprime to the target, non-tent periodic lifts, arbitrary input
states, and paid histories whose prefixes are active remain outside this
certificate family. They remain necessary components of the final goal.

Do not reinterpret these exact source tests as an all-input upper, or
declare a candidate safe merely because no tested tent survives. A full
temporal potential must still bound the costs of actual nonlinear states
on the same input and include scans/records and finite boundaries.
