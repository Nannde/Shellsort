# Logarithmic carry risk: conditional selection, uniform support obstruction

2026-10-17. A revised sufficient selection target and exact small diagnostic.
This does not prove the target moment or an asymptotic Shellsort improvement.
The UNIFORM first-band lottery also fails this target, as recorded below.

Use the FULL retained-q normalized graph for genuine q,q+1 entry, with
edge field f_w equal to the actual ordinary named-key fee of ONE complete
first-band word w. For each w choose a noncarry DAG potential h_w with

    f_w(e)-b+h_w(u)-h_w(v) <= 0                 on noncarry edges,

where b is an absolute common baseline. The potential is allowed to depend
on the full word. Let R_w(e) denote that same residual on carry edges.

There are C_q=binom(2q-1,q-1) carry edges, hence log C_q=O(q). Every closed
real rank walk uses one carry per q edges; thus R_w(e)<=Dq for all carries
would give an ordinary homogeneous all-N price b+D by the existing exact
carry conversion. No finite-endpoint oscillation is added.

The naive fixed-lambda risk exp(lambda R) fails for the uniform first-band
word lottery. At q=2w, the ascending word has actual density (w+1)/4 on
the true q-periodic affine source. Consequently any valid noncarry dual
has some carry residual Omega(q^2). Its probability 1/w! cannot compensate
exp(lambda Omega(q^2)) for fixed lambda. Root supplied the all-q proof;
this file does not infer it from samples.

A different risk preserves the carry denominator:

    Z_w(e) = (1+max(0,R_w(e))/q)^(kappa q),       kappa>0 fixed.       (PR1)

If one can prove, for every carry e under ONE common word distribution,

    E_w Z_w(e) <= C^q,                           C absolute,           (PR2)

then E_w sum_e Z_w(e)<=C_q C^q. Some fixed word therefore satisfies

    max_e R_w(e)/q <= C^(1/kappa) C_q^(1/(kappa q))-1 = O(1).       (PR3)

This is an actual deterministic all-input selection implication, conditional
on PR2. It uses a power moment of order proportional to q; it does not use
random inputs, replace the complete graph by a rotation quotient, or take
a maximum before averaging over words.

Unlike the linear exponential risk, PR1 is consistent with the rare
ascending word: its contribution is exp(kappa q log q -(q/2)log q+O(q)),
which decreases at this scale when kappa<1/2. This only removes the known
obstruction. It does not establish PR2, nor exclude other words or adaptive
noncarry paths from making the moment too large.

The new carry-power.py computes all first-band word permutations for q=4,6,8
with exact integer fields and integer longest-noncarry potentials (b=0).
The full graph sizes are 56/792/11440 states, 140/2772/51480 edges and
35/462/6435 carries. For kappa=1/4, the maximum carry log moment divided
by q is respectively .139904/.159105/.167072; the log of total expected
risk divided by q is .957160/1.080853/1.143757. These are finite diagnostics
only. The q=8 underload field was independently compared with the literal
finite binary-set named-key routine on 1000 edges of its selected word;
all agreed. No frozen verifier was run.

UNIFORM SUPPORT OBSTRUCTION (root's structural warning, independent literal
check here). On the same true canonical source, prescribe the prefix gaps
H+1,H+4,H+16,...,H+4^(k-1), with 4^(k-1)<=w/2. Each actual pass makes
w-4^j swaps per q-period, so the whole word has density at least k/4.
Root's interval-record induction proves this at all q. An independent
matching replay for q=16,32,...,2048 confirmed EVERY displayed pass count.
This prefix has uniform probability 1/(w)_k>=w^(-k)=exp(-O(log^2 q)),
where k=Theta(log q). Every valid word-dependent noncarry potential must
therefore have some carry with R/q>=k/4-b, by its actual cycle density.
For the sum of PR1 risks this gives

    E sum_e Z_w(e) >= exp(kappa q log(c log q)-O(log^2 q)).

Since C_q<=4^q, some carry moment violates PR2 for every fixed C. The
small q diagnostics cannot justify uniform support. Altering the scalar
risk while retaining this same uniform lottery is not a forward route.

The next real proof obligation is a genuinely balanced common-word
distribution, or a direct Gray recording bound. Uniform first-band linear
mean by numeric cover alone does not select an all-input word. The
conditional algebra above is not a completed research stage and does not
narrow the final asymptotic gap by itself.
