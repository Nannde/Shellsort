# A feasible whole-color logit perturbation of inverse-graph entropy

2026-10-19. Live root derivation, not registered or Lean-verified. This
supplies a genuine lower certificate for the entropy decrease of ONE
actual matching. It does not yet give a linear color-summed service
bound, a deterministic all-input word, or an improved Shellsort order.

Let G have source vertices L_i, sink vertices R_j and all actual
ordinary inversion edges of a fixed-role host. An actual matching
only lowers source keys and raises sink keys, so its output G' is a
subgraph of G on the same vertices. Put

    H(G)=min -sum_v log x_v,
    0<x_v<=1, x_L+x_R<=1 for every edge.

An optimizer exists; isolated vertices have x=1 and all other
coordinates are strictly between zero and one. The feasible constant
1/2 proves H(G)<=|V| log 2. Deletion of edges makes H nonincreasing.
Fix ONE optimizing x for G throughout the following argument.

## GE1. A monotone numeric logit perturbation is output-feasible

Let f be any nonincreasing function of the actual numeric key and
epsilon>=0. Define, using the REAL OUTPUT keys,

    logit x'_L = logit x_L + epsilon f(L_output),
    logit x'_R = logit x_R - epsilon f(R_output).

At a boundary x=1 use its continuous extension, which leaves it one.
For any output inversion, L_output>R_output and hence f(L)<=f(R).
The old constraint is equivalent to logit x_L<=-logit x_R. Adding
epsilon f(L) to the left and epsilon f(R) to the right preserves it.
Thus x' is feasible for the ENTIRE actual output graph, including all
other edges and all simultaneous successes. No isolated-gate drift
sum is being substituted for the matching output.

## GE2. Exact one-threshold admission certificate

Take f(z)=1_(z<t). Write lambda_v=1-x_v and use the same old vertex
weights on the actual output. Set

    T_t=sum_(L_output<t) lambda_L
          -sum_(R_output<t) lambda_R,
    V_t=sum_(vertices with output key<t) x_v(1-x_v).

For every epsilon>=0, GE1 and the exact logistic formulas give

    H(G)-H(G') >=
      -sum_(L_output<t) log[x_L+(1-x_L) exp(-epsilon)]
      -sum_(R_output<t) log[x_R+(1-x_R) exp(epsilon)].       GE2

This is also an exactly evaluable certificate, without a Taylor
approximation. A Bernoulli log moment-generating function with
parameter lambda has second derivative at s equal to

    lambda(1-lambda) exp(s)/(1-lambda+lambda exp(s))^2.

For |s|<=epsilon its ratio to lambda(1-lambda) is at most exp(epsilon).
Integrating the sharper bound at each intermediate |s| therefore
bounds the signed log sums in GE2 by their linear terms plus
V_t(exp(epsilon)-1-epsilon). Consequently

    H(G)-H(G') >= epsilon T_t
                          -V_t(exp(epsilon)-1-epsilon).   GE3

If T_t>0 and V_t>0 choose epsilon=log(1+T_t/V_t), obtaining

    H(G)-H(G') >=
      (V_t+T_t)log(1+T_t/V_t)-T_t
      >= T_t^2/[2(V_t+T_t)].                              GE4

For T_t<=0 the choice epsilon=0 supplies zero. If V_t=0, all relevant
old coordinates are one and T_t=0. Indeed any positive lambda belongs
to a nonisolated vertex with 0<x<1. Thus the displayed positive case
does not divide by zero. The scalar inequality in GE4 follows by
integrating log(1+u)>=u/(1+u), or differentiating the two sides.

## GE3. The overload is an exact real crossing mass

On the ENTRY keys the same monotone tilt is feasible and x is an
optimizer. Its right derivative implies

    T_entry(t)<=0.

One actual gate A=L_p>B=R_j changes membership below t precisely when
B<t<=A. At such a cut the source acquires its low indicator and the
sink loses its low indicator. Thus for the whole matching

    T_output(t)=T_entry(t)
       +sum_(successful gates B<t<=A)(2-x_Lp-x_Rj).         GE5

Every summand is at least one because its ENTRY inversion was an
edge and x_Lp+x_Rj<=1. Equations GE2--GE5 retain one optimizing
vector, one numeric threshold and one actual simultaneous matching.
They do not independently maximize different endpoint states.

For a star K_(1,m), x_source=1/(m+1) and x_sink=m/(m+1).
After the source exchanges with the k-th smallest of the m sinks,
the cut immediately above that exchanged sink has

    T=(m-k+1)/(m+1),
    V=k*m/(m+1)^2 <=1.

For k<=m/2, T is bounded below by an absolute constant, so GE4 gives
constant entropy admission for at least half of the m possible
partners. This explains how the certificate handles a high-degree
essential source without a false essential-degree upper bound.

## GE4. What is still needed

The initially considered route was to bound the sum over colors of
these certificates below by a constant times the current inverse-edge
count. GE6 below disproves that route, even for the actual graph
entropy decrease itself. A successful use must account for whole-history
service lag or use a further stock. The feasible
logit argument itself works for every fixed-role inversion host; it
does not fill missing edges of a sparse support or assert a universal
linear bound there. Across changing role banks even the underlying
graph can acquire edges, which must be paid separately. Scans and
deterministic all-input word extraction remain separate obligations.

## GE5. Whole monotone perturbations remain feasible certificates

GE1 allows ANY nonincreasing real f, including negative values; it
does not require a nonnegative threshold indicator. The exact loss
is the sum of the source terms

    log[x_L+(1-x_L)exp(-f(L_output))]

and the sink terms with exp(+f(R_output)). Minimizing this convex
loss over the monotone numeric sequence is a one-dimensional isotonic
logistic problem. Every explicit monotone candidate, whether optimal
or not, supplies a valid lower certificate by negating its loss.
The fresh numerical PAVA routine in scratch_root_oct19_graph_entropy_logit.py
only uses this certificate property. Its numerical optimality is not
needed for a mathematical upper bound on the actual output entropy.

## GE6. Why even exact entropy has genuine service lag

Fix k>=2, q=k^2+1. Place k active sources at positions p_i=i,
0<=i<k, and k active sinks at positions j_l=k(l+1), 0<=l<k.
All active source keys exceed all active sink keys. All remaining
source keys are extremely low and all remaining sink keys extremely
high, distinct, so every column is vertically held and the ONLY
ordinary inverse component is K_(k,k). All differences j_l-p_i are
distinct: equality forces k(l-l')=i-i', hence i=i' and l=l'. Thus
each actual nonzero physical color has precisely one successful gate.

The entry entropy is 2k log 2. If the chosen source is not the
numeric maximum and the sink is not the numeric minimum, the output
still has a perfect matching on all 2k active vertices. Match the new
low source to a remaining lower sink, a remaining higher source to
the new high sink, then match the remaining k-2 pairs in the complete
unaffected rectangle. A perfect matching gives entropy >=2k log 2
by x_u x_v<=1/4 on each disjoint edge, and constant x=1/2 attains it.
Therefore that color's entropy decrease is exactly ZERO.

Only the 2k-1 colors incident to the maximum source or minimum sink
can have nonzero decrease. Each decrease is at most 2 log 2, because
the untouched K_(k-1,k-1) remains. Consequently

    sum_all_actual_colors [H(G)-H(G_color)]
                  <= (4k-2)log 2,
    number_of_current_inverse_edges = k^2.

No absolute positive drift constant times the full inverse-edge
count exists for H, including on this complete ordinary Ferrers host
with a vertically held entry. Neither a stronger numerical optimizer
nor multiple monotone thresholds can repair that one-step assertion.
This is a boundary on the local certificate, not on the true expected
whole-path cost or the monotonicity of the entropy bank. It requires
a genuine lagged-service argument if the bank is to be used further.
