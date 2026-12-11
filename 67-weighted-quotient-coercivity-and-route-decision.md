# Weighted quotient coercivity 与 route decision

第 66 篇已经封口 fixed finite-type、simple strict-Perron substitutions。本篇不进入
S-adic matrix-word 搜索，而先回答第 57 篇 weighted certificate 是否真的提供了
一种 stationary 逃逸：一个 pass 能否在 cutoff 很深时保留很多 holes，却因为它们
都靠近 cutoff 而只付 $$O(n)$$ weighted mass？

答案是否定的。numerical-semigroup holes 不是任意集合；每个 Apéry residue 中的
holes 都从低处连续开始。利用 multiplicity、conductor 和一条 extremal Apéry
residue，可以证明：

$$\boxed{ \mathcal E_{M,\xi}(Q) \ge \begin{cases} \dfrac1{16}\mathrm{genus}(Q), &c(Q)\le M,\\ \sqrt{M/8}-\dfrac12, &c(Q)>M. \end{cases} }$$

同时始终有

$$\mathcal E_{M,\xi}(Q)\le\mathrm{genus}(Q).$$

因此对任何 $$M\to\infty$$ 的 quotient-pass family：

$$\boxed{ \mathcal E_{M,\xi}(Q)=O(1) \quad\Longleftrightarrow\quad \mathrm{genus}(Q)=O(1). }$$

正向 implication 还自动强迫最终 $$c(Q)\le M$$。所以 weighted certificate 不能
通过“每个深 pass 有很多靠近 cutoff 的便宜 holes”形成 stationary constant-cost
gadget；这种 pass 最终仍是 bounded-genus、bounded-consecutive-witness pass。在第
61–66 篇采用的 fixed finite-type row-identity interface 内，它因而落回已经排除的
fixed-substitution 范畴。

weighted route 仍严格更宽，因为整体目标只控制 $$\sum_j\mathcal E_j$$，允许稀疏
energy spikes、top-band effects 和真正依赖全局 $$n$$ 的非平稳摊销。

## 1. Pass normalization 的精确恒等式

完成顶部 gcd normalization 后，设 prefix semigroup

$$S=\langle P\rangle$$

是 numerical semigroup。当前 gap 为 $$g$$，令

$$Q=S/g = \{d\in\mathbb Z_{\ge0}:dg\in S\}.$$

定义 cutoff

$$M=\left\lfloor\frac{n-1}{g}\right\rfloor.$$

这个 floor convention 给出唯一分解

$$\boxed{ n=gM+r, \qquad 1\le r\le g. }$$

令

$$\xi=\frac rg\in(0,1].$$

当前 truncated quotient holes 为

$$H_M(Q) = [1,M]\setminus Q.$$

第 57、59 篇给出：这些正是 prefix closure 中尚未覆盖的 $$g$$-chain distance
layers。weighted hole mass 因而满足

$$\begin{aligned} W_n(P;g) &= \sum_{d\in H_M(Q)}(n-dg)\\ &= g\sum_{d\in H_M(Q)}(M+\xi-d). \end{aligned}$$

由于

$$n=g(M+\xi),$$

定义 normalized triangular hole energy

$$\boxed{ \mathcal E_{M,\xi}(Q) = \frac1{M+\xi} \sum_{\substack{1\le d\le M\\ d\notin Q}} (M+\xi-d), }$$

便得到精确恒等式：

$$\boxed{ \frac{W_n(P;g)}n = \mathcal E_{M,\xi}(Q). }$$

这里没有 asymptotic approximation，也没有忽略 rounding phase；全部 rounding
信息精确保存在 $$\xi=r/g$$ 中。

## 2. 整条 schedule 的 normalized weighted objective

对严格递减 schedule

$$w=(h_1>\cdots>h_p=1),$$

记第 $$j$$ 趟 prefix、cutoff、remainder phase 和 quotient 为

$$P_{j-1}, \qquad M_j=\left\lfloor\frac{n-1}{h_j}\right\rfloor, \qquad \xi_j=\frac{n-h_jM_j}{h_j}, \qquad Q_j=S(P_{j-1})/h_j.$$

在 gcd-one 区域，第 57 篇 weighted certificate 可精确写成

$$\boxed{ \frac{\mathfrak W_n(w)}n = \sum_{j=1}^p \left[ \mathcal E_{M_j,\xi_j}(Q_j) + 1-\frac{h_j}{n} \right]. }$$

top gcd-normalization passes 的 hole set 仍可用同一 triangular formula 直接计算，
只是 quotient 尚不是 numerical semigroup，不能调用本篇的 semigroup coercivity。

逐输入 comparison bound 为

$$C_{\mathrm{cmp},w}(x) \le \mathfrak W_n(w).$$

所以 weighted 路线的规范目标是

$$\boxed{ \sum_j \left[ \mathcal E_{M_j,\xi_j}(Q_j) + 1-\frac{h_j}{n} \right] =O(\log n). }$$

第二项不能省略。它允许大量 $$h_j$$ 极接近 $$n$$ 的 top passes 很便宜，但对
内部和底部 passes 基本按一趟一个单位收费。

## 3. Apéry set 的 exact finite formula

令 numerical semigroup $$Q$$ 的 multiplicity 为

$$m=m(Q)=\min(Q\setminus\{0\}).$$

若 $$m=1$$，则 $$Q=\mathbb Z_{\ge0}$$，没有 holes，下面的和为空。以下设
$$m\ge2$$。写 Apéry set

$$\mathrm{Ap}(Q;m) = \{w_0,w_1,\ldots,w_{m-1}\},$$

其中

$$w_0=0, \qquad w_r\equiv r\pmod m,$$

且 $$w_r$$ 是 $$Q$$ 中 residue $$r$$ 的最小元素。写成

$$w_r=r+k_rm.$$

由于 $$m\in Q$$，residue $$r$$ 中的全部 gaps 恰为

$$r, r+m, \ldots, r+(k_r-1)m.$$

在 cutoff $$M$$ 中实际出现的个数为

$$\boxed{ L_r(M) = \max\left\{ 0, \min\left( k_r, 1+\left\lfloor\frac{M-r}{m}\right\rfloor \right) \right\}. }$$

对这个有限 arithmetic progression 求和，得到：

### 定理 67.1：Apéry triangular-energy formula

$$\boxed{ \mathcal E_{M,\xi}(Q) = \frac1{M+\xi} \sum_{r=1}^{m-1} \left[ L_r(M)(M+\xi-r) - \frac m2L_r(M)(L_r(M)-1) \right]. }$$

同时有经典 Apéry identities

$$\mathrm{genus}(Q) = \sum_{r=1}^{m-1}k_r,$$

以及

$$c(Q)=\max_r w_r-m+1.$$

所以一份 Apéry vector 同时给出 multiplicity、genus、conductor、truncated hole
count 和 weighted energy，不需要枚举 $$1,\ldots,M$$。

## 4. 任意 hole set 的 sharp rearrangement 下界

暂时忽略 semigroup structure，只设

$$D=|H_M(Q)|.$$

每个 hole $$d$$ 的 weight 随 $$d$$ 严格递减。因此在所有大小为 $$D$$ 的
subsets of $$[1,M]$$ 中，总 weight 最小时 holes 必为最靠近 cutoff 的

$$M-D+1,\ldots,M.$$

对应 weights 为

$$\xi+D-1, \xi+D-2, \ldots,\xi.$$

故：

### 引理 67.2：generic $$D$$-hole bound

$$\boxed{ \mathcal E_{M,\xi}(Q) \ge \frac{D\xi+\frac12D(D-1)}{M+\xi}. }$$

这个 bound 对任意 hole set 成立，并且作为纯集合论结论是 sharp 的。它单独只给出

$$\mathcal E_{M,\xi}=O(1) \Longrightarrow D=O(\sqrt M),$$

所以 weighted certificate 表面上确实比 bounded defect 宽一个平方根。接下来的
coercivity 完全来自 numerical-semigroup holes 必须从每个 Apéry residue 的低端
开始。

## 5. Conductor 在 cutoff 之外时的低-gap bound

设 $$m=m(Q)$$。由 multiplicity 定义，

$$1,2,\ldots,m-1$$

全部是 gaps。

若 $$m\le M$$，这些 gaps 的贡献为

$$\begin{aligned} \mathcal E_{M,\xi}(Q) &\ge \frac1{M+\xi} \sum_{d=1}^{m-1}(M+\xi-d)\\ &= (m-1) \left(1-\frac{m}{2(M+\xi)}\right)\\ &\ge \boxed{\frac{m-1}{2}}. \end{aligned}$$

若 $$m>M$$，则 $$1,\ldots,M$$ 全是 holes，因而

$$\begin{aligned} \mathcal E_{M,\xi}(Q) &= \frac{\frac12M(M-1)+M\xi}{M+\xi}\\ &\ge \boxed{\frac{M-1}{4}}. \end{aligned}$$

第二个 bound 已经远强于所需的平方根 coercivity。

## 6. Conductor 在 cutoff 之外时的长-residue bound

现在设

$$c(Q)>M$$

且 $$m\le M$$。由 conductor formula，存在 $$r\in\{1,\ldots,m-1\}$$ 使

$$w_r-m+1>M.$$

所有量均为整数，所以

$$\boxed{w_r\ge M+m.}$$

于是这个 residue 中每个不超过 $$M$$ 的正整数都是 gap。只保留不超过
$$M/2$$ 的项。其个数 $$L$$ 满足

$$L \ge \frac{M}{2m}-1.$$

若右侧为负，这个不等式由 $$L\ge0$$ 自动成立。每个保留 gap 的 normalized
weight 至少为 $$1/2$$，故

$$\boxed{ \mathcal E_{M,\xi}(Q) \ge \frac{M}{4m}-\frac12. }$$

与低-gap bound 合并：

$$\begin{aligned} \mathcal E_{M,\xi}(Q) &\ge \max\left\{ \frac m2-\frac12, \frac{M}{4m}-\frac12 \right\}\\ &\ge \sqrt{\frac M8}-\frac12. \end{aligned}$$

最后一步使用 $$\max(x,y)\ge\sqrt{xy}$$。

若 $$m>M$$，上一节给出

$$\mathcal E_{M,\xi}(Q)\ge\frac{M-1}{4}.$$

而

$$\frac{M-1}{4} \ge \sqrt{\frac M8}-\frac12$$

等价于

$$\frac{M+1}{4}-\frac{\sqrt M}{2\sqrt2}\ge0,$$

后者由平方完成立即成立。因此得到统一结论。

### 定理 67.3：conductor-above-cutoff coercivity

若 $$c(Q)>M$$，则对全部 $$M\ge1$$、$$0<\xi\le1$$，

$$\boxed{ \mathcal E_{M,\xi}(Q) \ge \sqrt{\frac M8}-\frac12. }$$

所以若 $$M\to\infty$$ 而 $$\mathcal E_{M,\xi}(Q)\le K$$ 一致成立，则充分大时
不可能有 $$c(Q)>M$$。

## 7. Cutoff 越过 conductor 后与 genus 比较

现在设

$$c(Q)\le M$$

并记

$$G=\mathrm{genus}(Q).$$

全部 gaps 都已进入 cutoff，所以 truncated hole count 正好是 $$G$$。每个
normalized weight 不超过 $$1$$，立即有

$$\boxed{ \mathcal E_{M,\xi}(Q)\le G. }$$

下界分两种情况。

### 情形一：$$M\ge4G$$

经典 conductor--genus bound 给出

$$c(Q)\le2G.$$

所以每个 gap 都满足

$$d\le c(Q)-1\le2G-1\le\frac M2.$$

每个 gap 的 normalized weight 至少为 $$1/2$$，故

$$\boxed{ \mathcal E_{M,\xi}(Q)\ge\frac G2. }$$

### 情形二：$$M<4G$$

若 $$G\ge2$$，引理 67.2 与 $$M+\xi\le4G$$ 给出

$$\begin{aligned} \mathcal E_{M,\xi}(Q) &\ge \frac{G(G-1)}{2(M+\xi)}\\ &\ge \frac{G^2/4}{4G}\\ &= \boxed{\frac G{16}}. \end{aligned}$$

若 $$G=0$$，结论平凡。若 $$G=1$$，唯一 gap 是 $$1$$、conductor 为 $$2$$；由
$$c(Q)\le M$$ 得 $$M\ge2$$，所以

$$\mathcal E_{M,\xi}(Q) = \frac{M+\xi-1}{M+\xi} \ge \frac12.$$

因此统一得到：

### 定理 67.4：genus comparison

若 $$c(Q)\le M$$，则

$$\boxed{ \frac1{16}\mathrm{genus}(Q) \le \mathcal E_{M,\xi}(Q) \le \mathrm{genus}(Q). }$$

常数 $$1/16$$ 不是最优目标；重要的是它与 $$M,\xi,Q$$ 无关。

## 8. Weighted quotient coercivity dichotomy

合并定理 67.3 与 67.4：

### 定理 67.5：weighted coercivity dichotomy

对任意 numerical semigroup $$Q$$、整数 $$M\ge1$$ 和 $$0<\xi\le1$$，

$$\boxed{ \mathcal E_{M,\xi}(Q) \ge \begin{cases} \dfrac1{16}\mathrm{genus}(Q), &c(Q)\le M,\\ \sqrt{M/8}-\dfrac12, &c(Q)>M. \end{cases} }$$

并且始终有

$$\mathcal E_{M,\xi}(Q)\le\mathrm{genus}(Q),$$

因为 truncated holes 是全部 genus holes 的子集，且每个 normalized weight 小于
等于 $$1$$。

### 推论 67.6：deep-cutoff constant-energy equivalence

对任何 $$M_t\to\infty$$ 的 pass family，

$$\boxed{ \mathcal E_{M_t,\xi_t}(Q_t)=O(1) \Longleftrightarrow \mathrm{genus}(Q_t)=O(1). }$$

正向证明中，定理 67.3 先强迫充分大时

$$c(Q_t)\le M_t,$$

再由定理 67.4 得

$$\mathrm{genus}(Q_t) \le16\mathcal E_{M_t,\xi_t}(Q_t).$$

反向只用普遍 upper bound

$$\mathcal E_{M_t,\xi_t}(Q_t)\le\mathrm{genus}(Q_t).$$

## 9. 与 consecutive witnesses 的重新接合

若 quotient genus 为 $$G$$，第 59 篇 conductor bound 给出

$$d\ge2G \Longrightarrow d\in Q.$$

所以当 $$G\ge1$$ 时，可取

$$a=2G$$

得到

$$a,a+1\in Q.$$

若 $$G=0$$，则 $$Q=\mathbb Z_{\ge0}$$，可取 $$a=2$$。因此 bounded genus
uniformly 给出 bounded consecutive-multiple witnesses。

结合推论 67.6：

$$\boxed{ \begin{aligned} &M\to\infty, \quad \mathcal E_{M,\xi}(Q)=O(1)\\ &\Longrightarrow \mathrm{genus}(Q)=O(1)\\ &\Longrightarrow \text{bounded consecutive-multiple witnesses}. \end{aligned} }$$

所以一个以第 61–66 篇 fixed finite-type row identities 为递归证明接口的
stationary gadget，若要求每个递归内部 pass 的 normalized weighted hole mass 为
$$O(1)$$，就在 deep levels 自动退化为第 60 篇的 bounded-witness gadget，并由第
66 篇 fixed-substitution no-go 排除。

这里的结论必须保留 stationary/fixed-substitution 条件。bounded genus 本身不把
任意非平稳 semigroup chain 变成 fixed linear substitution；它也不会单独把每层
存在的数值加法表示升级为统一的 symbolic row identity。若 proof patterns 随层无限
变化，那正属于本篇留下的 nonstationary/infinite-state 自由。

## 10. Weighted route 仍然宽在哪里

定理 67.5 排除的是“每趟很多但都很轻”的 stationary deep-pass 逃逸，不是整条
weighted route。整体目标只是

$$\sum_j \left[ \mathcal E_j+1-\frac{h_j}{n} \right] =O(\log n),$$

并不要求每个 $$\mathcal E_j$$ 都由同一 constant bound 控制。

若

$$\sum_j\mathcal E_j\le K\log n,$$

则对任意 $$A>0$$，非负性只给出 Markov counting bound

$$\boxed{ \mathrm{card}\,\{j:\mathcal E_j>A\} \le \frac{K\log n}{A}. }$$

所以真正剩余的 closure object 是：

$$\boxed{ \text{允许稀疏 energy spikes 的非平稳 weighted semigroup chain。} }$$

它可以利用：

- 少数 passes 的 energy 随尺度增长；
- conductor 在有限层穿越 cutoff；
- top-band passes 的 $$1-h_j/n$$ 很小；
- $$\Delta_j$$ 很大但只发生在很少的 passes；
- parameters 真正依赖全局 $$n$$，而不是来自 stationary infinite motif；
- 不同尺度之间的 amortization，而不是逐 pass uniform bounds。

因此 weighted certificate 不是 unweighted certificate 的同义改写；它的额外自由
存在于全局非平稳摊销，而不是 stationary 单 pass。

## 11. Apéry-based exact evaluator

新增工具：

tools/shell_sort_weighted_quotient_energy.py

SHA-256：

    CD275D3B5A7642B1F570B2089C21F40A499B4F8AC7337CC1AD57B5E55BBAFA54

工具完成：

1. 从 prefix semigroup 的 Apéry membership 直接构造 quotient Apéry set；
2. 用定理 67.1 的 residue formula 计算 exact rational energy；
3. 与直接 truncated closure hole mass 逐 pass 交叉；
4. exact 检查 generic lower bound；
5. exact 检查 conductor-above 与 conductor-below 两个 proof 分支；
6. 输出 schedule 的 normalized hole energy、pass overhead 与总 weighted
   comparison certificate。

工具不优化 schedule、不枚举 closure states，也不搜索 S-adic words。

## 12. Exact finite structural checks

默认自检枚举 generators 位于 $$[2,12]$$ 的二／三生成元 gcd-one semigroups，按
Apéry vector 去重，得到：

    distinct Apéry semigroups                 91
    Apéry formula checks                  10,920
    generic lower-bound checks            10,920
    conductor-above-cutoff checks          5,700
    conductor-below-cutoff checks          5,220
    failures                                   0
    UNKNOWN                                    0

cutoff 覆盖 $$1\le M\le40$$，rounding phases 为

$$\xi\in\left\{\frac17,\frac12,1\right\}.$$

这些 finite checks 审计 Apéry indexing、floor、$$\xi$$ rounding 和常数分支，不是
定理 67.5 的证明。

## 13. 三个 schedule diagnostics

### 非整除 schedule $$(5,4,2,1)$$，$$n=32$$

工具得到

$$\sum_j\mathcal E_j = \frac{303}{32}, \qquad \sum_j\left(1-\frac{h_j}{n}\right) = \frac{29}{8},$$

所以

$$\frac{\mathfrak W_{32}}{32} = \frac{419}{32}.$$

进入 gcd-one 后，gap $$2$$ 与 gap $$1$$ 的 quotient genus 均为 $$2$$、conductor
均为 $$4$$，energies 分别为 $$7/4$$、$$15/8$$。

### 完整 Pratt schedule，$$n=64$$

完整 $$2^a3^b<64$$ schedule 有 $$16$$ passes。工具得到

$$\sum_j\mathcal E_j = \frac{181}{16},$$

$$\sum_j\left(1-\frac{h_j}{64}\right) = \frac{181}{16},$$

以及

$$\boxed{ \frac{\mathfrak W_{64}}{64} = \frac{181}{8} =22.625. }$$

最大单 pass energy 为

$$\frac{63}{64}<1.$$

gcd-one 后的 $$11$$ 个 passes 全部由 Apéry formula 独立核验；内部 quotients 的
单 hole/genus-one 结构与 Pratt 定理一致。

### Ciura prefix，$$n=1024$$

对

$$(701,301,132,57,23,10,4,1)$$

得到

$$\sum_j\mathcal E_j = \frac{46815}{512} \approx91.4355,$$

总 normalized certificate 为

$$\frac{100593}{1024} \approx98.2354.$$

最大单 pass energy 为

$$\frac{12585}{512} \approx24.5801.$$

这不是对 Ciura 实用性能的评价；closure-hole certificate 是 worst-case 上界，远
粗于实际平均 comparisons。这里它只作为结构诊断，展示非 Pratt schedule 中确实
会出现 energy spikes。

## 14. Route decision

本篇给出的路线判断是：

$$\boxed{ \text{stationary }O(1)\text{-energy deep pass} \Longrightarrow \text{bounded genus} \Longrightarrow \text{bounded witnesses}. }$$

因此：

1. fixed bounded-defect route 已由第 66 篇封口；
2. fixed weighted-$$O(n)$$-per-pass route 没有 stationary semigroup escape；
3. closure certificate 真正剩余的自由是 nonstationary arithmetic 与 sparse
   energy spikes；
4. 不应编写 generic S-adic matrix-word searcher；
5. 下一个建设性问题必须直接优化 amortized energy，而不是继续寻找 uniform
   constant-cost motifs。

建议只再问一个 closure-level 问题：

$$\boxed{ \text{能否构造总 normalized energy }O(\log n) \text{、允许稀疏 spikes 的非平稳 semigroup chain？} }$$

它需要先定义可解析的 spike budget、conductor-crossing events 与跨尺度 amortization，
而不是扩大任何有限 coefficient box。

若这一问题继续只产生 no-go、没有正 motif，则应暂停 closure-hole worst-case
certificate，转向严格更细的层级：一个 closure hole 不再自动按全部
$$n-dg$$ 个位置对收费，而研究该 layer 的实际 inversion probability、相关性或
residue spectral energy。

## 15. Prior-art 与声明边界

Numerical semigroups、multiplicity、Apéry sets、genus、conductor、Apéry residue
gap decomposition 和

$$c(Q)\le2\mathrm{genus}(Q)$$

都是经典工具。rearrangement lower bound、arithmetic-progression summation 和
AM--GM 也是基础不等式。本篇不主张这些一般事实是新的。

项目内新增组合是：

- 把第 57 篇 physical hole mass 精确归一化为 quotient triangular energy；
- 用 Apéry residues 给出该 energy 的 finite exact formula；
- 把 low multiplicity gaps 与 extremal long residue 合成
  $$c(Q)>M$$ 时的 $$\Omega(\sqrt M)$$ coercivity；
- 在 $$c(Q)\le M$$ 时证明 energy 与 genus 的 uniform constant comparison；
- 由此排除 stationary weighted gadget 对第 66 篇 no-go 的表面逃逸；
- 把 weighted route 的真实剩余对象识别为 nonstationary amortized chain。

当前没有完成针对“triangular Apéry energy coercivity”这一特定组合的广泛
numerical-semigroup 文献检索，所以只能归类为项目内新推论／新组合，不能简写为
世界首次。

本篇不能推出：

- weighted certificate 与 unweighted certificate 全局等价；
- $$\mathfrak W_n=O(n\log n)$$ 不可能；
- nonstationary weighted chains 不存在；
- unweighted certificate 有 $$\Omega(\log^2n)$$ 下界；
- actual inversion probability 与 closure-hole mass 同阶；
- Shellsort 不可能达到 $$O(n\log n)$$；
- 已经构造新的渐近 gap schedule。

## 16. 复现

语法检查：

    python -m py_compile tools\shell_sort_weighted_quotient_energy.py

完整 self-tests 与三个 diagnostics：

    python -B tools\shell_sort_weighted_quotient_energy.py --generator-bound 12 --cutoff-bound 40

单独输出 Pratt $$n=64$$：

    python -B tools\shell_sort_weighted_quotient_energy.py --n 64 --pratt --generator-bound 12 --cutoff-bound 40

自定义 schedule：

    python -B tools\shell_sort_weighted_quotient_energy.py --n 32 --word 5,4,2,1

输出必须满足：

    status = weighted_quotient_energy_certificate_passed
    unknown_instances = 0

## 17. 结论

weighted physical hole mass 确实比 raw defect 宽，但其宽度不是逐 pass stationary
宽度。deep cutoff 上，numerical-semigroup structure 强迫：

$$\boxed{ O(1)\text{ normalized energy} \Longleftrightarrow O(1)\text{ quotient genus}. }$$

因此 weighted route 不能靠无限重复“很多但靠近 cutoff 的便宜 holes”逃出第 66 篇
fixed-substitution no-go。它唯一仍有实质意义的 closure-level 自由是：随全局
$$n$$ 变化的非平稳 chain、稀疏 energy spikes 与跨尺度摊销。

这给出了明确路线决策：不写 generic S-adic 搜索器；下一步若继续 closure 主线，
只研究 amortized weighted semigroup chain。若这一步没有正构造，就停止逐 hole
worst-case 收费，转向 actual inversion/spectral energy。

## 18. 第 68 篇后续状态

第 68 篇已把上述 amortized 问题转成 construction-first 的 physical frontier。
由本篇 coercivity 全局求和可得：resolved quotient genus 总和至多 $$16B_n$$；
unresolved passes 只能位于 $$h=\Omega(n/B_n^2)$$；gcd-changing passes 还只能位于
更高的 $$h=\Omega(n/B_n)$$ top band；并且 $$h\le n/2$$ 的 passes 至多 $$2B_n$$。
最终 gap $$1$$ 前的 prefix 还被强迫具有 gcd one、conductor 不超过 $$n-1$$ 与
genus $$O(B_n)$$。

首轮 physical beam search 在七个 $$n\le256$$ 规模都找到严格改善完整 Pratt weighted
certificate 的有限 schedules，但没有发现 $$\log(n-1)/B_n$$ 稳定远离零的机制；最大
candidates 的 deep resolved core 很便宜，瓶颈是 top seed 没有随 $$n$$ 缩放。这不
构成 no-go。按第 68 篇止损规则，只再值得尝试一次具有 $$O(\log n)$$ physical cost
的明确 arithmetic seed family；若仍无参数化正 motif，就转向比逐 hole 全额收费更
细的 deterministic inversion-energy 层。

## 19. 第 69 篇路线检查结果

第 69 篇已执行上述唯一一次后续 construction attempt：从 gap $$1$$ 向上生长
blocks，并证明 bounded-width、双边指数 growth、bounded look-ahead、平均 witness
charge 有界的任意无限 ordered chain 都条件式给出 $$B_n=O(\log n)$$。因此若找到
这样的 chain，weighted coercivity 不再留下 top interpolation 障碍。

受控 upward search 达到 8 次认证、top gap $$225$$、累计 charge $$104$$，但
$$\log225/104\approx0.0521$$，没有稳定线性 frontier 或可参数化 directive。有限
结果不是 no-go；不过按照第 68、69 篇预先声明的止损标准，不再扩大 closure-level
搜索。后续 worst-case 工作转向 holes 的 deterministic simultaneous-realizability、
correlations 与 inversion-energy constraints。
