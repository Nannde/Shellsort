# §470 首趟 fold 的 exact weighted occupation decomposition

2026-10-16。Root 接 §273、§469，目标是把 binary edge action 写成可跨尺度累积的同一轨道 occupation。新结果未 Lean 验证。

### 1. Edgewise chain rule

令首个 active odd gap 为 (q=2r+1)，suffix 为 (Q)。对任意 signed edge (e)，记
\[
 d_q(e)=\left\lfloor\frac{e+r}{q}\right\rfloor,
 \qquad E_q(e)=(-1)^{d_q(e)}(e-q d_q(e)).
 \tag{470.1}
\]
则同一个 actual fold word 的 edge action 满足 exact identity
\[
 A_{qQ}(e)=|d_q(e)|+A_Q(E_q(e)).
 \tag{470.2}
\]
这里 (A_Q) 作用于 signed residual，且 (A_Q(-e)=A_Q(e))。没有 stage-wise maximum、image reset 或独立 source。

### 2. Physical finite-window weighted form

对 (1\le e\le m)，定义真实 preimage multiplicity
\[
 n_{m,q}(v)=\#\{e\in[1,m]:E_q(e)=v\},
 \qquad
 D_m(q)=\sum_{e=1}^m |d_q(e)|.
 \tag{470.3}
\]
把 (470.2) 对同一 finite edge window 求和，得到
\[
 \boxed{
 \Sigma_m(qQ):=\sum_{e=1}^m A_{qQ}(e)
 =D_m(q)+\sum_{v=-r}^{r}n_{m,q}(v)A_Q(v).
 }
 \tag{470.4}
\]
所有 (n_{m,q}) 都来自首趟真实 fold；它们不能替换成均匀 residue law。这个式子把 suffix occupation 按 actual rank/residue traffic 加权，正是 §468 静态 Apéry-hole mass 缺失的共同约束。

当 (q>m/2) 时首趟 quotient 只有 0 或 1，且对 (1\le v\le(q-1)/2)，每个有效 pair (v,q-v) 的 multiplicity 是两个；因此 (470.4) 退化为真实的 pair reflection budget。对小 q，(n_{m,q}) 记录多层 quotient preimages，不能用单一 pair constant 代替。

### 3. Scope and verification

`verify_root_weighted_fold_occupation_decomposition.py` 独立实现 signed fold、literal preimage multiplicity、完整 suffix action 和 ordinary insertion，检查随机 whole words、重复 gap、signed edges、odd/even N 以及 (q>m/2) 与 (q\le m/2) 两个分支。该 identity 是 binary actual-orbit 的 exact accounting interface，不是最终 asymptotic lower；下一步要从 (n_{m,q}) 的跨尺度乘积得到 Green/Carleson occupation bound。

| verifier/source | SHA-256 |
|---|---|
| verify_root_weighted_fold_occupation_decomposition.py | d703ac14f4d1fbabd21da5985cb3d155eb0bd52d6c51947e33adb9cc02c45b33 |
