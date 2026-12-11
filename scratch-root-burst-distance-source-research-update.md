# Burst 候选的更强全前缀来源检验：单趟饱和长段与完整 suffix

2026-10-11。Root 在候选实验之后继续。§332 登记的是全前缀整数 cone
相容性和快速 exact actual-pass 接口；本文件保存其对候选的具体实验用途。
这里仍无候选 all-input 上界，无 super-budget infinite source 下界。

## 1. 来源搜索的范围与真实前缀

所有测试词仍是原固定 seed332061 的 `candidate(N)`，没有用输入选择 gap。
测试巨大整数 N=2^64、2^128、2^256，但用 periodic 原数值轨道计算，
不 materialize 这些 N 个 ranks。每个来源的 raw cap 和统一有限保护 margin
64(P+1)V≤N 都 exact 核验。因此周期 inversions 可由旧保护内区 lower
转移到同一个有限 distinct 输入；不能将周期 density 当成有限完整 upper。

- `scratch-root-burst-retained-tent-search.py/json`：各实际 target 用全部
  oldgaps 限定 twisted integer tent 的 amplitude，测试 4,573 个 exact
  prefix-fixed 来源/target，period16,64,256,1024。所选单趟 periodic
  moves density/整个词 scans density 的最大值约 0.1200。
- `scratch-root-burst-prefix-distance-source.py/json`：对所有 oldgaps
  的完整有向 cone 用 shortest distance F_a=dist(a,0)，构造一个实际
  normalized integer source。测试 4,730 个 target，period32,128,512,2048。
  每个来源直接核 all-prefix fixed 和 finite margin。
- `scratch-root-burst-distance-source-whole-orbit.py/json`：每个 H/d 选
  上一步一条来源，初始化一次，执行完整原词。全部 earlier passes 都
  精确 no-op，target 成本与单趟预测相同，然后继续全部 suffix，最终 v0。
  12 条完整轨道没有相加不同 target 的 maxima。

| H | d | 所选来源完整周期 moves/scans |
|---:|---:|---:|
| 64 | 32 | 0.0941207 |
| 64 | 128 | 0.3666093 |
| 64 | 512 | 0.3830274 |
| 64 | 2048 | 0.4222499 |
| 128 | 32 | 0.0502568 |
| 128 | 128 | 0.7157962 |
| 128 | 512 | 0.3624795 |
| 128 | 2048 | 0.8430975 |
| 256 | 32 | 0.0233863 |
| 256 | 128 | 0.0743760 |
| 256 | 512 | 0.2915375 |
| 256 | 2048 | 0.8365383 |

这些有限 H,d 的比例不是 boundedness 定理。它们给候选当前无法由这些
具体来源排除的证据，以及下一个 source-cone 方向；不说明所有来源已被搜完。

## 2. 可精确识别的饱和长段

若 old prefix 含 g≡−1 mod d，其最强 edge cost 为 c=floor((g−1)/d)，
distance source 满足 F_a−F_(a−1)≤c。假设 actual target q≡−1 mod d 且 dc>q。
将周期 residue circle 按 non-saturated edges 分成最大 runs；一个 run
含 l 条 saturated edges，故 l+1 个 vertices。

在同一 run 中任取 k 个连续 saturated edges，raw displacement difference
为 dkc>kq。这两个 vertices 对应一个实际 q-chain inversion，正向物理
距离 kq。每个 run 提供 l(l+1)/2 个不同 inversions。不同 runs 的 vertices
不重合，所以同一个来源的完整趟 periodic cost 严格满足

    L_q ≥ Σ_runs l(l+1)/2。

这是数目下界，不按 rank span 加权；也不声称这些边在完整 q-pass 后仍
饱和。`scratch-root-burst-distance-saturated-runs.py/json` 直接枚举所有
被 runs 计入的 original q pairs，核与 fast actual cost 一致相容。

例如 H128,d2048 的全前缀来源：51 段，最长184条边，单趟 L145597，
其中78474由上述 exact run lower 支付。H256,d2048：34 段、最长218，
L242832，其中108761由 runs 支付。单趟从来不是新鲜输入的 independent
ceilings 相加；这些段来自一条 simultaneously prefix-fixed permutation。

## 3. 更大的周期来源

`scratch-root-burst-large-distance-source.py/json` 选择明确 target
q=2^e−1，分别 (H,e)=(64,15),(128,80),(256,169)，period d4096,8192,16384。
每个 target 仍纳入全部真实 oldgaps，来源随后执行整条 word。
扫描预算保持原 candidate 的 exact B，没有只付 selected target。

已完成来源的完整周期 moves/scans 比例接近但未超过 1；完整数据保存在
JSON。即使这个比值超过某个固定常数，有限例子也只排除相应常数上界，
不能排除 O(B) 的无限族结论。必须证明随 N 发散，才是 super-budget lower。

## 4. 计算与注册边界

旧 quadratic pair loops 的两个初始 searches 由 exact verified fast
O(dlog²d) 算法取代；旧进程经确认后主动终止，换算法后从头产生完整新
JSON，未因 observation timeout 误判进程死亡。后续大整数搜索完成，
结果不依赖被终止过程的未保存摘要。

§332 冻结文件是 proof note、fast module、两个 standalone verifiers、
两个 audit。**不要改动或重跑写 audit 的 frozen verifiers。**
源搜索/whole-orbit/scripts/JSON/本记录为未编号 laboratory，可继续改。
新 `scratch_root_prefix_distance_incremental.py` 给 actual gap arrival
时的 exact distance update，1,464 个小 prefix against full Dijkstra 核过；
当前保存的主要搜索结果来自完整重算 Dijkstra，此 helper 尚未用于它们。

真正新的研究义务是 long-run inventory 在完整 burst 与后续 anchors 中的
历史变化：旧 prefix 限制可用的长段数量，new target 可打散它们，但不能
把下一尺度的饱和段当成同一 source 的免费重置。应在原 rank/row 标签下
证明其 occupation 小，或构造让这些段跨尺度再生的同源下界。
这一步尚未完成。最终最坏情况 matching 仍开放，长期 goal active。
