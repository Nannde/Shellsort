# §471 高首 gap 的 exact multiplicity corollary

2026-10-16。Root 接 §470。这里抽取首 gap (q>m/2) 时的真实 preimage lower；它是同一 actual fold 的 weighted occupation，不是独立 stage maxima。新结果未 Lean 验证。

### 1. Pair multiplicity

令 (q=2r+1)、(q\le m)，并令 suffix 为 (Q)。对每个 (1\le v\le r)，首 fold 至少有两个 physical preimages：
\[
 e=v,qquad e=q-v,qquad E_q(e)=v.
 \tag{471.1}
\]
若 (m\ge q+v)，还会出现负 residual 的第三个 preimage (e=q+v)，但 lower 不需要它。

### 2. Same-history weighted lower

将 §470 的 exact decomposition 与 (471.1) 合并，得到
\[
 \boxed{
 \Sigma_m(qQ)
 \ge D_m(q)+2\Sigma_r(Q),
 \qquad r=(q-1)/2,quad q>m/2.
 }
 \tag{471.2}
\]
这里 suffix (Q) 必须在 residual window ([1,r]) 上真正归零；否则原 word 不能完成对应的 Fix(2) edge sort。额外的 (e=q+v) preimages 只增加右侧费用。

这个 corollary 只控制 total weighted occupation，不能单独控制 §273 的 prefix-plus-tail worst functional (V)。它提供了高首 gap 分支的真实递推；低首 gap 分支仍由 (D_m(q)) 和 §470 的完整 multiplicity kernel处理。

| verifier/source | SHA-256 |
|---|---|
| verify_root_high_first_gap_multiplicity.py | ee85f40525e4d50a67f085e36c50e7f09e057b1fde709cff3c031d9caab110dc |
