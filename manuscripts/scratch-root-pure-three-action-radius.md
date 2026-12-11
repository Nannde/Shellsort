# §469 纯三进制 fold 的 exact bounded-action 半径

2026-10-16。Root 接 §273 与最近的 canonical signed-action oracle。对 word
\[
 Q_k=(3^{k-1},3^{k-2},\ldots,3,1)
 \tag{469.1}
\]
定义 (A_k(e)) 为 edge (e) 沿整个 exact fold word 的 quotient-action 总和，(E_k(e)) 为最终 edge。

### 1. Exact radius recurrence

令
\[
 R_k=\frac{3^k-1}{2},\qquad R_{k+1}=3R_k+1.
 \tag{469.2}
\]
则对所有 (0\le e\le R_k)，有
\[
 E_k(e)=0,\qquad A_k(e)\le k,
 \tag{469.3}
\]
并且 (e=R_k+1) 的 action 恰为 (k+1)。证明按首 gap (q=3^{k-1}=2r+1) 归纳：

* (0\le e\le r=R_{k-1}) 时首 quotient (d=0)，直接使用 (Q_{k-1})；
* (r<e\le q+r=R_k) 时首 quotient (d=1)，输出 (q-e\in[0,r])，再使用 (Q_{k-1})；
* (e=R_k+1=q+r+1) 时首 quotient (d=2)，输出 (-r)，而剩余 word 在 (|r|=R_{k-1}) 上恰付 (k-1)，总 action 为 (k+1)。

因此 (R_k) 是 (K=k) 的 exact contiguous bounded-action radius，而非有限拟合。

### 2. Binary merger consequence

对 (N=2m) 或 (2m+1)，若 (m\le R_k)，§273 的 exact worst functional 给出
\[
 \max_{x\in\operatorname{Fix}(2)}W_{Q_k}(x)
 \le km,
 \tag{469.4}
\]
并且 (m=R_k) 时 edge action 已达到 (k)，所以这个 bound 在 action 层面 sharp。取最小 (k) 使 (R_k\ge m)，得到纯三进制 binary merger 的 all-size (O(N\log N)) moves upper；它不是 (O(N)) upper，也没有说明它是 move-optimal。

### 3. 独立复现和范围

`verify_root_pure_three_action_radius.py` 独立实现 integer fold，检查 (k\le12) 的全部 (0\le e\le R_k+1)，并用 literal insertion 检查小尺寸的 2-sorted inputs。该结果只校准 exact fold 的闭式半径；稀疏非均匀 word 是否能把 action radius 的增长从 (3^k) 改善到更慢的尺度，仍是 binary move-only 的关键开放问题。

| verifier/source | SHA-256 |
|---|---|
| scratch-root-pure-three-action-radius-audit.json | 8dc97e76b6d92337a55825f2e5e85f2f62817144a9aee66deb5a612704182bd0 |
| verify_root_pure_three_action_radius.py | 2634b005ab431689347798397b81ab07a77ddcc079323575280ad43e057105e7 |
