# §472 首趟 fold quotient 与 preimage multiplicity 的闭式

2026-10-16。Root 接 §470–§471。新结果只是 exact integer arithmetic interface，未 Lean 验证。

### 1. Closed first quotient fee

令 (q=2r+1)，(m=aq+b)，(0\le b<q)，并令
\[
 T=m+r=Aq+B,qquad 0\le B<q.
 \tag{472.1}
\]
则首趟 total quotient fee
\[
 D_m(q)=\sum_{e=1}^{m}\left\lfloor\frac{e+r}{q}\right\rfloor
 =q\frac{A(A-1)}2+A(B+1).
 \tag{472.2}
\]
这直接来自 (sum_{t=0}^{T}\lfloor t/q\rfloor)，因为 (0\le t\le r) 的项全为零。

### 2. Closed multiplicity kernel

对任意 signed residual (-r\le v\le r)，首趟 physical preimages 恰由
\[
 n_{m,q}(v)=\#\left\{d\ge0:
 1\le qd+(-1)^d v\le m\right\}
 \tag{472.3}
\]
给出。代入 §470 的 exact decomposition 即可在整数算术中计算所有 suffix weights；当 (q>m/2) 时 (472.3) 立即给出 §471 的两个基础 preimages以及可能的第三个 (q+v) preimage。

| verifier/source | SHA-256 |
|---|---|
| verify_root_fold_quotient_closed_form.py | 859f3bccf55c32f234e1c8d8c15ba7fc516e91bce564b7e26c7dba315359a72f |
