# 集中混合、稀疏尺度锚点的具体候选：扫描达到 Poonen 阶，实际最坏费用未证明

2026-10-11。Root 在 §331 后继续正向研究。此前 §330 的静态逐趟谱价格
障碍要求旧 band 趟数与当前趟数可比；本实验具体探索不满足这个假设的
架构，同时保留每个输入的完整 actual orbit。不是新的编号定理，也不是
候选复杂度结论。所有“worst”字段均只指测试集合内的最大值。

## 1. 固定词的明确构造

N≥2，H=ceil(log2 N)，K=ceil(log2(H+2))，R=ceil(H/K)。
使用 §331 后新增的 `scratch-root-burst-gap-candidate-experiment.py`
中的 `candidate(N, seed=332061)`，其返回结果就是本实验的完整固定词。

在 j=0,...,H−1 的尺度 m=2^(H−j)，加入合法的锚点 m 与 m−1。
每逢 j≡0 mod K，才在 [m/2,m) 中加入一组较密增量：
将整数区间均分成 min(R,m/2) 个不相交整数 cells，每 cell 使用
只依赖 N 和固定 seed 的 PRNG 选一个整数。过滤 q≥N 或 q≤0，加入 1，
统一去重后按递减顺序执行。增量完全独立于输入；PRNG 定义了一个确定的
候选，未用它声称概率存在定理或谱混合保证。源码和输出完整 gaps 保存。

因此所有 N 都有一个合法完成排序的固定词 Q_N，任意 N 由同一个定义
处理。含最终 gap1 只保证完成排序，不保证费用。每组之间的尺度比约为
2^K=Theta(H)，它与旧每个 band 都采样的架构不同。

## 2. 可以严格确认的扫描预算

完整词的实际趟数 P_N≤2H+ceil(H/K)R+1。因此

    B_N=Σ_(q∈Q_N)(N−q)≤NP_N
       =O(N[H+H²/K²])。

并且渐近下界同阶：取底部 2H/3 个尺度中 j≡0 mod K 且 m≥8R 的
burst。这样的尺度有 Theta(H/K) 个，每个含 R 个不同整数 cell 选择。
各 burst 的 gap 区间彼此不相交。最多两个选中整数与该 band 的 m−1
或下一个尺度 m/2 锚点重合，故每组贡献至少 R−2 个实际不同的 gap。
这些尺度对所有充分大 H 都满足 q≤N/2，每个扫描数 N−q≥N/2。
因此 B_N=Omega(NH²/K²)。由于 H=o(H²/K²)，得到

    P_N=Theta((log N/loglog N)²),
    B_N=Theta(N(log N/loglog N)²)。

固定小 N 仅改变常数。这里证明的是 mandatory comparison scans，
不是 actual moves，也不是 actual comparisons 上界。要达到最优比较阶，
仍须证明同一 Q_N 对所有输入 max W_Q=O(B_N)。

K 个 band 间隔内只有锚点，而 burst 多达 R 个 generators，旧 §330 的
统一 |G_k|≤kappa r 假设不能跨所有当前 band 成立。这只是说明该旧定理
不能直接排除它，不是证明候选绕过了实际代价。静态 inverse-gap 逐趟
付款仍可能太大；本候选最有用的目标是 actual occupation 的 burst 间预算。

## 3. 小到百万规模的完整 distinct-rank actual orbit

C++ runner `scratch_root_burst_gap_candidate_runner.cpp` 逐 chain 计算
精确 inversion 数并输出完整排序结果；standard insertion comparisons 用
精确 identity C_q=W_q+(N−q)−R_q，其中 R_q 是该输入 chain 的非 root
prefix-minimum records。每个输入仅初始化一次，全部 gap 真实执行，包括
无 move 的趟。最终检查 identity。N≤256 的所有测试类另执行 literal
insertion，逐趟 moves、全部 comparisons 及最终输出与 runner 独立一致。

基础测试包括 identity、reverse、halfrotation、bitreverse、固定随机排列、
lex-residue、多个尺度的 affine tents、ordered-prefix/reversed-tail、
各尺度块内 reverse。这些代表来源并不覆盖所有排列。

| N | P | 基础集合内最贵输入 | moves | comparisons | scans |
|---:|---:|---|---:|---:|---:|
| 2048 | 28 | lex-period-32 | 32264 | 75521 | 46148 |
| 8192 | 36 | lex-period-64 | 119368 | 356363 | 243803 |
| 32768 | 38 | lex-period-64 | 845168 | 1882238 | 1073134 |
| 131072 | 45 | lex-period-128 | 4868268 | 9808032 | 5090820 |

另一个 growing-period sweep 固定 N=2^H，在多个 d=2^t 上测试 increasing/
bitreverse/random 的 residue-order permutation，输入为
rank at i = pi(i mod d)*(N/d)+floor(i/d)。它们初始 d-sorted，但整个
真实 word 可改变它们，没有先换成来源类上界。

| N | growing-period 集合内最贵输入 | moves | comparisons | scans |
|---:|---|---:|---:|---:|
| 65536 | residue-1024-increasing | 2267832 | 4490475 | 2343798 |
| 262144 | residue-256-increasing | 9615500 | 20542958 | 11231357 |
| 1048576 | residue-64-increasing | 37629242 | 87976310 | 51420941 |

这些比值不构成 asymptotic boundedness；测试数据不能代替 max over S_N。

## 4. 全前缀 fixed 的 principal ideal 检验

对每个 target q，用其真实全部 earlier gaps 生成普通加法半群 S。
对 block length l 的低秩集合取 I={l−1−s:0≤s<l,s∈S}。
它对每个 oldgap 的 predecessor 封闭。将 I 中元素按 physical order
赋予较低 rank、补集按 physical order 赋予较高 rank，即得同时固定
全部 earlier gaps 的实际 distinct 输入。再用 consecutive rank blocks
平铺到 N，末尾保留较大 ordered tail；跨 blocks 不会产生逆序。

所以实际全部 oldpasses 都没有 moves，不假设它们被删除。target 的
inversions 恰等于该 block 的 binary inversion 数。本探针对所有
1≤l≤N 计算这个特定 principal family 的最大平铺 target 成本，选出一条
最贵来源，再用完整 numerical runner 执行全 word。不能把各 target
的最大值相加；JSON 中独立保存所选来源的 completeOrbit。

| N | 所选 target q | block length | target moves | whole moves/scans |
|---:|---:|---:|---:|---:|
| 8192 | 28 | 620 | 9113 | 0.1447685 |
| 32768 | 32 | 2016 | 65696 | 0.2796743 |
| 131072 | 120 | 6548 | 257340 | 0.1617421 |
| 524288 | 470 | 43573 | 1422768 | 0.1821900 |

这确认了某些 gap 可付大于 N 的成本；尚未给 super-budget whole-word
来源，也尚未证明所有 prefix-fixed inputs 的 target 上界。C++ 直接核
所选 distinct 数组同时满足全部 oldgaps，再独立核 physical q-chain
逆序；Python 重新构造数组并复跑完整 numerical word，核所有前趟成本 0
以及 target 的真实成本等于 probe 预测。

## 5. 巨大 N 的 exact periodic 同源探针

`scratch-root-burst-gap-periodic-probe.py` 对 N=2^64、2^128、2^256 的
同一候选完整 Q_N 执行已有 exact affine inversion/output 公式。
源码自行实现 integer ceiling closed count，没有导入或修改 frozen verifiers。
使用旧 triangular affine source，其每个 rank residue 是一个 bijection，
选 source m 为不超过 N/[dH³] 的最大 dyadic 数。每个来源都显式核
64(P_N+1)V≤N，因此旧 locality 论证可给有限同源 moves≥(N/(4d))ΣL_j。
逐趟核 retained gap inequalities、residue bijection、raw cap、能量恒等式，
最终 v=0。更多增量仍真实执行，不只运行 regular positive gaps。

fixed periods d8,16,32,64 的 12 个来源，没有给超预算 lower。
另 H64/128、d∈{H/2,H,2H,4H} 的 8 个 growing-period 来源，
周期 moves density 除以真实 scan density 从 0.4358 到 0.8735。
这些是特定来源的 exact 轨道和保守有限 lower 接口；density 不能视为
有限数组完整成本 upper，既未排除边界交通，也未控制其它来源。

## 6. 当前结论及待解决的真正任务

这个具体词有正确的 target-order 扫描预算，已通过多类完整轨道和
full-prefix-fixed 来源的初步检验。**实际任意输入复杂度完全没有证明。**
没有因“未找到反例”就宣称词有好性质，未注册为已证明复杂度定理，
不将扫描上界当比较上界。Seed 只定义词；没有证明这个 seed 对所有 N
满足任何 mixing certificate。候选仍可被新来源或大尺度严格下界排除。

后续有两条具体可检验的路：

1. 保全部 prefix 和原rank/row标签，证明 burst 到下一 burst 的
   真实 endpoint/return occupation，连同 burst 本身费用，可以被 O(NR)
   或足以合计 O(B_N) 的共同库存支付。每个 gap 独立最大值不够。
2. 构造一个跨过所有 earlier bursts 的实际输入，证明其 whole-word
   super-budget 成本；principal low ideals 仅探索了很小一部分 prefix image，
   affine probes 仅探索一个周期类，仍须允许非仿射及不 d-sorted 的来源。

上一轮 §331 属于 progress；本轮新增具体合法候选、证明 scan budget、
独立真实轨道与 prefix-compatible adversary evidence，同样是 progress。
最终最坏情况 matching 目标仍开放，goal active。

## 7. 复现入口

所有新实验文件均未作为 frozen numbered result 注册，允许在本 laboratory
继续修改。旧 §§174–331 的 proof/verifier/audit 不改。

- `python scratch-root-retained-long-span-search.py`：2730 个 binary retained
  input 探索，最小 drop/long 比例仍为正，没有一般定理。
- `python scratch-root-burst-gap-candidate-experiment.py`：编译 numerical runner，
  literal 小规模独立核及基础完整来源 sweep。
- `python scratch-root-burst-gap-growing-period-sweep.py`：要求 runner 已编译。
- 先编译 `scratch_root_burst_prefix_ideal_probe.cpp`，再运行
  `python scratch-root-burst-prefix-ideal-probe.py`。
- `python scratch-root-burst-gap-periodic-probe.py` 和同脚本 `--growing`。

每个入口保存独立 JSON、完整 gaps、参数、per-pass costs 或 source descriptors。
原始数据不依赖其他 task 的摘要。新增结果没有 Lean 验证。
