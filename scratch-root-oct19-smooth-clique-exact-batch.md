# Exact own-source and remote terms for the smooth signed-clique kernel

2026-10-19. Root analytic continuation of SC. This is an exact whole
actual matching identity, not a favorable drift claim or an asymptotic
Shellsort upper. It retains the same pre-pass input and actual output.

Use the Ferrers physical host (k,j), k<=j, with fixed source/sink
roles. For an arbitrary numeric value v define

    P_j(v)=#{h<=j:L_h>=v},
    D_j(v)=#{h>j:R_h<v},
    n_j(v)=P_j(v)+D_j(v)+1,
    T_k(v)=sum_(j>=k,R_j<v) 1/n_j(v).

The entry expression T_k(v) is used below only for v<=L_k; its own
source is therefore included in P_j(v) whenever j>=k. The smooth
kernel is Xi=sum_k T_k(L_k). The signed-clique max kernel satisfies

    Pi/2 <= Xi <= Pi,

because max(P,D+1)<=P+D+1<=2max(P,D+1). This comparison controls
initial capacity; it does NOT transfer a drift between the kernels.

## SB1. An isolated source update has an exact entry row formula

A successful gate (p,l) has entry A=L_p>B=R_l. The post-swap row
of source p is exactly the ENTRY expression T_p(B). Replacing A
by B leaves its own indicator in every P_j(B) equal to one; replacing
R_l=B by A leaves its indicator in every D_j(B) equal to zero.
Every other key in that isolated swap is unchanged. Thus its own
source-row decrease is exactly T_p(A)-T_p(B), with no approximation
of a changing future denominator.

## SB2. One actual full matching, including all denominator deaths

Let M be the successful submatching of one actual physical color.
Write (p,l,A,B) for its gates. For each source k let v_k be its ACTUAL
output value: B if it succeeds, otherwise L_k. All quantities below
are evaluated on the single entry, at that particular value v_k.

For a numeric v put

    F_v=#{(p,l,A,B) in M: B<v<=A},
    C_j(v)=#{(p,l,A,B) in M: B<v<=A, p<=j<l},
    h_j(v)=F_v+C_j(v).

Every binary crossing deletes one prefix-high source when p<=j
and one future-low sink when l>j. Since p<=l, their total indicator
is 1+1_(p<=j<l). Consequently the exact post-matching denominator is

    n'_j(v)=n_j(v)-h_j(v).                           SB2

For a moved source k, its own gate has B=v_k and is not a crossing
at this cut. Its own high indicator remains one, as required. This
point prevents double counting its own update.

Let J_k be the entry inverse sinks j>=k,R_j<v_k. Let K_k be those
j in J_k whose actual sink output is at least v_k. They are precisely
the inverse row edges deleted by a cross-v_k gate at their sink.
Every j in J_k\K_k remains an inverse edge and has denominator at
least two after the matching. The exact row identity is

    T_k(v_k)-post_row_k
      =sum_(j in K_k) 1/n_j(v_k)
       -sum_(j in J_k\K_k)
          h_j(v_k)/[n_j(v_k)*(n_j(v_k)-h_j(v_k))].     SB3

Summing gives the exact WHOLE-COLOR decrease

    Xi(entry)-Xi(output)
      =sum_k [T_k(L_k)-T_k(v_k)]
       +sum_k sum_(j in K_k) 1/n_j(v_k)
       -sum_k sum_(j in J_k\K_k)
          h_j(v_k)/[n_j(v_k)*(n_j(v_k)-h_j(v_k))].     SB4

The three terms are own-source threshold service, killed row edges,
and exact surviving-edge denominator regeneration. The last term
includes the full same-color interaction through h=F+C. Replacing
it by a sum of one-edge linearizations would undercount it.

SB4 is valid for arbitrary distinct ordinary keys; vertical L_i<R_i
is not needed for this identity. It provides a concrete analytic
target for joint summation over the one actual next-color law.
None of its signed terms has been asserted to be paid separately.
The remaining constructive obligation is a uniform positive joint
service bound, followed by efficient support/priority selection and
the full-word scan and acquisition bills.
