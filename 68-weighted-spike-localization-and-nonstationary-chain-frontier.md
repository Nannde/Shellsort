# Weighted spike localization 与 nonstationary chain frontier

第 67 篇证明 deep cutoff 的 stationary $$O(1)$$ weighted energy 等价于 bounded
quotient genus。本篇第一次把主线明确转成 construction-first：先把任何假想
$$B_n=O(\log n)$$ schedule 的 seed、unresolved spikes 和 deep resolved chain
全局定位，再以预算而不是单个数组长度作为观察坐标，直接搜索 budget-to-scale
frontier。

主结构结论是：若

$$B_n(w) = \frac{\mathfrak W_n(w)}n \le K\log n,$$

则：

$$\boxed{ \begin{aligned} &\text{gcd-changing passes:} &&h=\Omega_K(n/\log n),\\ &\text{conductor-unresolved quotient passes:} &&h=\Omega_K(n/\log^2 n),\\ &\text{resolved quotient genus sum:} &&O_K(\log n),\\ &\text{passes with }h\le n/2: &&O_K(\log n),\\ &\text{genus immediately before gap }1: &&O_K(\log n). \end{aligned} }$$

因此可能成功的 weighted schedule 必须分成三层：顶部 gcd-one seed、中尺度少数
conductor spikes、深尺度非平稳低总-genus chain。fixed stationary motifs 已由第
66、67 篇排除，但 finite-horizon、随全局 $$n$$ 改变 proof patterns 的 chain 仍未
排除。

本篇还定义规范的 physical budget frontier，并新增 construction-search 原型。首轮
beam search 在 $$n\le256$$ 找到若干严格优于完整 Pratt weighted certificate 的有限
candidates，但 $$\log(n-1)/B_n$$ 在打印窗口中持续下降，且最大的两个 candidates
复用固定 top gaps，top seed energy 随 $$n$$ 增长。因此当前没有线性-frontier 正
构造信号；这只是建设性路线诊断，不是新的 no-go。

## 1. 无量纲 weighted budget

对严格递减完整 schedule

$$w=(h_1>\cdots>h_p=1),$$

定义

$$\boxed{ B_n(w) = \frac{\mathfrak W_n(w)}n. }$$

第 57、67 篇给出逐输入：

$$\boxed{ C_{\mathrm{cmp},w}(x) \le nB_n(w). }$$

完成 prefix gcd-one normalization 后，第 $$j$$ 趟定义

$$M_j=\left\lfloor\frac{n-1}{h_j}\right\rfloor, \qquad \xi_j=\frac{n-h_jM_j}{h_j}, \qquad Q_j=S(P_{j-1})/h_j.$$

于是

$$\boxed{ B_n(w) = \sum_j \left[ \mathcal E_{M_j,\xi_j}(Q_j) + 1-\frac{h_j}{n} \right], }$$

其中 top gcd-normalization passes 的 $$\mathcal E_j$$ 仍由实际 truncated hole set
定义，但 quotient 尚不是 numerical semigroup。

目标是构造统一常数 $$K$$ 与 schedules $$w_n$$，使

$$\boxed{B_n(w_n)\le K\log n.}$$

## 2. Resolved 与 unresolved quotient passes

只在 prefix gcd 已为 $$1$$ 的 indices 上定义：

$$\mathcal R = \{j:c(Q_j)\le M_j\},$$

$$\mathcal U = \{j:c(Q_j)>M_j\}.$$

分别称为 conductor-resolved passes 与 conductor-unresolved spikes。第 67 篇给出

$$j\in\mathcal R \Longrightarrow \mathcal E_j \ge \frac1{16}\mathrm{genus}(Q_j),$$

以及

$$j\in\mathcal U \Longrightarrow \mathcal E_j \ge \sqrt{M_j/8}-\frac12.$$

全部 terms 非负，所以每个局部 lower bound 都可以直接与全局 $$B_n(w)$$ 比较。

## 3. Resolved genus 的全局预算

对 $$j\in\mathcal R$$ 求和：

$$\begin{aligned} \sum_{j\in\mathcal R} \mathrm{genus}(Q_j) &\le 16\sum_{j\in\mathcal R}\mathcal E_j\\ &\le \boxed{16B_n(w)}. \end{aligned}$$

因此：

### 定理 68.1：resolved-genus budget

若 $$B_n(w)\le K\log n$$，则

$$\boxed{ \sum_{j\in\mathcal R} \mathrm{genus}(Q_j) \le16K\log n. }$$

这强于“多数 passes 具有 bounded genus”：全部 resolved passes 的 genus 总和本身
只有 logarithmic budget。大 genus 可以出现，但必须由其他 scales 节省出来。

## 4. Unresolved spikes 的精确尺度定位

若 $$j\in\mathcal U$$，则

$$\sqrt{M_j/8}-\frac12 \le \mathcal E_j \le B_n(w).$$

所以

$$\boxed{ M_j \le 8\left(B_n(w)+\frac12\right)^2. }$$

由

$$M_j = \left\lfloor\frac{n-1}{h_j}\right\rfloor$$

得到精确物理尺度 bound：

$$\boxed{ h_j > \frac{n-1} {8(B_n(w)+\frac12)^2+1}. }$$

因此：

### 定理 68.2：unresolved-spike localization

若 $$B_n(w)\le K\log n$$，则

$$\boxed{ j\in\mathcal U \Longrightarrow h_j = \Omega_K\!\left(\frac{n}{\log^2n}\right). }$$

反过来，一旦进入

$$h \le \frac{n-1} {8(B_n(w)+\frac12)^2+1},$$

每个 gcd-one quotient pass 都已经 resolved。

## 5. Weighted gcd barrier：seed 更靠顶部

设当前非空 prefix gcd 为 $$q$$，当前 gap 为 $$g$$，并令

$$r=\frac q{\gcd(q,g)}.$$

若当前 pass 改变 gcd，则 $$r\ge2$$。只有 $$r\mid d$$ 的 distance 才可能被
prefix closure 覆盖。

令

$$L=\left\lfloor\frac M2\right\rfloor.$$

在 $$[1,L]$$ 中，至少

$$L-\left\lfloor\frac Lr\right\rfloor \ge L-\left\lfloor\frac L2\right\rfloor \ge \frac L2$$

个 distances 是 holes。每个 $$d\le M/2$$ 的 normalized weight 至少为
$$1/2$$，故

$$\mathcal E_j \ge \frac L4 \ge \boxed{\frac{M-1}{8}}.$$

### 定理 68.3：weighted gcd-change localization

任一 gcd-changing pass 满足

$$\boxed{ M_j\le8B_n(w)+1 }$$

以及

$$\boxed{ h_j > \frac{n-1}{8B_n(w)+2}. }$$

所以 $$B_n(w)\le K\log n$$ 时，全部 gcd changes 位于

$$\boxed{ h=\Omega_K(n/\log n) }$$

的更窄 top seed band。第 59 篇的 unweighted gcd barrier 与这里的 weighted
version 方向一致，但当前 bound 直接按 physical mass 收费。

## 6. 深尺度 pass count

若

$$h_j\le\frac n2,$$

则 normalized comparison-overhead 满足

$$1-\frac{h_j}{n} \ge \frac12.$$

因此：

### 定理 68.4：deep-pass count

$$\boxed{ \mathrm{card}\,\{j:h_j\le n/2\} \le 2B_n(w). }$$

在目标预算下，这个数量是 $$O_K(\log n)$$。结合定理 68.1，深尺度核心只有

$$\boxed{ O_K(\log n)\text{ 个 nodes} + O_K(\log n)\text{ 总 resolved genus}. }$$

不能由此推出总 pass count 为 $$O(\log n)$$。当 $$h>n/2$$ 时，overhead
$$1-h/n$$ 可以很小，所以可以存在较多 ultra-top cheap passes。

不过两个 $$>n/2$$ gaps 的和已经超过 $$n$$。因此在 truncated closure 中，纯
ultra-top gaps 之间不能相加产生新的 sub-$$n$$ distances；它们可以提供 individual
seed distances 和 gcd changes，却不能单独完成深尺度 additive coverage。

## 7. 最终 gap $$1$$ 的强制终端条件

首先证明最终 pass 前 prefix gcd 必须为 $$1$$。若其 gcd $$q>1$$，则对 gap
$$g=1$$，在

$$1\le d\le\left\lfloor\frac{n-1}{2}\right\rfloor$$

中至少一半 nonmultiples of $$q$$ 是 holes，每个 normalized weight 至少为
$$1/2$$。所以

$$\boxed{ B_n(w) \ge \mathcal E_{n-1,1} \ge \frac{n-2}{8}. }$$

这与 $$B_n(w)\le K\log n$$ 对充分大 $$n$$ 矛盾。因此最终 prefix semigroup
$$S_{\mathrm{final}^-}$$ 是 numerical semigroup。

最终 pass 有

$$M=n-1.$$

若它 unresolved，第 67 篇会给出

$$B_n(w) \ge \sqrt{(n-1)/8}-\frac12,$$

同样超过 $$K\log n$$。所以它最终必 resolved，再由定理 68.1 得：

### 定理 68.5：final-prefix boundary condition

对任意满足 $$B_n(w)\le K\log n$$ 的 schedule family，充分大时

$$\boxed{ \gcd(S_{\mathrm{final}^-})=1, \qquad c(S_{\mathrm{final}^-})\le n-1, }$$

且

$$\boxed{ \mathrm{genus}(S_{\mathrm{final}^-}) \le 16B_n(w) \le 16K\log n. }$$

所以 construction search 不能只优化局部 transitions；执行最终 insertion sort
之前，prefix closure 必须已经覆盖除 $$O(\log n)$$ 个以外的全部正整数。

## 8. Seed--spike--resolved 三层分解

定理 68.1–68.5 把任何候选 schedule 分成三个区域。

### Top gcd-one seed

范围必在

$$h=\Omega_K(n/\log n).$$

这里允许 gcd changes、ultra-top cheap passes 与非-numerical prefix hole sets。它的
任务是建立 gcd one，并生成后续 quotient chain 所需的初始 Apéry profile。

### Middle unresolved-spike band

全部 conductor-unresolved quotient passes 位于

$$h=\Omega_K(n/\log^2 n).$$

这里允许 conductor 穿越 cutoff、较大 truncated genus 和少数 energy spikes，但
每个 spike 都必须从全局 $$O(\log n)$$ budget 中真实支付。

### Deep resolved chain

在上述 threshold 以下，每趟都 resolved，并满足

$$\sum_j\mathrm{genus}(Q_j)=O_K(\log n), \qquad N_{\mathrm{passes}}=O_K(\log n).$$

它仍允许 genus budget 不均匀、proof patterns 随层变化、infinite-state arithmetic、
少数较大-genus transitions 和全局 $$n$$-dependent choices。第 66 篇只排除了 fixed
finite-type symbolic row identities，不排除这种 finite-horizon nonstationary chain。

## 9. 规范的 physical budget-to-scale frontier

只写 resolved genus frontier 时，若免费允许任意强 seed semigroup，frontier 不是
内在量。为避免 seed 偷渡，首先定义直接按完整 physical certificate 计费的规范对象：

$$\boxed{ \mathscr R_{\mathrm{phys}}(B) = \sup \left\{ \log(n-1): \exists w, B_n(w)\le B \right\}. }$$

这里 top seed、gcd changes、spikes、resolved chain 和 pass overhead 全部自动计费。
若存在 worst-case $$O(n\log n)$$ weighted schedules，则对某个 $$K$$，每个充分大
$$n$$ 都应有

$$\mathscr R_{\mathrm{phys}}(K\log n) \ge \log(n-1).$$

观察到

$$\mathscr R_{\mathrm{phys}}(B)\ge cB-O(1)$$

只是强正信号，还不是完整 family theorem。要从稀疏 frontier points 提升到所有
$$n$$，还需要参数化 construction 或安全的 interpolation/padding lemma。

## 10. 条件式 resolved frontier 与 seed cost

为了单独研究 deep mechanism，可固定一个 seed-cost functional $$\sigma(S_0)$$，并
定义

$$\mathcal B_\sigma = \sigma(S_0) +p +\sum_{j=1}^p \mathrm{genus}(S_{j-1}/g_j),$$

其中

$$S_j=\langle S_{j-1},g_j\rangle, \qquad g_1>\cdots>g_p=1.$$

相应条件式 frontier 为

$$\boxed{ \mathscr R_{\mathrm{res},\sigma}(B) = \sup \left\{ \log\frac{g_{\mathrm{top}}}{g_{\mathrm{bottom}}}: \mathcal B_\sigma\le B \right\}. }$$

必须显式写出 $$\sigma$$。generator count、full seed genus 与 top-band physical
energy 是不同 accounting models，不能混用。第 68 篇工具以
$$\mathscr R_{\mathrm{phys}}$$ 为主，因此不会免费赠送 seed；resolved genus 只作为
候选结构的审计字段。

## 11. Construction-search 原型

新增工具：

tools/shell_sort_weighted_chain_frontier.py

SHA-256：

    31B703147D4CCC07782874DA6183D50091DBFDEFDEEEA886913ACC912A9E5A1F

它不是一般优化器，也不声称 finite failure 是证明。其 finite physical search：

1. 从空 prefix 开始，按严格递减 gaps 构造完整 schedule；
2. 每个 transition 精确支付 hole mass 加 comparison overhead；
3. hot path 使用 canonical truncated closure mask 与完整 gap word；
4. 只在相同 `(closure,last_gap)` 上做 exact dominance/deduplication；
5. 其余状态使用 projected-final-cost beam pruning，不按相同 genus 合并；
6. 每个 incumbent 都与完整 Pratt schedule 比较；
7. 小 $$n$$ 使用 exact branch-and-bound/DP 回归；
8. surviving candidates 再由独立 quotient Apéry evaluator 审计。

physical top prefix 可能尚未 gcd one，所以 search hot path 不能只保存 numerical
semigroup Apéry vector；完整 truncated mask 是这一阶段的 exact state。进入 gcd-one
后的 candidate audit 会输出 quotient Apéry、genus、conductor 与 resolved status。
后续若扩展到更大尺度，应把 gcd-one states 改成 Apéry/Pareto representation，但在
没有 rigorous dominance theorem 前不能只按 genus merge。

## 12. “为何便宜”的 proof audit

对每个被审计 pass，工具输出：

- gap、cutoff 和 previous-gap scale ratio；
- exact normalized energy 与 overhead；
- prefix gcd；
- quotient Apéry vector；
- multiplicity、genus 与 conductor；
- resolved/unresolved 与 spike flags；
- 最小搜索到的 consecutive witness $$a$$；
- $$ag$$、$$(a+1)g$$ 的实际 parent multiset proofs；
- parent supports；
- normalized parent/gap ratio pattern；
- pattern first-pass index 与 return time。

这允许区分 genuinely changing proof patterns、有限 motif returns、Euclidean/
continued-fraction patterns 与纯有限尺寸偶然。工具只输出 proof objects；任何递归
解释仍需人工写成参数化引理。

## 13. Exact small-scale regression

工具对 $$2\le n\le10$$ 运行完整 weighted-certificate dynamic programming，并用
宽 beam 独立重跑。九个规模全部 exact match，零 UNKNOWN。在这个很小的范围，最优
weighted closure certificate 都是单 gap $$(1)$$；这只是说明 preprocessing 的
certificate overhead 在极小 $$n$$ 尚未回本，不是渐近结论。

exact DP 状态数从 $$n=2$$ 的 $$1$$ 增长到 $$n=10$$ 的 $$57$$。该回归只验证
transition cost、closure update、decreasing-order constraint 与 beam incumbent
handling，不扩大一般最优性范围。

## 14. 首轮 finite physical frontier

参数为：

$$n\in\{32,48,64,96,128,192,256\},$$

beam width $$600$$、最大 $$28$$ passes、budget ceiling $$64$$。结果如下；$$B$$
均为 exact $$\mathfrak W_n/n$$，但 word 只保证是 beam 找到的可行 candidate，不保证
对应 $$n$$ 的全局最优。

| $$n$$ | candidate word | candidate $$B_n$$ | Pratt $$B_n$$ | $$\log(n-1)/B_n$$ |
| ---: | --- | ---: | ---: | ---: |
| 32 | `(4,3,1)` | `12.968750` | `15.875000` | `0.264789` |
| 48 | `(9,4,3,1)` | `16.416667` | `19.750000` | `0.234527` |
| 64 | `(9,8,6,3,2,1)` | `19.046875` | `22.625000` | `0.217523` |
| 96 | `(9,8,6,3,2,1)` | `23.083333` | `27.229167` | `0.197280` |
| 128 | `(18,15,8,6,3,2,1)` | `26.890625` | `30.734375` | `0.180144` |
| 192 | `(16,15,12,8,5,2,1)` | `31.817708` | `35.968750` | `0.165074` |
| 256 | `(16,15,12,8,5,2,1)` | `36.531250` | `39.890625` | `0.151686` |

所有七个 candidates 都严格改善同一 $$n$$ 的完整 Pratt weighted certificate。这是
有限 construction success，但 ratio $$\log(n-1)/B_n$$ 没有稳定远离零的迹象；它
在当前窗口单调下降。

## 15. 最大 candidate 的 semigroup anatomy

对 $$n=256$$，candidate 为

$$(16,15,12,8,5,2,1), \qquad B_{256}=\frac{1169}{32}=36.53125.$$

前两趟建立 seed：gap $$16$$ energy 为 $$15/2$$，gap $$15$$ energy 为
$$2041/256$$。加入 $$15$$ 后 gcd 已为 $$1$$。后续全部 quotient passes resolved，
其 genus/witness profile 为：

| gap | quotient genus | conductor | witness $$a$$ | proof examples |
| ---: | ---: | ---: | ---: | --- |
| 12 | 6 | 12 | 4 | `48=16+16+16`, `60=15+15+15+15` |
| 8 | 1 | 2 | 2 | `16=16`, `24=12+12` |
| 5 | 3 | 6 | 3 | `15=15`, `20=12+8` |
| 2 | 4 | 8 | 4 | `8=8`, `10=5+5` |
| 1 | 2 | 4 | 4 | `4=2+2`, `5=5` |

resolved genus sum 为

$$6+1+3+4+2=16.$$

这条 chain 的 deep part 很便宜，但 top seed 不是 scale-free：同一 word 从
$$n=192$$ 复用到 $$256$$ 时，前两趟 cutoff 与 energy 随 $$n$$ 增长。固定最大 gap
$$16$$ 不可能支持 $$n\to\infty$$。所以这个 candidate 是有用的局部 anatomy，
不是参数化正构造。

## 16. Budget frontier 的 finite lower bounds

把 candidates 按 integer budget ceiling 反演，得到 tested frontier lower bounds：

| budget $$B$$ | largest tested $$n$$ | $$\log(n-1)$$ | span / budget |
| ---: | ---: | ---: | ---: |
| 13 | 32 | 3.433987 | 0.264153 |
| 17 | 48 | 3.850148 | 0.226479 |
| 20 | 64 | 4.143135 | 0.207157 |
| 24 | 96 | 4.553877 | 0.189745 |
| 27 | 128 | 4.844187 | 0.179414 |
| 32 | 192 | 5.252273 | 0.164134 |
| 37 | 256 | 5.541264 | 0.149764 |

这些是 $$\mathscr R_{\mathrm{phys}}(B)$$ 的 certified finite lower bounds，因为每个
点都有显式 schedule；它们不是 upper bounds，也不证明真实 frontier sublinear。

当前没有出现建议继续扩大 search 的强正信号：span/budget 持续下降，且最大
candidates 的 top scale 没有随 $$n$$ 同比例增长。另一方面，所有 candidates 都
改善 Pratt，说明 nonstationary finite chains 确有组合价值，不能仅凭当前窗口结束
weighted route。

## 17. 正信号、负信号与停止规则

值得立即停止 beam search、转入参数化证明的信号是：

1. 存在 candidates 满足
$$\log(n-1)\ge cB_n-O(1)$$
   且 $$c>0$$ 在增大窗口中稳定；
2. top seed gaps 与 $$n$$ 同尺度变化，seed physical cost 保持 $$O(B_n)$$；
3. proof audit 可压缩成明确的 nonstationary number-theoretic rule；
4. 有 uniform base completion 与所有 $$n$$ 的 interpolation mechanism。

不足以提升为定理的信号包括：

- 只改善有限 Pratt constants；
- 固定 gap word 在多个 $$n$$ 上暂时复用；
- $$\log n/B_n$$ 继续下降；
- candidates 反复重建有限 Pratt-like ratio patterns；
- 只在加宽 beam 后获得不稳定微小改善。

本篇是 closure-hole construction 路线的集中检查点。下一步若继续，只应针对首轮
candidates 暴露的 top-seed bottleneck，设计随 $$n$$ 缩放且允许少数 spikes 的
明确 arithmetic seed family；不应继续无目标地扩大 beam width、$$n$$ cap 或 matrix
words。

若一次受控的 seed-family 尝试仍没有线性 frontier candidate，就暂停逐 hole
worst-case certificate。之后必须区分：

- worst-case comparisons：研究 deterministic simultaneous-realizability、hole
  correlations 与 inversion-energy constraints；
- random-permutation average cost：才可使用 inversion probability、Fourier/
  residue energy 与 probabilistic cancellation。

平均概率不能被拿来填补 worst-case proof。

## 18. Prior-art 与声明边界

预算 frontier、beam search、A*、Pareto pruning、Apéry representation、conductor/
genus accounting 和 exact branch-and-bound 都是标准优化或数值半群工具。本篇不
主张这些一般方法是新的。

项目内新增组合是：

- 从第 67 篇 coercivity 推出 resolved genus sum 与 unresolved scale localization；
- 给出 weighted gcd-change 的 $$\Omega(M)$$ physical barrier；
- 把最终 gap $$1$$ 转成 final-prefix genus $$O(\log n)$$ 终端条件；
- 将 weighted schedules 分解为 seed、spike、resolved chain；
- 定义 seed 自动付费的 physical budget-to-scale frontier；
- 建立 construction-first candidate finder 与完整 Apéry/additive-proof audit；
- 首次给出相同 weighted certificate 下严格改善 Pratt 的有限 candidates。

本篇不能推出：

- 表中 candidates 是全局最优；
- finite frontier points 具有渐近线性或平方根增长；
- 没有找到线性 candidate 构成下界证明；
- resolved genus frontier 在未指定 seed cost 时是规范对象；
- nonstationary weighted chain 不存在；
- weighted closure route 已失败；
- Shellsort 已经或不可能达到 $$O(n\log n)$$。

## 19. 复现

语法检查：

    python -m py_compile tools\shell_sort_weighted_chain_frontier.py

报告中的 exact regressions、beam frontier 与三个最大 candidates audit：

    python -B tools\shell_sort_weighted_chain_frontier.py --sizes 32,48,64,96,128,192,256 --budget-max 64 --beam-width 600 --max-passes 28 --exact-max-n 10 --spike-threshold 2 --max-audits 3

输出必须满足：

    status = weighted_chain_frontier_candidates_generated
    exact_regressions.cases = 9
    unknown_instances = 0

## 20. 结论与下一步

第 68 篇第一次把 closure 主线从排除转成了直接 construction test。解析 localization
说明，任何 $$O(n\log n)$$ weighted schedule 必须具有：

$$\boxed{ \text{top }\gcd\text{-one seed} + \text{middle sparse conductor spikes} + \text{deep nonstationary }O(\log n)\text{-genus chain}. }$$

首轮搜索证明 finite nonstationary chains 可以改善 Pratt weighted constants，但没有
发现 top scale 随预算线性推进的机制。最大 candidates 的 resolved core 很便宜，
真正瓶颈是 seed gaps 没有随 $$n$$ 缩放。

因此下一步不应写更一般的 no-go，也不应机械扩大搜索。唯一值得的一次建设性后续
是：从已审计的 low-genus cores 反向设计一个随 $$n$$ 缩放、physical cost
$$O(\log n)$$ 的 arithmetic seed family，并检查它能否反复接入不同的
nonstationary cores。若没有明确正 motif，按既定止损规则转向比逐 hole 全付费更细
的 deterministic inversion-energy 层。

## 21. 第 69 篇后续状态

第 69 篇已完成这里约定的最后一次 construction-first 尝试。它不再固定 $$n$$，而
从 $$(1)$$ 向上生长 bounded-width blocks，并证明：若存在双边指数增长、bounded
look-ahead、平均 consecutive-witness charge 有界的无限 ordered chain，则 bounded
upper growth ratio 自动完成所有整数 $$n$$ 的 top interpolation，严格得到
$$B_n=O(\log n)$$ 与逐输入 $$O(n\log n)$$。

受控 finite search 在 $$b=3,a\le6,L=1,\mathcal C\le120$$ 下达到 8 次已认证
transitions、top gap $$225$$、累计 charge $$104$$，且 8 个 normalized proof
signatures 两两不同；但 $$\log225/104\approx0.0521$$，没有 scale-linear signal。
第 9 层仍有 locally certified extensions，只是全部越过 charge ceiling，所以这不是
no-go。按本篇已经声明的止损规则，不再扩大 upward beam、charge 或 block 参数；
closure-hole construction 主线暂停，下一层转向 deterministic simultaneous-
realizability、hole correlations 与 inversion-energy constraints。
