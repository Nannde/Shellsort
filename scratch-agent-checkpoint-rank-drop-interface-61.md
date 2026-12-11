# Checkpoint rank-drop interface for close anchored records

Let (m) be a completed anchor gap and consider a later complete record
(q\in[m/2,m)). At the checkpoints before and after the q-pass, assume the
state is m-sorted. For rank threshold (a), let (c_r(a)) be the number of
ranks below (a) in residue chain (r\pmod m), and define

\[
E_a=\sum_{r=0}^{m-1}c_r(a)^2,
\qquad D_a=E_a^{\rm pre}-E_a^{\rm post}.
\]

Complete q-insertion moves every below-threshold token left along its q-chain.
The tail identity

\[
\sum_r(c_r(a)-k)_+
 =\#\{\text{below-a tokens in physical positions }[km,N)\}
\]

therefore makes every tail sum nonincreasing. Equal total mass gives
majorization, so (D_a\ge0) for every (a). Since adding rank (a) to an
m-sorted chain of row (k_a=\lfloor p_a/m\rfloor) increases (E) by

\[
2k_a+1,
\]

we have

\[
D_{a+1}-D_a=2(k_a^{\rm pre}-k_a^{\rm post}).
\tag{RD1}
\]

Hence

\[
\operatorname{TV}(D)=\sum_a|D_{a+1}-D_a|
 =2\sum_a|k_a^{\rm pre}-k_a^{\rm post}|.
\tag{RD2}
\]

For close records, the checked geometric bound is

\[
W_q\le N+\operatorname{TV}(D),
\qquad
\operatorname{TV}(D)\le {4q\over m}W_q+2N\le4W_q+2N.
\tag{RD3}
\]

The first inequality uses (m\le2q), the row/residue decomposition of token
displacements, and the close-record integer step bound. The reverse inequality
uses (m|k_a^{\rm pre}-k_a^{\rm post}|
\le|p_a^{\rm pre}-p_a^{\rm post}|+m-1) and total displacement at most
(2qW_q). More generally, the fixed complete-pass footrule bound gives
(W_q\le D_{\rm net}/q\le2W_q) for any (q); the restriction (q\ge m/2)
is needed only for the row-step estimate (W_q\le N+\operatorname{TV}(D)).

This is a strict checkpoint interface. It does not imply that
\(\sum_j\operatorname{TV}(D_j)\) is bounded by
\(\operatorname{TV}(\sum_jD_j)\); rank-drop profiles can move in different
coordinates at different stages. A full-word (O(B)) proof still needs a
temporal packing bound for these nonnegative rank-drop profiles.

For a descending dyadic-anchored word, every non-top band
(q\in[m/2,m)) enters after its anchor (m), so RD1--RD3 apply at each
checkpoint. The top band (q>N/4) has q-chain length at most four and can be
paid directly by its (O(N)) per-record inversion capacity. Boundary claims
must keep this top-band exception explicit.
