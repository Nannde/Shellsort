# Continuation checkpoint through §487

2026-10-16。Goal 继续 ACTIVE；本 checkpoint 记录主线的真实正向接口，
不把 separated-block 定理扩大成 unrestricted matching 结论。

## §486：不等长 block stitching

任意不等长、连续且 rank-separated 的 blocks，在同一完整 gap word 的
每个 prefix 上保持 direct-sum actual state。moves 精确相加；标准
insertion comparisons 由局部 comparison 加上同一 actual history 中
扫到 block 边界的 local prefix-min 指标精确修正。固定 scan 数与 key
comparisons 已分离，避免了先前的错误固定比较公式。

## §487：atom/Green transport 的逐块闭合

对任意 divisor `d` 和非负 rank-interval kernel `f`，全部真实库存
`I_d^f`、pair-lag `J_a^f`、采样量 `T_{q,g}^f`、weighted move fee、
同-d endpoint dissipation 与非负余量 `R`，在同一 rank-separated actual
orbit 上逐 block 精确相加。外部 signed flux 也按同一轨道逐块分解；没有
重置 semigroup、uniform image 或另选 stage maximizer。

独立 verifier 通过 10,950 个不等长 block、重复/乱序 word、local
permutation、多个 divisor 和多个 rank kernels 的有限 cases。安全聚合
通过：§174–§487 连续，1229 个 display formula pairs，1132 个 registered
hashes，无 mismatches。

## 下一步

研究有限数量的 rank-interval 交错：保留 block 内 atom additivity，同时
把跨 block swaps 的 signed endpoint flux 显式作为 boundary leakage，尝试
证明它由共同 Green energy 或 initial cross-rank transport 一次支付。任何
这样的 lemma 必须继续保留 actual prefix records、R 的同 output 语义和
comparisons transfer；不能把 §487 的完全分离条件直接外推。

次方向仍严格区分 uniform ORIGINAL INPUT 与 random WORD；§485 的固定
arity 平均 moves bridge 不足以证明 TOTAL `O(N log N)`。反向结果、反例、
模型勘误和单一候选族排除不能结束任务。
