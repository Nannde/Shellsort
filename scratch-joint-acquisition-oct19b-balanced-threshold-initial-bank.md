# One balanced monotone field has a linear two-sided initial bank

2026-10-19. Proved common-field initial estimate for the live Ferrers transport potential. This does not prove whole-color drift, deterministic all-input color selection, acquisition, or a Shellsort asymptotic bound. No frozen registered file is changed.

Let q columns have distinct keys L_i<R_i, indexed 0,...,q-1. Cuts t classify a key as low if it is strictly smaller than t. All keys may be replaced by their ranks. Define

    S_i = {L_h:h<i} union {R_h:h>=i},
    t_i = the i-th zero-based smallest member of S_i,  0<=i<q.

For analysis also put t_q=+infinity. The field t_0,...,t_q is nondecreasing. Indeed S_(i+1) is obtained by replacing one member R_i by the smaller L_i; a single replacement moves every unchanged order statistic by at most one rank, so the (i+1)-st statistic of the new multiset is at least the i-th statistic of the old one. More directly, strictly fewer than i+1 members of S_i lie below t_i, and replacement adds at most one such member; hence the new statistic of rank i+1 cannot lie below t_i.

Because S_i has exactly i members below t_i,

    m_i := #{h>=i:R_h<t_i} = #{h<i:L_h>=t_i}.                    (B1)

Define the actual logarithmic field fee as in the root probe:

* HL_i if L_i>=t_i: d_i=#{h>=i:R_h<L_i}, denominator population m_i;
* LR_i if R_i<t_i: d_i=#{h<=i:L_h>R_i}, denominator population n_i=#{h<=i:L_h>=t_i};
* zero for a correct column.

Then

    sum_HL log((1+d_i)/(1+m_i)) <= q,
    sum_LR log((1+d_i)/(1+n_i)) <= q.                            (B2)

Consequently the ONE common field has total logarithmic fee at most 2q. With an additional constant C per erroneous column, its total fee is at most (C+2)q. In particular the variational minimum is bounded by this amount on every vertically held two-row entry.

## The monotone binary imbalance

For any numeric cut v define

    phi_k(v)=#{h<k:L_h>=v} - #{h>=k:R_h<v},  0<=k<=q.

Then phi_k(v)=k-#{z in S_k:z<v}, and

    phi_(k+1)(v)-phi_k(v)
       = 1_(L_k>=v)+1_(R_k<v) is either 0 or 1.                  (B3)

The upper bound 1 is exactly where the real vertical relation L_k<R_k is used. Also phi_i(t_i)=0. If t_k<=v then phi_k(v)<=0, and if t_k>v then phi_k(v)>=0. Equal-key boundary cases satisfy the weak inequalities as stated.

## Left errors form one forward interval family

For an HL column i, let e_i be the first k>i with t_k>L_i, which exists since t_q=+infinity. Introduce the time interval [i,e_i). Its earlier active population at time i is exactly

    b_i=#{h<i:L_h>=t_i}=m_i.

In fact L_h>=t_i implies t_h<=t_i<=L_h, so h was an HL column, and its interval remains active precisely while t_i<=L_h.

Let a_i=#{h<i:L_h>=L_i}; it is at most m_i. At its own numeric cut,

    phi_i(L_i)=a_i-d_i.

At k=e_i this imbalance is nonnegative. By B3,

    d_i-m_i <= d_i-a_i <= e_i-i.                                (B4)

Therefore its fee is at most log(1+(e_i-i)/(b_i+1)). Apply the proved interval-timeline competition lemma from scratch-root-oct19-interval-competition-timeline.md to these intervals on q time steps. This gives the first inequality of B2.

## Right errors form one reverse interval family

For LR_i, own R_i<t_i and L_i<t_i. Thus B1 implies

    n_i=m_i,   #{h>i:R_h<t_i}=n_i-1.                            (B5)

Let f_i be the largest k<i with t_k<=R_i. Such k exists because t_0=min_h R_h<=R_i, whereas an LR column cannot have i=0. In reverse physical time, introduce the interval starting at i and ending at f_i; its length is i-f_i. Its earlier active population is exactly

    b_i^rev=#{h>i:R_h<t_i}=n_i-1.

Indeed each such h was LR at its own time because t_h>=t_i>R_h, and it remains reverse-active precisely while the current threshold exceeds R_h.

Put c_i=#{h>=i:R_h<R_i}; own R_i is not counted here. Since R_i<t_i, B1 gives n_i>=c_i+1. Distinct keys imply

    phi_i(R_i)=d_i-c_i.

Since t_(f_i)<=R_i, phi_(f_i)(R_i)<=0. B3 consequently gives

    d_i-n_i <= d_i-c_i-1 <= i-f_i-1 <= i-f_i.                    (B6)

The actual denominator n_i+1 is at least b_i^rev+1 (indeed one larger). Thus its fee is at most log(1+(i-f_i)/(b_i^rev+1)). Apply the same interval-timeline lemma in reverse time, again on q steps, proving the second inequality of B2.

## Scope

This explicit construction closes only the simultaneous two-sided initial-bank question. The field need not itself have favorable whole-color drift; a drift proof may still need the minimizing field and its optimality conditions. The estimate does imply a rigorous linear initial bound for that minimum because it is no larger than the explicit field's fee. It does not justify minimizing each side at a different field.

The fresh script scratch_joint_acquisition_oct19b_balanced_field_probe.py constructs the literal field and checks its monotonicity and actual fee. Random bulk values motivated the proof, but B1--B6 and the interval-timeline lemma are the justification of B2.

## Direct harmonic strengthening

The same intervals prove sum_HL(H_d-H_m)<=q and sum_LR(H_d-H_m)<=q, with H_0=0. There is no need to bound harmonic differences by logarithms plus one. For HL, d-m<=l and b=m, so H_d-H_m<=sum_(u=1)^l 1/(b+u). At the u-th time of that interval the actual active population is at most b+u, and summing the reciprocals of active population over all intervals costs at most one per time step. For LR, b=m-1 and d-m<=l-1; the actual harmonic range is smaller than the same length-l timeline bound. Hence the harmonic version also has total initial fee at most (C+2)q, or 12q when C=10.

Transport subsequently used this direct harmonic statement in scratch-route-transport-word-oct19b-signed-clique-marginal.md to prove the distinct signed clique marginal's initial bound Pi<=2q. Its dynamical payment remains a separate question.

Fresh verification: all 2,520 vertically held q=4 states, followed by 100 random states at each q in {8,16,32,64,128,256}, checked the literal field, B1, both excess inequalities and the two fee bounds. The run covered 3,120 entries and returned zero failures. It imported only the live threshold-fee definition, not any frozen registered verifier.

There is also an immediate consequence for scratch-joint-acquisition-oct19b-expanded-threshold-partition.md: E1 and B2 imply that the independent expanded intervals admit a monotone transversal with probability at least exp(-2q), because the particular balanced field is compatible with exactly exp(-fee_log) probability. Thus the former probability interface is closed as well; no separate forest encoding is needed for that consequence.
