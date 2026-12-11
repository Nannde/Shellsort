# Multiscale crossing-bonus amortization：真实轨道与 late-gcd 反例

第 69 篇之后，closure-hole construction 主线已经暂停。本篇不再定义新的 closure
坐标，也不逐 pass 独立收费，而是直接研究标准 Shellsort 实际执行轨道上的每一次
chain-adjacent swap。

本篇达到成篇门槛的原因不是重新写出第 15 篇 crossing-bonus 恒等式，也不是只有
小规模表格，而是得到一个 schedule-specific 的参数化 deterministic adversary：

$$\boxed{ \begin{aligned} &w_n=(h_1,\ldots,h_{p-1},1),\\ &d=\gcd(h_1,\ldots,h_{p-1})\ge2,\qquad d\mid n \end{aligned} }$$

时，存在显式 residue-layered permutation，使所有前 $$p-1$$ 趟完全零 moves，而
最终 gap $$1$$ 发生

$$\boxed{ \frac{d(d-1)m(m+1)}4 \ge \frac{n^2}{8}, \qquad n=dm, }$$

次 swaps；这些 swaps 全部满足 $$q=0$$。因此任意 $$T\ge1$$ 都有

$$\boxed{ N_{<T} = \Omega(n^2), }$$

直接否定该 schedule 类所需的 $$O(n\log n)$$ low-crossing packing bound。原始
二次幂 Shell increments 在 $$n=2^s$$ 上属于 $$d=2$$ 的直接推论。

这是一条真正跨全部 passes 的实际 moves 下界，不是 closure genus 的重述。它没有
排除 Hibbard、Knuth、Tokuda、Ciura 或一般 prefix-gcd-one sparse schedules；对这些
families，本篇工具只提供反例搜索和有限机制诊断，不把数值增长写成渐近定理。

## 1. 精确主目标

固定一个含 $$p_n=O(\log n)$$ 个 gaps 的 schedule：

$$w_n=(h_1,\ldots,h_{p_n}=1).$$

沿真实执行轨道令

$$x_0=x, \qquad x_j=F_{h_j}(x_{j-1}).$$

记总 successful chain swaps 为

$$C_{{\mathrm move},w_n}(x) = \sum_j\kappa_{h_j}(x_{j-1}).$$

第 15 篇的精确望远镜恒等式为

$$\boxed{ C_{{\mathrm move},w_n}(x) = \mathrm{inv}(x) - 2\sum_jB_{h_j}(x_{j-1}). }$$

标准 gapped insertion comparisons 与 successful moves 的差满足

$$0 \le C_{{\mathrm cmp},w_n}(x)-C_{{\mathrm move},w_n}(x) \le \sum_j(n-h_j) \le p_nn.$$

所以 $$p_n=O(\log n)$$ 时，逐输入 $$O(n\log n)$$ comparisons 等价于证明

$$\boxed{ 2\sum_jB_{h_j}(x_{j-1}) \ge \mathrm{inv}(x)-Cn\log n \quad\text{对所有 }x. }$$

这是主目标本身的能量形式，不是外围 closure certificate。

## 2. 单次 swap 的动态 rectangle occupancy

标准 $$h$$-pass 中，一次实际 swap 发生在位置 $$i,i+h$$，交换当前逆序端点
$$a>b$$。定义

$$q = \mathrm{card}\{k:i<k<i+h,\ b<x_k<a\}.$$

在当前 permutation plot 中，$$q$$ 正是开矩形

$$(i,i+h)\times(b,a)$$

内部的 permutation points 数。该 swap 使普通 inversion 数精确下降

$$\boxed{1+2q.}$$

这里的 rectangle 是动态对象：每次 swap 后 permutation plot 都会改变。本篇工具
在 swap 发生前读取 occupancy，不从 pass 前后静态状态近似。

## 3. 高-crossing moves 的自动收费

对整个轨道设总 moves 为 $$M$$，并定义

$$N_{<T} = \mathrm{card}\{\text{actual swaps with }q<T\}.$$

每个 $$q\ge T$$ 的 swap 至少消除 $$1+2T$$ 个 ordinary inversions。整个轨道最多
消除 $$n(n-1)/2$$ 个 inversions，所以：

### 定理 70.1：low-crossing threshold reduction

对任意完整 Shellsort schedule、任意输入及任意整数 $$T\ge0$$，

$$\boxed{ M \le N_{<T} + \left\lfloor \frac{n(n-1)}{2(1+2T)} \right\rfloor. }$$

若固定 $$K>0$$，并取

$$T_n = \left\lfloor\frac{n}{K\log n}\right\rfloor,$$

则第二项是 $$O_K(n\log n)$$。所以对某个 $$p_n=O(\log n)$$ schedule 证明

$$\boxed{ \sup_xN_{<T_n}(w_n,x) = O_K(n\log n) }$$

就会立即证明 worst-case comparisons 为 $$O(n\log n)$$。

该 reduction 本身不是本篇主要新结果。主要结果是下面对一大类 sparse schedules
构造 $$N_{<T}=\Omega(n^2)$$ 的真实轨道反例。

## 4. Late-gcd-collapse schedule 类

考虑任意 schedule

$$w=(h_1,\ldots,h_{p-1},1)$$

满足

$$\boxed{ d=\gcd(h_1,\ldots,h_{p-1})\ge2. }$$

每个预处理 gap 都是 $$d$$ 的倍数。这些 passes 只会在固定的 position residue
class modulo $$d$$ 内移动元素；不同 residues 在最终 gap $$1$$ 以前不发生交换。

## 5. Balanced residue-layered adversary

令 $$n=dm$$。对 $$0\le r<d$$、$$0\le t<m$$，定义

$$\boxed{ x_{r+td} = (d-1-r)m+t. }$$

对固定 $$r$$，位置类中的值序列严格递增。每条预处理 $$h_j$$-chain 都是某个递增
residue sequence 的子序列。因此所有预处理 passes 都完全不改变输入：

$$\boxed{ \kappa_{h_j}(x_{j-1})=0 \quad\text{对所有 }j<p. }$$

## 6. 精确 inversion 和 zero-crossing moves

固定 residues $$r<s$$。class $$r$$ 的每个值都大于 class $$s$$ 的每个值，而位置
$$r+td$$ 位于 $$s+ud$$ 之前当且仅当 $$t\le u$$。所以这对 classes 贡献

$$\frac{m(m+1)}2$$

个 inversions。共有 $$\binom d2$$ 对 residues，因此

$$\boxed{ \mathrm{inv}(x) = \frac{d(d-1)m(m+1)}4. }$$

全部 inversions 留给最后的 gap $$1$$。其每次 swap 发生在物理相邻位置，开位置
区间为空，所以每次都有 $$q=0$$。

### 定理 70.2：late-gcd zero-crossing adversary

设

$$w=(h_1,\ldots,h_{p-1},1), \qquad d=\gcd(h_1,\ldots,h_{p-1})\ge2, \qquad n=dm.$$

则上述显式 permutation 满足

$$\boxed{ C_{{\mathrm move},w}(x) = N_{<T}(w,x) = \frac{d(d-1)m(m+1)}4 \quad\text{对每个 }T\ge1. }$$

而

$$\frac{d(d-1)m(m+1)}4 = \frac{d-1}{4d}n^2 + \frac{d-1}{4}n \ge \frac{n^2}{8}.$$

所以任何 schedule family 若在无穷多个 $$n$$ 上满足

$$\gcd(h_1,\ldots,h_{p_n-1})=d_n\ge2, \qquad d_n\mid n,$$

就不可能具有 worst-case $$O(n\log n)$$ moves 或 comparisons。该结论不依赖
pass 数；即使 $$p_n=O(\log n)$$ 或 $$O(1)$$，late gcd collapse 仍产生 quadratic
low-crossing orbit。

## 7. 原始二次幂 Shell schedule

取 $$n=2^s=2m$$ 及 schedule

$$\left(\frac n2,\frac n4,\ldots,2,1\right).$$

最终 gap $$1$$ 以前的全部 increments 都是偶数。反例化为

$$\boxed{ x_{2t}=m+t, \qquad x_{2t+1}=t. }$$

所有 even-gap passes 零 moves，最终 gap $$1$$ 发生

$$\boxed{ \frac{m(m+1)}2 = \frac{n^2}{8}+\frac n4 }$$

次 $$q=0$$ swaps。因此对每个固定 $$K>0$$，充分大时

$$N_{<\,n/(K\log n)} = \Theta(n^2).$$

这直接淘汰原始二次幂 schedule 的 crossing-bonus amortization 候选资格。

## 8. 真实轨道 adversary 工具

新增：

tools/shell_sort_crossing_bonus_adversary.py

SHA-256：

    24C3EC0946AE03A8EEE44F98DB8A8CF5B9E6DBCB78AA78FB39B055193D092153

工具对标准 gapped insertion 实现逐次执行 chain-adjacent swaps。对每次 swap，它
在交换前精确记录

$$(j,h,i,i+h,a,b,q),$$

并保存 value span $$a-b$$。它逐 pass 验证

$$\mathrm{inv}(x_{j-1}) = \kappa_{h_j}(x_{j-1}) + \mathrm{inv}(x_j) + 2\sum_{\text{pass }j}q,$$

并在完整轨道验证

$$\boxed{ \mathrm{inv}(x) = C_{{\mathrm move},w}(x) + 2\sum_{\mathrm all\ swaps}q. }$$

输出包括：

- 每一趟 moves、comparisons、bonus 与 inversion drop；
- 完整 $$q$$-histogram 和 dyadic $$q$$-bins；
- $$N_{<T}$$ 与 high-crossing inversion-budget bound；
- low-$$q$$ swaps 按 gap/position scale 分解；
- low-$$q$$ swaps 按 value span 分解；
- rectangle endpoint samples；
- permutation SHA-256；
- exact small-scale worst cases。

它不计算 semigroup genus、closure holes、Apéry sets 或 additive witnesses。

## 9. Deterministic adversary generators

工具当前测试：

- balanced residue-layered permutations；
- alternating high/low ranks；
- bit-reversal ranks；
- Gray-code ranks；
- reversed value blocks；
- schedule-gap residue separation；
- 固定种子的 deterministic hill climbing。

hill climbing 的目标按字典序最大化

$$\left( N_{<T}, C_{\mathrm move}, N_{q=0} \right).$$

固定 seed 只用于搜索 adversarial witness，不代表随机排列分布，也不输出平均成本。
有限 hill-climb 结果不是渐近下界；只有第 6 节显式 residue family 被提升为一般定理。

## 10. 参数化 theorem regression

工具完成两组 exact regressions。

### 一般 balanced residues

对

$$2\le d\le8, \qquad 3\le m\le8,$$

使用 schedule $$(2d,d,1)$$ 及 $$n=dm$$，共验证 42 个实例。每个实例都满足

$$\mathrm{inv}(x) = C_{\mathrm move} = N_{q=0} = \frac{d(d-1)m(m+1)}4,$$

且前两趟 moves 都为零。

### 二次幂 Shell

对

$$n=4,8,\ldots,1024$$

共 9 个 powers-of-two 实例，逐项验证

$$C_{\mathrm move} = N_{q=0} = \frac{m(m+1)}2, \qquad n=2m.$$

两组总计 51 个参数化公式实例，零 failure、零 UNKNOWN。一般定理不依赖该有限上限。

## 11. Exact small-scale worst cases

对 $$n=8$$，工具穷尽全部

$$8!=40\,320$$

个 permutations，并分别检查六个 schedule generators。在 diagnostic threshold

$$T=\left\lfloor\frac8{\log8}\right\rfloor=3$$

下得到：

| family | schedule | exact $$\max N_{<T}$$ | moves | $$q=0$$ moves |
| --- | --- | ---: | ---: | ---: |
| Shell | (4,2,1) | 20 | 20 | 20 |
| Hibbard | (7,3,1) | 17 | 17 | 17 |
| Knuth | (4,1) | 22 | 22 | 22 |
| Tokuda | (4,1) | 22 | 22 | 22 |
| Ciura | (4,1) | 22 | 22 | 22 |
| geometric 2.2 | (7,3,1) | 17 | 17 | 17 |

这是实现回归和反例形状诊断，不是 schedule family 的 asymptotic 排名。

## 12. Finite adversarial diagnostics

主 finite search 使用

$$n\in\{32,64,128,256\}, \qquad T=\max\left(1,\left\lfloor\frac n{\log n}\right\rfloor\right),$$

每个 family 使用 deterministic structured inputs 和 120 步、两起点 hill climb。
结果中的最佳 $$N_{<T}$$ 为：

| $$n$$ | Shell | Hibbard | Knuth | Tokuda | Ciura | geometric 2.2 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 32 | 224 | 141 | 174 | 140 | 158 | 123 |
| 64 | 915 | 279 | 409 | 292 | 315 | 270 |
| 128 | 3841 | 801 | 1131 | 722 | 652 | 824 |
| 256 | 15808 | 1997 | 2623 | 1487 | 1563 | 2741 |

Shell 的数据与 late-gcd theorem 一致地呈现 quadratic blow-up。表中 Shell 最佳
heuristic witness 不一定正是第 7 节 parity adversary；这不影响解析下界。

其余五个 families 的有限值不能外推。特别地：

- Knuth 与 geometric 2.2 在当前窗口产生较多 low-$$q$$ moves；
- Ciura 和 Tokuda 的有限 ratio 较低；
- 差异可能来自 structured candidate set 或 hill-climb 局部极值；
- 没有任何一项构成 $$O(n\log n)$$ upper bound；
- 也没有从这些数据提取出 $$\omega(n\log n)$$ 的参数化 adversary。

## 13. 更大尺度 structured-input 诊断

在 $$n=512,1024$$ 上只运行显式 structured inputs，不做 hill climbing。最佳

$$\frac{N_{<T}}{n\log n}$$

如下：

| family | $$n=512$$ | $$n=1024$$ |
| --- | ---: | ---: |
| Shell | 20.12 | 36.54 |
| Hibbard | 1.25 | 1.36 |
| Knuth | 1.25 | 1.49 |
| Tokuda | 0.80 | 0.91 |
| Ciura | 1.05 | 1.17 |
| geometric 2.2 | 2.83 | 4.14 |

Shell 的增长已有第 7 节解析证明。geometric 2.2 的 bit-reversal diagnostics 值得
作为未来反例线索，但当前没有证明其继续增长；不能把两点数据写成渐近下界。其他
families 同样保持开放。

## 14. 对 schedule design 的直接约束

定理 70.2 给出一个必要条件：任何可能依靠 crossing bonus 达到
$$O(n\log n)$$ 的 schedule family，都必须在最终 gap $$1$$ 以前真正混合 position
residue classes。

至少必须避免在目标规模上出现

$$\boxed{ \gcd(h_1,\ldots,h_{p_n-1})>1 }$$

且该 gcd 与 $$n$$ 对齐的无限子列。更强的 candidate schedule 应当在较高尺度就
实现 prefix gcd one，而不能把 residue mixing 全部推迟到最后 insertion pass。

这与第 59、68 篇的 gcd localization 方向一致，但证明对象不同：

- 旧结论按 closure holes 或 weighted mass 收费；
- 当前结论直接构造真实输入；
- 所有 preprocessing comparisons 可执行，但 successful moves 为零；
- quadratic cost 全部在真实最终 insertion orbit 上出现；
- 每个坏 move 都有明确的 $$q=0$$ rectangle。

因此它不是把旧 closure barrier 换一种记号。

## 15. 剩余的真正 packing 问题

具有定理 70.2 所述 gcd／规模对齐的 late-gcd families 已被淘汰。对
prefix-gcd-one sparse schedules，主问题仍是

$$\boxed{ \exists\,w_n,\quad p_n=O(\log n),\quad \sup_xN_{<\,n/(K\log n)}(w_n,x) = O(n\log n)? }$$

任何正证明必须联合利用不同 passes 对同一个动态 permutation plot 的约束，可能
需要：

- position intervals 的 laminar 或 near-laminar packing；
- value-rank intervals 的 disjointness；
- 一个 rectangle 被 earlier 或 later scale 唯一收费；
- 对同一 pair 或 rank band 的重复低-$$q$$ crossings 限制；
- 少量无法配对的 exceptional rectangles。

本篇没有提出一个尚未连接到 schedule-specific asymptotic 的新 potential，也没有为
gcd-one families 写出形式上漂亮但只改善常数的坐标系。

## 16. Prior-art 与声明边界

Inversion counting、permutation plots、rectangle occupancy、gapped insertion、
layered permutations、bit reversal、Gray order、Shell、Hibbard、Knuth、Tokuda、
Ciura increments 和 hill climbing 都是经典对象或工具。本篇不主张它们本身是新的。

项目内新增组合是：

- 把逐输入 $$O(n\log n)$$ 目标精确压缩为轨道 crossing-bonus inequality；
- 把 high-$$q$$ moves 用全局 inversion budget 自动收费；
- 定义并逐 swap 记录动态 low-occupancy inversion rectangles；
- 构造 late-gcd schedules 的 balanced residue-layered actual-orbit adversary；
- 精确证明其所有 preprocessing moves 为零、全部 quadratic moves 在 gap $$1$$ 且
  $$q=0$$；
- 用同一个工具联合检查 moves、comparisons、bonus、threshold counts 和 rectangle
  distributions。

本篇不能推出：

- prefix-gcd-one sparse schedules 也有 quadratic worst case；
- Hibbard、Knuth、Tokuda、Ciura 或 geometric families 的渐近 $$N_{<T}$$ 已确定；
- finite hill-climb witnesses 可参数化；
- bit-reversal diagnostics 已构成一般 theorem；
- crossing-bonus $$O(n\log n)$$ schedule 不存在；
- Shellsort 已经或不可能达到 worst-case $$O(n\log n)$$。

## 17. 复现

语法检查：

    python -m py_compile tools\shell_sort_crossing_bonus_adversary.py

主 finite diagnostics、exact $$n=8$$ 与 theorem regressions：

    python -B tools\shell_sort_crossing_bonus_adversary.py --sizes 32,64,128,256 --families shell,hibbard,knuth,tokuda,ciura,geometric:2.2 --threshold-constant 1 --exact-n 8 --hill-steps 120 --hill-starts 2 --emit-swaps 4 --late-gcd-regression-max 1024

输出必须满足：

    status = crossing_bonus_adversary_diagnostics_generated
    late_gcd_regression.status = late_gcd_adversary_verified
    late_gcd_regression.cases = 51
    late_gcd_regression.shell_power_of_two_cases = 9
    late_gcd_regression.general_balanced_residue_cases = 42
    exact_worst_cases.length = 6
    unknown_instances = 0

大尺度 structured-input-only diagnostics：

    python -B tools\shell_sort_crossing_bonus_adversary.py --sizes 512,1024 --families shell,hibbard,knuth,tokuda,ciura,geometric:2.2 --threshold-constant 1 --exact-n 0 --hill-steps 0 --hill-starts 0 --emit-swaps 0 --late-gcd-regression-max 1024

## 18. 结论与下一步

第 70 篇没有解决 crossing-bonus packing 正问题，但首次在这一新口径下解析淘汰了一
整类 sparse schedules：

$$\boxed{ \text{若所有非一 gaps 保留公共 residue partition 且其 gcd 整除 }n, \quad N_{<T}=\Omega(n^2). }$$

原始二次幂 Shell schedule 因而不是候选。该失败完全发生在真实执行轨道：预处理
零 moves，最终 quadratic swaps 全部 $$q=0$$。

下一步不能回到 closure holes，也不应根据 finite table 挑选看起来最好的 schedule。
只有两个值得继续的方向：

1. 对一个明确 prefix-gcd-one sparse family，证明 deterministic multiscale rectangle
   packing，从而得到 $$N_{<T}=O(n\log n)$$；
2. 把 structured diagnostics 中的增长模式提取成新的参数化 adversary，进一步淘汰
   一类 gcd-one schedules。

若两者都做不到，就不再为 crossing coordinates 增加形式层，而应明确记录该方法
尚未产生主阶结论。

## 19. 第 71 篇后续状态：first-coprime top-band localization

第 71 篇已经完成本篇 residue adversary 的最大自然推广。若累计 gcd 在 gap `g`
第一次变成 `1`，此前 gcd 为 `d>=2`，则对任意 residue block order 都能直接构造
合法初始 permutation，并经全部 `d`-multiple prepasses 零移动地精确到达 `g`-pass。

取任意 block order 及其完全反序，两条合法轨道的 `g`-chain inversion 数之和等于
全部不同-residue position pairs。由 coprime residue cycle 的平衡 counts，至少一条
轨道满足

$$\boxed{ \kappa_g\ge\frac{n^2}{8g}-\frac n4. }$$

所以 worst-case `O(n log n)` 必须在 `h=Omega(n/log n)` 的 top band 内建立 gcd
one。若 `g=o(n/log n)`，该 pass 的每个 swap 又满足 `q<=g-1<T_n`，直接给出
`N_(<T_n)=omega(n log n)`。

本篇结尾提出的 prefix-gcd-one 问题因此进一步收紧为：选择一个从 top band 起已经
gcd-one 的明确 sparse family，证明 multiscale rectangle packing，或提取一个与 gcd
isolation 无关的新参数化 adversary。后续不再追第二次 gcd change 或 residue trees。

## 20. 第 72 篇后续状态：Tokuda threshold no-go

第 72 篇选择 Tokuda 作为唯一 surviving-family attack。Zang 2026 Theorem 3 已对
rational-geometric Tokuda-type gaps 证明实际 Shellsort swaps 的
`Omega(n^1.269577...)` worst-case lower bound。用户指定的 ceiling-Tokuda 与
`(9/5)(9/4)^k` 距离严格小于 `1`，所以落入该外部 theorem。

本篇定理 70.1 随即给出：high-crossing swaps 只有 `O(n log n)`，因此同一参数化
adversary 的

$$N_{<\,n/(K\log n)} = \Omega(n^{1.269577\ldots}).$$

这解析淘汰 Tokuda 的 crossing-bonus `O(n log n)` 候选资格。move lower bound 归属
Zang；第 72 篇新增的是 dynamic low-crossing 和 physical edge-congestion 推论。
