# Haar fiber obstruction to nested-divisor transport bridges

## 1. 主结果

第 74 篇构造了 single-scale dense anchors，第 75 篇证明 strong soft scales 必须支付
logarithmic local gap 数；未编号 anchor--bridge scratch 因而留下一个具体 survivor：
power-spaced dense anchors 之间用 sparse transport bridges连接，并由整个 future suffix
摊销成本。

本篇关闭其中第一类具有精确 cross-scale routing 的 bridge：nested-divisor bridges。
证明不是 weighted-energy upper bound 的失败，而是一个单层 $$0/1$$ Haar
height-key permutation产生真实 actual-move lower bound。

先看 dyadic case。设

$$N=KM, \qquad M=2^Lm,$$

并执行

$$M/2,M/4,\ldots,2m.$$

对任意 $$1\le q<L$$，存在

$$x_q\in\mathrm{Fix}(\mathcal A_M)$$

满足此前 $$q-1$$ 个 dyadic passes 全部 no-op，而第 $$q$$ 趟精确产生

$$\boxed{ \kappa_{M/2^q}(x_q) = \frac N4 \left(2^{q-1}-1\right). } \qquad\text{(1.1)}$$

特别地，取 $$q=L-1$$，得到

$$\boxed{ \kappa_{2m}(x_{L-1}) = \frac{NM}{16m}-\frac N4. } \qquad\text{(1.2)}$$

这已经参数化击穿 aligned dyadic bridge。

更一般地，设

$$M=g_0>g_1>\cdots>g_s, \qquad g_j\mid g_{j-1}. \qquad\text{(1.3)}$$

第 $$q$$ 层写

$$r_q=\frac{g_{q-1}}{g_q}, \qquad D_{q-1}=\frac{M}{g_{q-1}}. \qquad\text{(1.4)}$$

则存在一个被 top anchor 与此前全部 bridge gaps 固定的 permutation，使第 $$q$$ 趟
actual moves 满足

$$\boxed{ \kappa_{g_q}(x_q) \ge N\frac{r_q-1}{2r_q} \left(D_{q-1}-1\right). } \qquad\text{(1.5)}$$

最后将 (1.5) 与 bounded-gap footrule transport 组合。若 $$C\ge1$$，terminal
scale-$$m$$ anchor 的全部 gaps 至多为 $$Cm$$，且其全部 outputs 满足

$$\mathcal F\le ANm, \qquad\text{(1.6)}$$

定义 bridge 与 terminal anchor 的 worst-case rescue cost

$$\mathscr B_N(M,m) := \sup_{x\in\mathrm{Fix}(\mathcal A_M)} C_{\mathrm move} \left( x;g_1,\ldots,g_s\Vert\mathcal A_m \right). \qquad\text{(1.7)}$$

那么对任意 nested-divisor bridge，在 $$N=KM$$、$$K\ge2$$ 上都有

$$\boxed{ \mathscr B_N(M,m) \ge \frac{N}{16C} \left(\frac Mm\right)^{1/3} - \left(\frac A2+\frac14\right)N. } \qquad\text{(1.8)}$$

这里不要求 ratios $$r_q$$ bounded。对 power-spaced anchors

$$m=M^\theta, \qquad 0<\theta<1,$$

(1.8) 给出

$$\boxed{ \mathscr B_N(M,M^\theta) = \Omega\left(NM^{(1-\theta)/3}\right) = \omega(N\log M). } \qquad\text{(1.9)}$$

因此所有 nested-divisor sparse transport bridges 都不能连接 power-spaced dense
anchors 并满足所需 $$O(N\log M)$$ suffix rescue bound。

## 2. Pure dyadic Haar height profile

固定 dyadic stage $$q$$，记

$$h_q=\frac{M}{2^q}, \qquad d_0=2^{q-1}.$$

于是

$$M=2d_0h_q.$$

每个 $$0\le r<M$$ 可唯一写成

$$r=a+jh_q, \qquad 0\le a<h_q, \qquad 0\le j<2d_0.$$

定义 $$0/1$$ height offset

$$\boxed{ z_{a+jh_q} = \begin{cases} 1,&j\equiv0\pmod2,\\ 0,&j\equiv1\pmod2. \end{cases} } \qquad\text{(2.1)}$$

这正是第 $$q$$ 层的 pure Haar bit：size-$$2^q$$ parent coset 的一个
size-$$2^{q-1}$$ child 取 height one，另一个 child 取 height zero。

对 position

$$i=r+\ell M$$

使用 key

$$\boxed{ i\longmapsto(\ell-z_r,i) } \qquad\text{(2.2)}$$

排序全部 positions，再按 key order 赋 ranks，得到 permutation $$x_q$$。

## 3. Top-anchor fixedness 与 earlier-pass no-op

### Lemma 3.1（all gaps at least $$M$$ fix the witness）

任意 gap $$p\ge M$$ 都固定 $$x_q$$。

### Proof

写

$$p=uM+b, \qquad u\ge1, \qquad 0\le b<M.$$

从 $$i=r+\ell M$$ 到 $$i+p$$ 时，新的 $$M$$-level 增加

$$u+\varepsilon, \qquad \varepsilon\in\{0,1\}.$$

所以第一 key coordinate 的增量为

$$u+\varepsilon-(z_{r'}-z_r) \ge0,$$

因为 $$z_{r'}-z_r\le1$$。若第一 coordinate 增量为零，第二 coordinate 仍由
$$i<i+p$$ 正确打破 tie。因此每个 gap-$$p$$ position edge 都沿 key order 正向，
故 $$x_q$$ 被 gap $$p$$ 固定。$$\square$$

特别地，只要

$$\mathcal A_M\subset[M,\infty),$$

就有

$$\boxed{ x_q\in\mathrm{Fix}(\mathcal A_M) = \mathrm{Im}(T_{\mathcal A_M}). } \qquad\text{(3.1)}$$

### Lemma 3.2（earlier dyadic passes are no-op）

对全部 $$1\le p<q$$，

$$\boxed{ F_{M/2^p}(x_q)=x_q. } \qquad\text{(3.2)}$$

### Proof

以 $$h_q$$ 为 residue unit，加上

$$h_p=M/2^p$$

会使 $$j$$ 增加

$$2^{q-p},$$

这是偶数。因此 (2.1) 的 parity 不变。没有 $$M$$-wrap 时第一 key coordinate
不变而 physical position 增加；发生 wrap 时第一 coordinate 增加一。故每条
gap-$$h_p$$ chain 已按 value 递增。$$\square$$

这证明同一个 $$x_q$$ 经过 top anchor 和此前 bridge passes 时全部 no-op；它确实
原封不动到达第 $$q$$ 趟。

## 4. Dyadic actual move count

固定一条 gap-$$h_q$$ chain。它是两条 sorted gap-$$2h_q$$ chains 的交错：

$$A:\ a,a+2h_q,a+4h_q,\ldots,$$

$$B:\ a+h_q,a+3h_q,a+5h_q,\ldots.$$

每个 $$M$$-block 中，$$A$$ 与 $$B$$ 各有 $$d_0$$ 个 positions。由于
$$N=KM$$，两条 child lists 各有 $$Kd_0$$ 个 elements，physical label word 是

$$U=(AB)^{Kd_0}. \qquad\text{(4.1)}$$

在 key order 中，$$A$$ 的 level $$\ell$$ 具有第一 coordinate $$\ell-1$$，而
$$B$$ 的 level $$\ell$$ 具有 coordinate $$\ell$$。同一 key 中，level
$$\ell$$ 的全部 $$B$$-positions physically 早于 level $$\ell+1$$ 的全部
$$A$$-positions。因此 value-sorted label word 精确为

$$W = A^{d_0} \left(B^{d_0}A^{d_0}\right)^{K-1} B^{d_0}. \qquad\text{(4.2)}$$

按 $$A$$-list 自身 value order 写

$$i=\ell d_0+u, \qquad 0\le\ell<K, \qquad 0\le u<d_0.$$

在 $$W$$ 中，$$A_i$$ 前面有

$$b_i=\ell d_0$$

个 $$B$$-elements；在 physical alternating word 中则有 $$i$$ 个。未编号 dyadic
laboratory 的 exact two-list formula给出

$$\begin{aligned} \kappa_{\mathrm chain} &= \sum_{i=0}^{Kd_0-1}|b_i-i|\\ &= K\sum_{u=0}^{d_0-1}u\\ &= \frac{Kd_0(d_0-1)}2. \end{aligned} \qquad\text{(4.3)}$$

gap-$$h_q$$ chains 的数量为

$$h_q=\frac{M}{2d_0}.$$

因此

$$\begin{aligned} \kappa_{h_q}(x_q) &= \frac{M}{2d_0} \frac{Kd_0(d_0-1)}2\\ &= \frac N4(d_0-1)\\ &= \frac N4\left(2^{q-1}-1\right). \end{aligned}$$

这证明 (1.1)。它直接计算 actual alternating-merge distance，不经过 quadratic
majorant 或 global-threshold repetition。

## 5. Mixed-radix Haar fiber witness

现在假设 (1.3)。固定 stage $$q$$，简写

$$g=g_q, \qquad r=r_q, \qquad D=D_{q-1}.$$

于是

$$M=rDg.$$

每个 residue 可唯一写成

$$r_0=a+jg, \qquad 0\le a<g, \qquad 0\le j<rD.$$

定义

$$\boxed{ z_{a+jg} = \begin{cases} 1,&j\equiv0\pmod r,\\ 0,&j\not\equiv0\pmod r. \end{cases} } \qquad\text{(5.1)}$$

并仍按 $$(\ell-z_r,i)$$ 排 positions 赋 ranks，得到 $$x_q$$。Lemma 3.1 原封
不动证明 $$x_q\in\mathrm{Fix}(\mathcal A_M)$$。

对任意 earlier bridge gap $$g_p$$、$$p<q$$，divisor nesting 给出

$$g_{q-1}\mid g_p.$$

以 $$g_q$$ 为 residue unit，加上 $$g_p$$ 会让 $$j$$ 增加 $$r$$ 的倍数，故
(5.1) 不变。与 Lemma 3.2 相同的 key argument 得到

$$\boxed{ F_{g_p}(x_q)=x_q \qquad(p<q). } \qquad\text{(5.2)}$$

在第 $$q$$ 趟，一条 gap-$$g$$ chain 是 $$r$$ 条 sorted gap-$$g_{q-1}$$
chains 的周期性交错。每个 child 在一个 $$M$$-block 中含 $$D$$ 个 residues。
把 child zero 记为 $$A$$，其他 $$r-1$$ 个 children 的 binary projection 记为
$$B$$。Physical projected label word 为

$$U=(AB^{r-1})^{KD}. \qquad\text{(5.3)}$$

Value order 的 projected word 为

$$W = A^D \left(B^{(r-1)D}A^D\right)^{K-1} B^{(r-1)D}. \qquad\text{(5.4)}$$

对第

$$i=\ell D+u$$

个 $$A$$-element，physical word 中此前有 $$(r-1)i$$ 个 $$B$$-elements，value
word 中此前有 $$(r-1)\ell D$$ 个。因此仅计算 $$A/B$$ cross inversions就得到

$$\kappa_{\mathrm chain} \ge K(r-1)\sum_{u=0}^{D-1}u = \frac{K(r-1)D(D-1)}2. \qquad\text{(5.5)}$$

gap-$$g$$ chains 数为

$$g=\frac{M}{rD}.$$

故完整 pass 满足

$$\boxed{ \kappa_{g_q}(x_q) \ge N\frac{r_q-1}{2r_q} \left(D_{q-1}-1\right). } \qquad\text{(5.6)}$$

当 $$r_q=2$$ 时没有被 binary projection 忽略的其他 child pairs，(5.6) 是等式，
并退化为 (1.1)。

## 6. Bounded-gap transport complement

本节只使用未编号 anchor--bridge scratch 已证明的两个事实。

首先，若 prefix 的 minimum gap 为 $$G$$，则在 $$N\ge2G$$ 时存在

$$y_G\in\mathrm{Fix}(P)$$

满足

$$\boxed{ \mathcal F(y_G) \ge \frac18NG. } \qquad\text{(6.1)}$$

其次，若一个 suffix 的全部 gaps 至多为 $$H$$，并把 $$y$$ 变为 $$y'$$，则

$$\boxed{ C_{\mathrm move} \ge \frac{\mathcal F(y)-\mathcal F(y')}{2H}. } \qquad\text{(6.2)}$$

设 terminal anchor block $$\mathcal A_m$$ 满足：

$$\max\mathcal A_m\le Cm, \qquad \mathcal F_N^*(\mathcal A_m)\le ANm. \qquad\text{(6.3)}$$

任意输入执行完整 $$\mathcal A_m$$ block 后都落入
$$\mathrm{Fix}(\mathcal A_m)$$，故输出 footrule 至多 $$ANm$$。

### Lemma 6.1（single quotient jump）

对每个 bridge transition $$g_{q-1}\to g_q$$，suffix rescue cost 满足

$$\boxed{ \mathscr B_N(M,m) \ge \frac{N}{16}r_q-\frac A2N. } \qquad\text{(6.4)}$$

### Proof

取 minimum-gap $$g_{q-1}$$ prefix 的 witness (6.1)。它本身固定此前全部 passes，
所以可直接作为 top-anchor input。余下 suffix 的最大 gap 是 $$g_q$$，最终 terminal
anchor output 的 footrule 至多 $$ANm$$。由 (6.2)，

$$\begin{aligned} C_{\mathrm move} &\ge \frac{Ng_{q-1}/8-ANm}{2g_q}\\ &= \frac N{16}r_q-\frac{ANm}{2g_q}\\ &\ge \frac N{16}r_q-\frac A2N, \end{aligned}$$

因为严格递减 schedule 在 terminal scale 之前有 $$g_q\ge m$$。$$\square$$

### Lemma 6.2（last bridge-to-anchor transport）

$$\boxed{ \mathscr B_N(M,m) \ge \frac{N}{16C}\frac{g_s}{m} - \frac{A}{2C}N. } \qquad\text{(6.5)}$$

### Proof

取 minimum-gap $$g_s$$ prefix 的 witness (6.1)。剩余 terminal anchor gaps 至多
$$Cm$$，最终 footrule 至多 $$ANm$$，所以

$$C_{\mathrm move} \ge \frac{Ng_s/8-ANm}{2Cm},$$

即 (6.5)。$$\square$$

## 7. Cubic-root bridge obstruction

### Theorem 7.1（all nested-divisor bridges fail at power spacing）

设：

1. $$N=KM$$，$$K\ge2$$；
2. top anchor 的全部 gaps 至少为 $$M$$；
3. bridge 是非空 nested-divisor sequence (1.3)；
4. $$g_s\ge m$$，且 terminal anchor 满足 (6.3)。

则 (1.8) 成立。

### Proof

只考察最后一个 divisor stage。令

$$X=\frac{M}{g_{s-1}}, \qquad Y=\frac{g_{s-1}}{g_s}, \qquad Z=\frac{g_s}{m}.$$

它们满足

$$XYZ=\frac Mm. \qquad\text{(7.1)}$$

Mixed-radix Haar bound (5.6) 与 $$(Y-1)/(2Y)\ge1/4$$ 给出

$$\mathscr B_N(M,m) \ge \frac N4(X-1). \qquad\text{(7.2)}$$

Lemmas 6.1–6.2 给出

$$\mathscr B_N(M,m) \ge \frac N{16}Y-\frac A2N, \qquad\text{(7.3)}$$

$$\mathscr B_N(M,m) \ge \frac N{16C}Z-\frac A{2C}N. \qquad\text{(7.4)}$$

由 (7.1)，$$X,Y,Z$$ 至少一个不小于 $$(M/m)^{1/3}$$。分别代入
(7.2)–(7.4)，并统一使用最小 coefficient $$1/(16C)$$，得到

$$\mathscr B_N(M,m) \ge \frac{N}{16C} \left(\frac Mm\right)^{1/3} - \left(\frac A2+\frac14\right)N.$$

这就是 (1.8)。$$\square$$

这里 (7.2)–(7.4) 可以使用三个不同的 prefix-fixed inputs。证明没有把不同输入的
moves 相加；它只使用 $$\mathscr B_N(M,m)$$ 是这些 suffix costs 的 supremum，所以
三个 lower bounds 同时成立，再对其取最大。

若 bridge 为空，则直接从 minimum-gap $$M$$ top prefix 跳到 terminal anchor，
(6.1)–(6.2) 给出更强的 $$\Omega(NM/m)$$ lower bound。因此空 bridge 也不构成
逃逸。

## 8. 对 anchor--bridge blueprint 的含义

第 75 篇迫使 strong anchors power-spaced，未编号 scratch 因此建议在其间保留
sparse transport ladder。本篇说明 nested divisibility 不能提供这种 ladder：

$$\boxed{ \begin{array}{c} \text{若某层 quotient 很大，bounded-gap transport witness 变贵；}\\ \text{若累计 fiber 已很宽，pure Haar merge witness 变贵；}\\ \text{若最后 gap 仍远大于 }m\text{，terminal transport witness 变贵。} \end{array} }$$

这三个因素的乘积固定为 $$M/m$$，所以不能同时保持常数或 logarithmic 大小。

结论覆盖：

- aligned dyadic bridges；
- 任意 mixed-radix nested-divisor bridges；
- unbounded radix ratios；
- 任意 bridge length；
- 任意 top-anchor small-bias directive，只要其 gaps 至少为 $$M$$；
- 任意 terminal anchor，只要满足 (6.3)。

证明使用的 adversaries 都是 prefix-fixed actual inputs，不存在 abstract image、不同
input maxima 或 reachability 问题。

## 9. 主张边界

本篇不能推出：

- 所有 sparse transport bridges 都失败；
- 非整除、近整除或 deliberately sheared bridges 同样满足 (1.8)；
- standard fixed-gap Shellsort 不可能达到 worst-case $$O(N\log N)$$；
- power-spaced dense anchors 本身无用；
- 任意 future-suffix potential 都必须退化为 footrule 或 Haar energy。

剩余 bridge 若存在，必须主动破坏 nested fibers：其 gaps 不能形成从 $$M$$ 到 $$m$$
的 divisor filtration，也不能通过单个巨大 quotient jump绕过该 filtration。最自然的
剩余对象是 nonnested、sheared residue transport，而不是另一种 radix ladder。

## 10. 计算审计与依赖

公式 (1.1)、mixed-radix bound (5.6) 与 Theorem 7.1 都是解析结果，不依赖
finite search。

独立有限回归检查了：

- 70 个 dyadic exact witnesses，覆盖 $$M\in\{4,8,16,32\}$$、$$1\le K\le5$$
  与全部 dyadic stages；
- 1,799 个 mixed-radix stage witnesses，覆盖 $$2\le M\le24$$ 的 divisor chains；
- top-anchor fixedness；
- earlier-pass zero moves；
- dyadic equality (1.1)；
- mixed-radix lower bound (5.6)。

全部通过。Finite regression 只作公式审计，不参与任意参数证明。

本篇依赖：

- 报告 01 的 position-poset、fixed-image 与 preservation interfaces；
- 报告 74 的 terminal dense-anchor footrule bound；
- 未编号 `scratch-power-spaced-anchor-bridge-amortization.md` 的 block-reversal dirty
  fixed witness 与 single-swap footrule Lipschitz bound；
- 未编号 `scratch-aligned-dyadic-quotient-bridge.md` 的 exact two-list merge formula。

## 11. 路线决定

$$\boxed{ \text{aligned dyadic quotient bridge 与全部 nested-divisor generalizations 现已关闭。} }$$

不再尝试 weighted dyadic square-function upper bound，也不继续优化 dyadic anchors、
radix patterns 或 rounding constants。若继续 power-spaced anchor--bridge survivor，只能
研究真正 nonnested 的 cross-scale transport，例如 deliberately sheared residue maps；
任何新 family 都必须先证明它没有隐藏的 long-lived fiber partition。

后续未编号
[Euclidean shear scratch](scratch-euclidean-shear-bridge.md) 已按此门槛选择
bounded-quotient remainder bridge作为第一个 laboratory。它把合法 $$0/1$$ states
精确归约为 top-residue directed-poset ideals，并发现一个必要的 endpoint 修正：只
控制当前 quotient 时，unit-remainder cell 仍有 $$\Theta(NG)$$ actual load；连续两个
partial quotients均有界时，fresh current-modulus bits 虽为 $$O_A(N)$$，原
top-$$M$$ ideals却能跨多次 shear 生存。具体地，全 quotient-one Fibonacci bridge 的
reflected principal semigroup ideal 在中间 remainder pass产生
$$\Omega(N\sqrt M)$$ actual moves。第 77 篇随后把同一 lattice pairing推广到任意
bounded quotient word，并以 $$\Omega_A(N\sqrt M)$$ same-input load关闭整个
bounded-quotient continued-fraction remainder laboratory。第 78 篇又用 quotient
transport／principal-box三分法去掉 quotient bound，覆盖所有下降穿过
$$\sqrt M$$ 的 Euclidean ladders；第 79 篇再用 Apéry staircase关闭全部 fixed-power
shallow Euclidean transitions。这些后续
结果不改变本篇证明本身只关闭 nested-divisor bridges 的范围。
