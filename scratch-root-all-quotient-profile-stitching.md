# §474 任意 quotient layers 的 exact profile stitching

2026-10-16。Root 接 §470、§473，将 high-first 的四段式推广到所有 (d\ge0) quotient blocks。新结果未 Lean 验证。

### 1. Quotient-block profile

令首 gap (q=2r+1)、suffix profile (B=A_Q)。对每个 (d\ge0)，首 fold 的 physical block 是
\[
 I_d=[dq-r,dq+r]\cap[1,m].
 \tag{474.1}
\]
对 (e=dq+sin I_d)，其中 (-r\le s\le r)，有 exact same-history profile
\[
 A_{qQ}(dq+s)=d+B((-1)^d s).
 \tag{474.2}
\]
不同 (d) 的 (I_d) 按 physical order 连续排列；这保留了每个 quotient layer 的 orientation flip 与 suffix residual，不进行 image reset。

### 2. Prefix sums and worst functional

令 (d_j) 为包含 (j) 的 quotient block。将完整 blocks 的 arithmetic fee (d|I_d|) 与 suffix profile prefix 按 (474.2) 累加，即得到 exact
\[
 P_{qQ}(j)=\sum_{e\le j}A_{qQ}(e),
 \qquad
 V_m(qQ)=\max_j\{P_{qQ}(j)+(m-j)A_{qQ}(j)\}.
 \tag{474.3}
\]
这是真实 whole-word binary worst functional 的 finite formula；§473 是仅包含 (d=0,1) 的特例。它仍只是计算接口，不给任意 word 的渐近 bound。

| verifier/source | SHA-256 |
|---|---|
| verify_root_all_quotient_profile_stitching.py | 086619ec7a24b686b1c6d0c774f1650b46dcead4457cf0cae565d9a19ab00742 |
