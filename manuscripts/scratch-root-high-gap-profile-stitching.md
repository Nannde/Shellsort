# §473 高首 gap 的 exact prefix-tail profile stitching

2026-10-16。Root 接 §471，直接处理 §273 worst functional，而不只处理 Σ。新结果未 Lean 验证。

### 1. Four-piece profile

令首 gap q=2r+1，并加强入口条件为
\[
 m+r<2q \quad\Longleftrightarrow\quad q>(2m-1)/3.
\tag{473.0}
\]
令 suffix action profile 为 B(v)=A_Q(v)，1<=v<=r。此时首 fold 的 quotient 只有 0 或 1，故同一 actual orbit 的完整 profile 满足
\[
 A_{qQ}(e)=
 \begin{cases}
 B(e),&1\le e\le r,\\
 1+B(q-e),&r<e<q,\\
 1,&e=q,\\
 1+B(e-q),&q<e\le m.
 \end{cases}
 \tag{473.1}
\]
这保留了首趟的 prefix order、reflection orientation 和 suffix residual；没有独立重选输入。 仅有 q>m/2 时可能出现 d=2，不能使用此四段式。

### 2. Exact worst functional transfer

将 (473.1) 逐项累加即可得到 (P(j)=\sum_{e\le j}A_{qQ}(e))，从而
\[
 V_m(qQ)=\max_{1\le j\le m}\{P(j)+(m-j)A_{qQ}(j)\}.
 \tag{473.2}
\]
因此 high-first branch 的 (V) 可以由一个 radius (r) 的 suffix profile 完整计算；§471 的 (Sigma) lower 是其求和投影，而不是替代品。

| verifier/source | SHA-256 |
|---|---|
| verify_root_high_gap_profile_stitching.py | 24f068bec72ec57af63e672609f96a87b0752a8c61bef0ff858d23f823010218 |
