# §335 后的候选诊断：有限实际输入搜索与独立 lag 假预算

2026-10-11。原集中 burst candidate 的构造、seed 和全部 gap words 不变。
本记录中实验 code/data 可继续修改，不属于 frozen numbered proof registry。
§335 是精确 global checkpoint/actual route 等价，尚未给任何渐近费用上界。

## 1. 真实 original permutation 的有限高成本搜索

`scratch_root_burst_finite_adversary_search.cpp` 每次 fitness 都从 original
permutation 重新执行完整 standard insertion word，实际数 W/C，并检查
最终 identity。不从一个更晚 checkpoint 免费开始，不按各趟另选输入。
使用固定 random seed、swap/reverse/rotate mutations 和模拟退火概率，
概率只影响有限 heuristic 搜索路径；整数 fitness 和保存的 witness costs
不依赖浮点近似。未声称找到 exact worst input。

N128,512,2048 各4个初始来源/4000个 mutations；N8192 4个来源/1500个。
共54,032次 actual whole-word fitness evaluations，保存16条最贵输入及
完整 per-pass moves。在接受 mutation 后遇到最佳 fitness，仍保存的是
其原始全排列，不误用被排序的 final state 作为下一 source。

Python driver 另用独立 chain merge inversion + prefix-record comparisons
runner 复跑全部16条 witnesses；N128另用 Python literal insertion。
四组测试集合内最高 C 的 W/B、C/B 如下：

| N | W/B | C/B |
|---:|---:|---:|
| 128 | 0.7012363 | 1.6380495 |
| 512 | 0.6061042 | 1.5457260 |
| 2048 | 0.5552787 | 1.5074976 |
| 8192 | 0.4129933 | 1.3892938 |

这些数甚至不是所有此前来源的全局测试最大值，更不是 max over S_N。
其作用是引入非周期/非 prefix-fixed 任意有限排列的 actual full cost
search，再由另一实现独立计数；不能由未找到较大值证明上界。

## 2. 一个可以精确算但不真实的 lag 分离松弛

`scratch-root-burst-arithmetic-tail-relaxation.py/json` 以真实 reverse input
的所有 twolevel tails 为初始矩阵。但每个 L 独立保持这个矩阵，直到
L 属于已执行 gap 的非负加法 semigroup，才把该 L 矩阵置为0。

该 fake family 始终符合每个 tail 单独 monotonicity、proper rank-node
fourcorner nonnegative，以及已建立的全部 semigroup sortedness。
不过它没有共同 physical positions，没有 actual UT3 twoheight transition，
也没有共同全 rank route，所以不是 real Shellsort orbit。

对未被旧 semigroup 覆盖的 q-divisible lag，每趟价格用 N−L 加总。
Bitset closure 原理是 unbounded coin binary doubling；输出 independent
small DP 核，不靠 approximate gcd。当 complete1结束所有 lag cleared。

| N | scans B | fake price | fake price/B |
|---:|---:|---:|---:|
| 256 | 3717 | 9910 | 2.666129 |
| 1024 | 19071 | 72772 | 3.815846 |
| 4096 | 105095 | 558241 | 5.311775 |
| 16384 | 520109 | 3489570 | 6.709305 |
| 65536 | 2343798 | 24515134 | 10.459576 |
| 262144 | 11231357 | 142706310 | 12.706061 |
| 1048576 | 51420941 | 847308287 | 16.477884 |

这些全部是 relaxation/certificate price，**不是实际 moves lower**。
有限 ratio 上升也不等于一般发散证明。这个假族会从第一 nonunit gap
后就被 §335 全局位置约束拒绝：I_L1仍 N−1 要求整个排列 reverse，
却要求另一 gap 已 sorted。不能把它作为排除 candidate 的输入。

## 3. 已证明接口的正确推进位置

§334 给 fixed-lag 无权 rank-tail contraction；§335 精确指定这些矩阵
必须共享同一 integer position/orientation assignment，并通过 rankwise
congruence + unique sorted chain output 对应实际全 word。

Exact checkpoint constraints 有 polynomial 描述，不代表 continuous LP
自动 exact、整数优化 polynomial time，或 candidate growing-N budget已支付。
它们的价值是排除在不同 lag/时间之间拼接不相容的 worst profiles，明确
后续 dual inequalities 或 potential drifts 必须保留哪些 actual state。

下一实质证明仍是 actual rank-fragmentation × lag/time route 的小预算，
或一个穿过全部 earlier burst 的持续 super-budget original input。若为了
便于求解而删除 global positions/chain congruence，必须明确那只是 relaxation，
不能以其可行解、不可付价格或绿色 solver status 宣称真实复杂度结论。
最终最坏情况 matching与candidateuniformupper开放，goal active。
