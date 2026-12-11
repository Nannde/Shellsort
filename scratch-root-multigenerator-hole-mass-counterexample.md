# §468 多生成元 Apéry-hole mass 不是共同 moves lower

2026-10-16。Root 独立检查 §466 向三种或更多 retained gaps 的推广。结论是一个重要的反例边界：即使所有 target-hole distances 都属于 retained semigroup 的孔洞，孔洞 weighted mass 及其一半也不能普遍作为同一输入的 target moves lower。共同线性扩展之间存在真实的 rank-poset 拥塞约束。新结果未 Lean 验证。

### 1. 最小 literal counterexample

取 retained gap 集合 (S=\{3,4\})、目标 gap (g=1\)、(N=11)。其正加法半群在 ([1,N)) 内的 holes 是
\[
 \mathcal H_S=\{1,2,5\},qquad
 U_S(N)=\sum_{h\in\mathcal H_S}(N-h)=10+9+6=25.
 \tag{468.1}
\]
若把 hole mass 的一半当作 lower，则会错误预测至少 (12.5) 次 moves。

然而普通输入
\[
 x=(1,0,5,3,2,8,6,4,10,9,7)
 \tag{468.2}
\]
同时保持 gap 3 和 gap 4；literal standard insertion 给出
\[
 W_3(x)=W_4(x)=0,qquad W_1(x)=12,qquad C_1(x)=21.
 \tag{468.3}
\]
对 (S)-sorted 输入的完整 position-poset 做线性扩展 dynamic programming，所有扩展中的 gap-1 最大 moves 也是 12。因此 (2W_{max}=24<U_S(N)=25)，连一半 hole mass 都不是普适 lower。

### 2. 多组边界核验

独立 verifier 对 (S=(3,4),(3,4,5),(4,5),(4,5,6),(3,5,7),(4,6,7)) 的小尺寸 poset 做 exact linear-extension DP；并穷举 (N=6,ldots,10) 的所有二元、三元 retained sets。共有 243 个 exact DP cases，其中 6 个明确满足 (2W_{max}<U_S(N))。literal counterexample、held-gap passes、最终 gap-1 排序均由独立 insertion kernel 复核。

### 3. 对主方向的影响

Apéry holes 仍然是必要的 semantic image data，但不能单独给出实际 traffic lower。必须同时追踪：同一 rank path 上的 nested ideals、endpoint Green-energy、不同 hole 的共同占用，以及后续 gap 的 signed inherited deficit。§433 的同模数 retraction 是目前正确接口；不能把多个 target 的 isolated Apéry source 相加。

因此 §468 关闭了一个看似自然但错误的 multi-generator lower 路线。它没有给出全 schedule upper 或 lower；标准 Shellsort 的 matching worst-case 问题和 uniform-random-original-input expected TOTAL 问题仍 OPEN/ACTIVE。

| verifier/source | SHA-256 |
|---|---|
| verify_root_multigenerator_hole_mass_counterexample.py | 1e6328d7b5e4fb9f321f3622257f9b530249b11083511bb8ece6f9d3fccca8ec |
| scratch-root-multigenerator-hole-mass-counterexample-audit.json | f5221a7d1f4493663d0cbf5c7677a5979e81d8ccb227a9de0e1bf6087ce011ae |
