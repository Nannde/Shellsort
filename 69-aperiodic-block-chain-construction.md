# Aperiodic block-chain construction：最后一次 closure-level 正构造尝试

> **2026-10-10 superseding literature correction.** 本文conditionalinfinitechain若成立，
> 会推出worstcomparison O(nlogn)，与Poonen1993 Theorem4冲突，所以全部构造前提
> 在无限family上已不可能同时成立。Finitechain及conditionalupperproof本身保留，
> 不能继续把该infiniteconstruction当作开放终局。详见主文§164、
> scratch-agent-poonen-universal-lower-audit-61.md；matching一般复杂度仍开放。

第 68 篇的 finite physical frontier 已经表明：低-genus resolved core 并不难找，
真正的瓶颈是 top seed 没有随 $$n$$ 缩放。本篇不再固定 $$n$$ 向下搜索 schedule，
也不寻找 stationary transition cycle，而是从 gap $$1$$ 开始向上生长 blocks：每
加入一个新大 block，就为最旧 frontier block 提供精确 consecutive-multiple
witnesses。

本篇先证明一个直接的 block-chain 充分定理：任何 bounded-width、双边指数增长、
bounded-look-ahead、平均 witness charge 有界的无限 chain，经过统一 top
interpolation 后，都会对每个充分大 $$n$$ 给出

$$\boxed{ B_n(w_n)=O(\log n) }$$

及逐输入

$$\boxed{ \max_x C_{\mathrm{cmp},w_n}(x)=O(n\log n). }$$

随后新增 upward Diophantine search。它精确恢复第 68 篇 core，并在预先固定的
$$b\le3$$、$$a\le6$$、look-ahead $$L=1$$、charge $$\le120$$ 窗口中生成一条
8-transition、top gap $$225$$ 的非重复-pattern finite chain。但其

$$\frac{\log H}{\mathcal C}$$

已降至约 $$0.0521$$，没有出现 scale-linear frontier 信号。第 9 层仍有局部可
认证 blocks，只是全部超过 charge ceiling；因此这不是一般 no-go，也不证明该有限
chain 无法继续。它是既定止损规则要求的 route-management 结果：当前没有值得提取
成参数化定理的 arithmetic directive。

## 1. Ordered block-chain 定义

设

$$\mathcal B_0,\mathcal B_1,\mathcal B_2,\ldots$$

是有限正整数集合，并令

$$H_k=\max\mathcal B_k.$$

假设存在常数

$$b,L\in\mathbb Z_{\ge1}, \qquad 1<\rho_-\le\rho_+<\infty,$$

使以下条件成立。

### Base 与 bounded width

$$1\in\mathcal B_0, \qquad 1\le|\mathcal B_k|\le b.$$

### 双边 block separation

对所有 $$k\ge0$$，

$$\boxed{ \rho_-H_k \le \min\mathcal B_{k+1} \le H_{k+1} \le \rho_+H_k. }$$

特别地，blocks 两两不交，且每个后继 block 的全部 gaps 都严格大于此前 block 的
全部 gaps。

### Ordered local parent set

对 $$g\in\mathcal B_k$$，定义

$$\mathcal P_{k,g} = \{h\in\mathcal B_k:h>g\} \cup \bigcup_{q=1}^{L}\mathcal B_{k+q}.$$

第一项允许本 block 内严格向下的 cascade；第二项是 bounded look-ahead。所有
parents 都严格大于 child，所以把全部 gaps 全局按严格递减顺序执行时，parent 必然
已经执行。block 内依赖也自动是 DAG。

严格的 future-block-only 版本只需删除

$$\{h\in\mathcal B_k:h>g\}.$$

以下定理对两个版本都成立。保留 ordered same-block parents 是因为第 68 篇 core 的
$$2$$ 与 $$5$$ transition 确实使用了这种 cascade。

### Consecutive witnesses

对每个 $$k,g$$ 存在整数 $$a_{k,g}\ge2$$ 与非负整数 coefficients，使

$$a_{k,g}g = \sum_{h\in\mathcal P_{k,g}}u_{k,g,h}h,$$

$$(a_{k,g}+1)g = \sum_{h\in\mathcal P_{k,g}}v_{k,g,h}h.$$

定义 Sylvester witness charge

$$q_{k,g} = \frac{a_{k,g}(a_{k,g}-1)}2,$$

以及 block charge

$$c_k = |\mathcal B_k| + \sum_{g\in\mathcal B_k}q_{k,g}.$$

假设平均 charge 一致有界：存在 $$C_\mathrm{ch}<\infty$$，使

$$\boxed{ \sum_{k<K}c_k \le C_\mathrm{ch}K \quad\text{对所有 }K\ge1. }$$

uniform $$a_{k,g}\le A$$ 是该条件的直接充分条件，但定理只需要平均 charge bound，
允许稀疏的大 multipliers。

## 2. Top-window gcd 条件及其真实作用

可以额外要求对所有充分大 $$K$$，

$$\boxed{ \gcd\!\left( \bigcup_{t=0}^{L-1}\mathcal B_{K-t} \right)=1. }$$

最强的易检查版本是每个 block 自身 gcd-one。本篇 finite search 使用这个强版本。

该 gcd 条件使 top blocks 执行后立即进入 numerical-semigroup regime，并与第 68 篇
gcd localization 对齐；但它不是 block-chain weighted upper bound 的逻辑必需条件。
第 60 篇 witness bound 不要求 prefix gcd one，而 base gap $$1$$ 又保证 schedule 最终
完成排序。事实上，只要 gap $$1$$ 自身拥有 consecutive witnesses，执行它以前的
prefix gcd 已经被那两个连续倍数强迫为 $$1$$。

因此以下充分定理可在不加 top-window gcd 的情况下成立；把 gcd-one 作为 construction
interface 的额外条件，是为了得到更透明且更稳健的 seed。

## 3. 每个内部 gap 的 uniform weighted cost

固定 $$k,g$$，并考虑包含

$$\mathcal B_k,\mathcal B_{k+1},\ldots,\mathcal B_{k+L}$$

的完整 schedule 截断。执行 $$g$$ 时，

$$a_{k,g}g, \qquad (a_{k,g}+1)g$$

都已经在 prefix semigroup 中。第 60 篇给出 cutoff-independent bound：

$$\Delta_n(P;g) \le \frac{a_{k,g}(a_{k,g}-1)}2 =q_{k,g}.$$

每个 normalized triangular hole weight 至多 $$1$$，故

$$\boxed{ \mathcal E_{M,\xi}(P;g) \le \Delta_n(P;g) \le q_{k,g}. }$$

这一步不要求计算完整 quotient Apéry set，也不要求 cutoff 越过 conductor。两条
整数恒等式本身就是逐 cutoff 的 uniform certificate。

## 4. 从无限 chain 得到任意 $$n$$ 的 schedule

固定常数 $$C>0$$。对充分大 $$n$$，令

$$X_n=\frac{n}{C\log n},$$

并选择最大的 $$K$$，使

$$H_K\le X_n.$$

由最大性和 upper growth bound，

$$X_n<H_{K+1}\le\rho_+H_K,$$

所以

$$\boxed{ \frac{n}{C\rho_+\log n} < H_K \le \frac{n}{C\log n}. }$$

取

$$w_n = \mathrm{sort}_{>} \left( \bigcup_{k=0}^{K}\mathcal B_k \right).$$

block separation 保证没有跨 block 重复，$$1\in\mathcal B_0$$ 保证 $$w_n$$ 是完整
Shellsort schedule。

## 5. Top $$L$$ blocks 的物理 cutoff

若 $$0\le t<L$$，则反复使用 $$H_{j+1}\le\rho_+H_j$$ 得

$$H_{K-t} \ge \frac{H_K}{\rho_+^t}.$$

同时对 $$K-t\ge1$$，

$$\min\mathcal B_{K-t} \ge \rho_-H_{K-t-1} \ge \frac{\rho_-}{\rho_+}H_{K-t}.$$

因此 top $$L$$ blocks 中每个 gap 都满足

$$g \ge \frac{\rho_-}{\rho_+^L}H_K > \frac{\rho_-}{C\rho_+^{L+1}} \frac n{\log n}.$$

其 cutoff 统一满足

$$\boxed{ M_g = \left\lfloor\frac{n-1}{g}\right\rfloor =O(\log n). }$$

即使完全忽略 closure，normalized energy 仍有粗界

$$\mathcal E_g \le M_g =O(\log n).$$

top blocks 只有至多 $$bL=O(1)$$ 个 gaps，所以被截断的 witnesses 总共只造成

$$O(\log n)$$

normalized energy。

## 6. Internal charge 与 pass overhead

对 $$k\le K-L$$，每个 gap 的 parents 全部保留，故

$$\sum_{k\le K-L} \sum_{g\in\mathcal B_k} \mathcal E_g \le \sum_{k\le K-L} \sum_{g\in\mathcal B_k}q_{k,g} =O(K).$$

又因

$$H_k\ge\rho_-^kH_0, \qquad H_K\le X_n<n,$$

可知 $$K=O(\log n)$$。总 gap 数至多 $$b(K+1)=O(\log n)$$，于是

$$\sum_{h\in w_n} \left(1-\frac hn\right) \le |w_n| =O(\log n).$$

合并 internal energy、top truncation 和 overhead 即得主定理。

### 定理 69.1：aperiodic ordered block-chain sufficient theorem

任何满足第 1 节 bounded width、双边指数 separation、bounded look-ahead ordered
witnesses 与平均 charge bound 的无限 block chain，都对每个充分大 $$n$$ 产生上述
schedule $$w_n$$，并满足

$$\boxed{ B_n(w_n)=O(\log n). }$$

因此由第 57 篇逐输入 weighted closure bound，

$$\boxed{ \max_x C_{\mathrm{cmp},w_n}(x) = O(n\log n). }$$

常数只依赖 $$b,L,\rho_\pm,C,C_\mathrm{ch}$$，不依赖 $$n$$。

定理本身不要求 chain 非周期；“aperiodic”是面对第 66 篇 obstruction 时选择的
construction target。第 66 篇严格排除的是 fixed finite-type、simple strict-Perron
row-identity substitutions，以及满足其 phase-lift 假设的 eventual-periodic matrix
words。不能仅因有限 proof signatures 重复，就未经额外编码把任意 block rule 宣称为
第 66 篇已经排除。

## 7. Upward charge frontier

对已经由 future blocks 认证的前 $$K$$ 个 blocks，定义

$$\mathcal C_K = \sum_{k<K} \left[ |\mathcal B_k| + \sum_{g\in\mathcal B_k} \frac{a_{k,g}(a_{k,g}-1)}2 \right].$$

最上面的 look-ahead frontier 尚未认证，其物理成本由定理 69.1 的 top truncation
单独支付。定义 upward frontier：

$$\boxed{ \mathscr A(B) = \sup \left\{ \log H_K: \mathcal C_K\le B \right\}. }$$

真正的正信号是存在 $$c>0$$，使

$$\boxed{ \mathscr A(B)\ge cB-O(1) }$$

沿无穷预算成立。这意味着 scale 随 certificate charge 指数增长。有限 frontier 点只
给出 lower bounds；它们不能给出 asymptotic upper bound。

## 8. 反向 bounded-frontier 搜索

新增工具：

tools/shell_sort_aperiodic_block_chain_search.py

SHA-256：

    458AF7D351E5D4EC2F021E4F33428A884167F4EEE3F0619DC8508AC8BE5BEE94

状态从

$$\mathcal B_0=(1)$$

开始向上生长。当前首个受控窗口固定 $$L=1$$，所以添加

$$\mathcal B_{k+1}$$

时必须完整认证 $$\mathcal B_k$$。对 child $$g$$，合法 parents 是本 block 中严格更
大的 gaps 与新 block 的所有 gaps。proof checker 使用普通整数 DP，精确验证

$$ag=\sum u_hh, \qquad (a+1)g=\sum v_hh.$$

搜索 hot path 不枚举 arbitrary integer gap interval。它从

$$ag, \qquad (a+1)g$$

的 single-parent divisors 和 one-new-parent mixed decompositions 生成一个有限
Diophantine pool，再枚举大小至多 $$b$$ 的 blocks。这是 heuristic candidate
generator，不是该 coefficient window 的 exhaustive enumeration。

对同一 recent frontier block，只保留累计 charge 更小的状态；不同 blocks 即使
genus、charge 或最大 gap 相同，也不合并。工具记录：

- blocks、growth ratios 与 rolling gcd；
- 每个 child 的最小 $$a$$；
- 两个 exact parent multisets；
- parent support 与 normalized ratios；
- block charge 与累计 charge；
- transition signature first occurrences 和 return times；
- 当前 suffix period；
- distinct signature count；
- $$\log H/\mathcal C$$ frontier。

它不寻找 finite transition cycle，也不把“没有 signature return”解释成已经证明
aperiodic。

## 9. 第 68 篇 core 的 exact upward regression

工具把原 schedule 的相关 gaps 重组为

$$\mathcal B_0=(1), \qquad \mathcal B_1=(2,5), \qquad \mathcal B_2=(8,12,15).$$

它精确恢复：

$$4\cdot1=2+2, \qquad 5\cdot1=5,$$

$$4\cdot2=8, \qquad 5\cdot2=5+5,$$

$$3\cdot5=15, \qquad 4\cdot5=12+8.$$

这说明 upward interface 能表达 repeated-single-parent、mixed bridge 与 ordered
same-block cascade，而不是只会恢复 future-only pairs。

## 10. Coprime-pair resonance regression

考虑模板

$$ag=(a-1)H, \qquad (a+1)g=a(H-1).$$

消去 $$g$$ 得

$$(a^2-1)H = a^2(H-1),$$

直接整理为

$$\boxed{H=a^2}, \qquad \boxed{g=a(a-1)}.$$

所以第 68 篇

$$(16,15)\longrightarrow12$$

是 $$a=4$$ 的实例。该 family 的单 child charge 是

$$q(a)=\frac{a(a-1)}2,$$

而 scale efficiency 为

$$\boxed{ \frac{\log(a^2)}{q(a)} = \frac{4\log a}{a(a-1)} \longrightarrow0. }$$

因此它是 exact Diophantine family，却不是 linear-frontier mechanism。工具逐项验证
$$2\le a\le12$$，例如：

| $$a$$ | parents | child | charge | $$\log(a^2)/q(a)$$ |
| ---: | --- | ---: | ---: | ---: |
| 2 | `(4,3)` | 2 | 1 | 1.386294 |
| 4 | `(16,15)` | 12 | 6 | 0.462098 |
| 6 | `(36,35)` | 30 | 15 | 0.238901 |
| 8 | `(64,63)` | 56 | 28 | 0.148532 |
| 10 | `(100,99)` | 90 | 45 | 0.102337 |
| 12 | `(144,143)` | 132 | 66 | 0.075300 |

这项 regression 防止把漂亮的 coprime seed family 误写成 bounded-charge scaling。

## 11. 预先限定的 construction window

本篇只运行一次主窗口：

$$\boxed{ b\le3, \quad a\le6, \quad L=1, \quad \frac65\le\frac{H_{k+1}}{H_k}\le5, \quad \mathcal C\le120. }$$

另外固定：

- 每个 block 自身 gcd-one；
- beam width $$60$$；
- Diophantine pool cap $$12$$；
- 每状态最多保留 $$25$$ 个 children；
- 最大请求深度 $$10$$；
- 不使用固定 $$n$$ 或长度-$$n$$ closure mask。

所有进入 proof checker 的 identities 都由 exact integers 判定，零 UNKNOWN；但 pool
cap、beam pruning 与有限 charge 使该运行保持 heuristic，不能写成参数盒 exhaustion。

## 12. Upward frontier 数据

主运行得到以下 certified finite lower bounds。maximum gap 属于尚未认证的 top
frontier block；charge 只计已经获得完整 witnesses 的较低 blocks，正好对应第 7 节
定义。

| charge $$B$$ | maximum gap | depth | $$\log H/B$$ |
| ---: | ---: | ---: | ---: |
| 2 | 5 | 1 | 0.804719 |
| 6 | 9 | 2 | 0.366204 |
| 8 | 15 | 2 | 0.338506 |
| 10 | 20 | 2 | 0.299573 |
| 16 | 27 | 3 | 0.205990 |
| 18 | 32 | 3 | 0.192541 |
| 19 | 45 | 3 | 0.200351 |
| 31 | 48 | 4 | 0.124877 |
| 32 | 54 | 4 | 0.124656 |
| 34 | 75 | 4 | 0.126985 |
| 42 | 80 | 5 | 0.104334 |
| 50 | 100 | 6 | 0.092103 |
| 52 | 128 | 5 | 0.093308 |
| 61 | 135 | 6 | 0.080406 |
| 66 | 140 | 6 | 0.074873 |
| 71 | 144 | 7 | 0.069997 |
| 75 | 216 | 7 | 0.071670 |
| 104 | 225 | 8 | 0.052078 |

这些全是 $$\mathscr A(B)$$ 的 finite lower bounds，不是 upper bounds。表中效率整体
快速下降，且没有形成稳定的正下界。

## 13. 最长 finite chain

最长被认证路径为：

$$\begin{aligned} \mathcal B_0&=(1),\\ \mathcal B_1&=(2,3),\\ \mathcal B_2&=(4,5,6),\\ \mathcal B_3&=(8,9,12),\\ \mathcal B_4&=(15,16,18),\\ \mathcal B_5&=(24,27,28),\\ \mathcal B_6&=(35,36,42),\\ \mathcal B_7&=(56,90,105),\\ \mathcal B_8&=(126,175,225). \end{aligned}$$

每个 block gcd-one，successive maximum ratios 为

$$3, 2, 2, \frac32, \frac{14}{9}, \frac32, \frac52, \frac{15}{7},$$

全部位于预设 $$[6/5,5]$$ 内。前八个 blocks 的认证 anatomy 为：

| certified block | child multipliers | block charge | cumulative charge |
| --- | --- | ---: | ---: |
| `(1)` | `2` | 2 | 2 |
| `(2,3)` | `2,2` | 4 | 6 |
| `(4,5,6)` | `2,3,2` | 8 | 14 |
| `(8,9,12)` | `3,2,2` | 8 | 22 |
| `(15,16,18)` | `3,3,3` | 12 | 34 |
| `(24,27,28)` | `3,4,3` | 15 | 49 |
| `(35,36,42)` | `4,5,3` | 22 | 71 |
| `(56,90,105)` | `5,5,5` | 33 | 104 |

这里 multiplier 列按 block 内 child 从大到小排列。所有 proof multisets 和 normalized
ratios 都在机器输出中完整保留。

8 个 block-transition signatures 两两不同，当前 suffix 没有检测到重复 period。这是
“没有立即退化成短 stationary motif”的有限正证据；它不证明存在无限 aperiodic
directive。

另一方面，后段 block charge 从 $$12$$ 增到 $$15,22,33$$，而最大 gap 只从 $$18$$
增到 $$28,42,105$$。最终

$$\boxed{ \frac{\log225}{104} = 0.052077888\ldots }$$

远低于早期 frontier。第 9 层有 $$41$$ 个 candidate blocks 通过局部 exact witness
检查，但全部使累计 charge 超过 $$120$$，所以 beam 为空。这个停止来自预设预算，
不是局部 infeasibility theorem。

## 14. 为什么当前没有可提取的正 construction

finite chain 同时给出两种相反信号。

正面：

- 能从 gap $$1$$ 连续向上认证八层；
- 不需要固定 $$n$$；
- 所有 blocks gcd-one 且 growth ratios bounded；
- proof patterns 持续变化，没有短周期回返；
- 第 68 篇 core 的 mixed/cascade mechanism 确实可被 upward search 复用。

负面：

- 累计 charge 增长明显快于 $$\log H$$；
- 后段需要 $$a=4,5$$ 的 children 越来越多；
- 没有出现可写成精确 directive word 的 arithmetic invariant；
- frontier efficiency 没有稳定远离零；
- 扩展第 9 层仍可行，但只通过支付更高 charge，而不是发现新的 scale-efficient
  transition。

所以本篇不能把最长 chain 外推成无限 family，也没有理由继续机械扩大 charge、beam
或 pool cap。

## 15. 与第 66 篇的关系

定理 69.1 不要求固定矩阵或固定 finite-type row identities，因此逻辑上不与第 66 篇
矛盾。若未来出现成功 chain，还必须证明其整数 identities、指数 growth、bounded
upper ratio、top completion 与平均 charge；仅仅观察 proof vocabulary 非周期不够。

反方向也要谨慎：第 66 篇不能直接把本篇 finite chain 排除。要应用 fixed-substitution
no-go，必须先把 block evolution 编码成 fixed finite types、同一个 strict-Perron
matrix 和 eventual strict parent order。本篇没有这种编码。

## 16. Prior-art 与声明边界

Beam search、bounded-frontier dynamic programming、Diophantine enumeration、加法
coin DP、Pareto pruning、aperiodic directive words、Sturmian/Thue--Morse words 与
continued fractions 都是经典工具。本篇没有声称这些一般方法是新的，也没有因为
有限 signatures 不重复就把某个经典 aperiodic word 归因于数据。

项目内新增组合是：

- ordered same-block/future-block chain 到 weighted $$O(n\log n)$$ 的直接充分定理；
- bounded upper growth ratio 给出的全整数 $$n$$ top interpolation；
- 用 average Sylvester charge 而非 uniform multiplier 表述的 construction interface；
- 从 gap $$1$$ 向上认证旧 frontier block 的 physical-free bounded-frontier search；
- 第 68 篇 core 的 exact upward reblocking；
- coprime-pair resonance 的 scale/charge 警告；
- 首个 charge-indexed finite frontier 与完整 proof-pattern audit。

本篇不能推出：

- 已经存在无限 block chain；
- 最长 finite chain 可继续到任意深度；
- finite signature sequence 真正 aperiodic；
- $$\mathscr A(B)$$ 渐近次线性；
- 没找到 linear frontier 是下界或 no-go；
- 所有 $$b\le3,a\le6,L=1$$ blocks 已被穷尽；
- 更大的 $$b,A,L$$ 不可能成功；
- weighted closure route 一般不可能；
- 已经得到 $$O(n\log n)$$ Shellsort。

## 17. 复现

语法检查：

    python -m py_compile tools\shell_sort_aperiodic_block_chain_search.py

主 construction window、core regression 与 resonance regression：

    python -B tools\shell_sort_aperiodic_block_chain_search.py --block-size 3 --a-max 6 --look-ahead 1 --rho-min 6/5 --rho-max 5 --gcd-mode block --charge-max 120 --depth-max 10 --beam-width 60 --pool-cap 12 --combination-cap 1000 --children-per-state 25 --resonance-bound 12

输出必须满足：

    status = aperiodic_block_chain_candidates_generated
    core_regression.status = exact_core_recovered
    maximum_depth_reached = 8
    surviving_states = 0
    unknown_instances = 0

最长 selected chain 必须满足：

    maximum_gap = 225
    certified_charge = 104
    distinct_transition_signatures = 8
    current_suffix_period = null

## 18. 路线检查点

第 69 篇完成了此前约定的最后一次 closure-hole construction attempt。它证明：如果
能找到 bounded-amortized-charge 的指数 block chain，top interpolation 本身没有
剩余障碍，逐输入 $$O(n\log n)$$ 会立即成立。

有限搜索也说明 upward nonstationary chains 并非一两层就死亡；它们可以持续改变
proof patterns。但当前数据没有显示

$$\mathscr A(B)\ge cB-O(1)$$

机制，反而显示 witness charge 快速累积。按照预先声明的止损规则，下一步不扩大
$$b,A,L$$、charge ceiling、beam width 或 Diophantine pool。

因此 closure-hole 主线在此暂停。若继续研究逐输入 worst-case comparisons，下一层
应当是：

$$\boxed{ \text{deterministic simultaneous-realizability} + \text{hole correlations} + \text{inversion-energy constraints}. }$$

这里必须继续保持 worst-case 口径；随机排列下的 inversion probabilities、Fourier
energy 或 cancellation 只能用于 average-cost 问题，不能直接替代确定性上界。

## 19. 第 70 篇后续状态：closure stop 后的 actual-orbit 转向

第 70 篇遵守了本篇的止损规则：没有扩大 block size、charge、look-ahead 或
Diophantine pool，也没有再定义 closure 坐标。研究对象改为标准 Shellsort 真实执行
中的每一次 chain-adjacent swap，以及该 swap 的动态 inversion-rectangle occupancy
`q`。

这次转向已经产生一个 schedule-specific 渐近结论，而不只是有限 diagnostics。对

$$w=(h_1,\ldots,h_{p-1},1), \qquad d=\gcd(h_1,\ldots,h_{p-1})\ge2, \qquad d\mid n,$$

存在显式 balanced residue-layered input，使所有预处理 passes 完全不移动，最终
gap `1` 产生至少 `n^2/8` 次 `q=0` swaps。因而原始二次幂 Shell family 以及任何
在无限对齐子列上保留这种 late gcd 的 schedule family，都不可能达到 worst-case
`O(n log n)` moves 或 comparisons。

这不是对本篇 closure frontier 的加强，也不推翻定理 69.1 的条件式 construction
bridge。它说明新的正候选至少必须在最终 pass 以前实现 position-residue mixing。
剩余问题已经精确改写为：能否为某个 prefix-gcd-one、`O(log n)`-pass sparse family
证明

$$\sup_xN_{<\,n/(K\log n)}(w_n,x)=O(n\log n)?$$

Hibbard、Knuth、Tokuda、Ciura 等 gcd-one families 在第 70 篇中的数值只用于寻找
反例机制，当前没有相应的渐近上界或下界。
