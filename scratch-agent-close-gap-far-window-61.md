# Close actual paid records do not compress far producer birth windows

Root proposed the basic far coset construction; this note independently
checks it, adds a paid previous-pass preimage and a constant-mean-footrule
variant. The existing M4 net-packet birth algebra is used, not claimed as new.
This is a counterexample to a LOCAL producer-window inference, not to the
jointly spectral candidate's aggregate O(B) objective.

## 1. One exact construction with two chain lengths

Let Q>=8 be a power of two, c>=8 a power of two, N=cQ, and q=Q-1.
Define a permutation p of Q residues with

    p(0)=3Q/4, p(Q-1)=5Q/8,
    p(r)=Q/2+(r-Q/4), for Q/4<=r<3Q/8.

Fill the remaining residues and unused p-values in increasing order.
Define the target state

    y[r+kQ]=c p(r)+k, 0<=r<Q, 0<=k<c.

Each Q-residue chain occupies a disjoint rank interval of length c in
increasing order. Therefore y is fixed by every old binary gap >=Q.

The cases c=Q and c=8 give respectively N=Q^2 and N=8Q.
The second has the uniform entry bound

    F(y)<=N^2/2=4NQ,

so its mean displacement parameter psi in F<=NQ psi is at most 4.
Small mean entry footrule alone therefore does not restore the local
window inference discussed below.

## 2. The first actual q-swap is a full far stall

Standard q-insertion starts at end=q. It exchanges positions 0 and q,
whose ranks are

    A=y[0]=3N/4, B=y[q]=5N/8.

Both homes lie more than q to the right of either physical endpoint.
Hence the exchange has

    Delta F=0, beta_near=0, beta_far/q=1,

and its elementary far-stall score is exactly 1.

Let the dyadic child rank packet be

    J=[N/2,3N/4), with halves
    J_low=[N/2,5N/8), J_high=[5N/8,3N/4).

Let K_J count high-half keys physically before low-half keys.
A is outside J, while B is in its high half. Moving B from q to 0 crosses
exactly Q/8 low-half J keys, at positions

    Q/4, Q/4+1,...,3Q/8-1.

Thus the first exchange creates exactly Q/8 NET child-packet inversions:

    K_J(after first swap)-K_J(before)=Q/8.

Their new physical spans are those same positions, all in [Q/4,3Q/8).
They are Theta(Q), while the record decrement Q-q is exactly 1.
This is a true net packet birth count; it is not a raw pair-birth count
whose same-half removals still need cancellation.

## 3. Make the preceding complete Q-pass actually paid

Define original input z by swapping y's positions 0 and Q. Their target
ranks are A and A+1.

The Q-chain parity streams remain increasing, so every higher binary gap
>=2Q fixes z. The actual complete Q-pass makes exactly one exchange at
positions 0,Q and returns y. It too is a full far stall:

    Delta F=0, beta_near=0, beta_far/Q=1.

Both exchanged ranks A,A+1 are outside J, so K_J is unchanged by this
preceding complete pass. The next actually paid record q=Q-1 starts with
the first far swap and the Q/8 net child births just proved.

Consequently an O(Q-q) local producer birth window does not follow from:

- preserved previous-Q sortedness;
- every larger binary anchor being sorted;
- the preceding complete record actually having paid;
- both consecutive paid records containing a far stall;
- even the constant mean-entry-footrule bound of the c=8 variant.

Full mixed-band constraints or a genuinely aggregated temporal payment
would have to be used in addition.

## 4. Exact limitation of the counterexample

The first-swap births may be removed by later exchanges in the same q-pass.
No asymptotic lower for the complete q-pass's NET packet births or its
endpoint far traffic is asserted here. The verifier records those complete
quantities precisely to keep this distinction visible.

For c=Q, later cleanup is substantial in the finite audit; for c=8 the
complete packet stock can increase, but each recorded complete pass still
has only O(N)-scale cost at those finite parameters. No rate is fitted.
The construction does not refute an aggregate band upper of the proposed
form CN r_M+CN psi^2. It excludes shrinking every producer window to the
gap decrement as the justification for such an upper.

## 5. Independent reproduction

verify_agent_close_gap_far_window_61.py writes
scratch-agent-close-gap-far-window-audit-61.json. For Q=8,16,32,64,128 it
checks c in {8,Q}, nine distinct cases:

- exact coset rank permutation and every inert higher binary prefix;
- the complete paid Q-pass preimage, its output, and far-only traffic;
- the first actual q-pass exchange and exact Q/8 child net birth count;
- every born physical span;
- the complete q-pass cost, endpoint far traffic, and packet stock afterward.

No frozen verifier is modified or rerun.
