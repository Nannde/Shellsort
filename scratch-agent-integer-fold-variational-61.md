# Conditional variational facts for the two-sorted integer-fold merger

2026-10-11. Independent continuation after the exact fold theorem. The root fold proof is treated as a frozen dependency and is not modified. This note gives an exact pure-3 evaluation, a safe finite variational scan, and quantifier warnings. It does not claim that pure powers of 3 are globally move-optimal, nor an asymptotic lower for every odd word.

For a decreasing odd word (w) ending in 1, let (A_w(e)) be its centered-fold edge fee. The exact worst moves on all 2-sorted inputs, for (m=lfloor N/2floor), are

\[
\mathcal V_w(m)=\max_{1\le j\le m}\left(\sum_{e=1}^j A_w(e)+(m-j)A_w(j)\right). 
\tag{VF1}
\]

This is a minimax over one common word and one common attainer path. It is not a sum of independently chosen adversarial paths. If (V_w(j)) denotes the bracket, then

\[
V_w(j+1)-V_w(j)=(m-j)(A_w(j+1)-A_w(j)).
\tag{VF2}
\]

For the word (w_3) of descending powers of 3 below (2m), the fee (H(e)=A_{w_3}(e)) obeys

\[
H(3u)=H(u),\quad H(3u+1)=H(u)+1,\quad H(3u+2)=H(u+1)+1,
\tag{VF3}
\]

with (H(0)=0). This is minimum signed-ternary digit weight, not ordinary ternary digit sum. Put (j_k=(3^{k-1}+1)/2). Then

\[
D_k:=k j_k-\sum_{e=1}^{j_k}H(e)=\frac{(k+2)3^{k-2}-k}{2},\qquad V_{w_3}(j_k)=k m-D_k.
\tag{VF4}
\]

Since (D_k=\Theta(k3^{k-2})), the pure-3 word has (mathcal V_{w_3}(m)=\Theta(m\log m)): the lower bound uses the largest (j_k\le m), and the upper bound uses (H(e)\le1+\lceil\log_3(2m)\rceil). This is conditional on the fixed pure-3 word and does not prove a universal move lower.

Two shortcuts fail. For (w=(5,1)), (A_w(5)=1) while (H(5)=3), so pointwise domination by pure 3 is false. Also (sum_q\max_e a_q(e)) chooses a different edge at each pass and is not an attainable one-input cost; only VF1's single (j) is valid.

Comparisons retain an independent record term:

\[
C_q=W_q+N-q-R_q,qquad R_q\le\min(q,N-q),
\]

so (W_q+N-2q\le C_q\le W_q+N-q). The fold fee alone neither determines (R_q) nor transfers a move lower to comparisons.

The finite optimum scans below agree with all known small values, but their linear-looking windows are not extrapolated. A universal (Omega(N\log N)) move lower would require a new prefix-area or coding lemma for every decreasing odd subset. The fold identities alone do not supply it.

The companion verifier checks VF1--VF4, all-j pure-3 evaluation, exhaustive descending odd-subset scans at small (m), and the pointwise counterexample. It does not alter the frozen fold proof or assert an asymptotic optimization theorem.
