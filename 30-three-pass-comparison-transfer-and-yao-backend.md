# 突破二十五：固定趟数成本转移与 Yao 三趟解析后端

第 29 篇给出了 `(h,k,1)` 的精确 chain-counter DP，但其状态数

$$(q+2)^s(q+1)^{h-s}, \qquad n=qh+s,$$

只适合充当小规模 oracle。本篇不再优化该指数状态空间，而是把 Yao 1980 与 Janson–Knuth 1997 的三趟 exchange/inversion 分析翻译到本项目的标准 insertion 元素比较模型。

结果分为三层：首先证明固定趟数下 comparisons 与 moves 逐输入只差 `O(n)`；其次证明三趟的前两次 move 期望都能由两链超几何概率精确计算；最后把第三趟接到 Yao 的 `psi(h,g)` 与 Janson–Knuth 的统一误差上，得到一个不依赖 chain-counter 状态数的解析后端，以及标准 comparisons 下严格的 `O(n^(23/15))` 构造上界。

这里不能写成 `Theta(n^(23/15))`。Janson–Knuth 给出的是达到该阶的 increments；当前取得的经典全文没有给出匹配的三趟下界。已知一般固定三趟平均下界只有 `Omega(n^(4/3))` 量级，二者之间仍有缺口。

## 1. 固定趟数 comparisons–moves 转移定理

对数组状态 `x` 的一次 gap-`h` pass，记

$$\kappa_h(x)$$

为各条 `h`-链上的 inversion 总数，也就是 gapped insertion 的成功比较／移动数；记

$$\chi_h(x)$$

为元素之间的全部比较数。第 `r` 条非空链长度为 `ell_r`，left-to-right minima 数为 `R(x^(r))`。已有逐链恒等式

$$\chi_h(x) =\kappa_h(x) +\sum_{r=0}^{h-1} \left(\ell_r-R(x^{(r)})\right).$$

每条非空链至少有一个 record，所以

$$0\le \ell_r-R(x^{(r)})\le\ell_r-1.$$

对全部链求和，得到逐输入界

$$\boxed{ 0\le\chi_h(x)-\kappa_h(x)\le n-h<n. }$$

现在取任意长度为 `p` 的 gap word

$$w=(h_1,\ldots,h_p),$$

并令 `x_(j-1)` 是第 `j` 趟开始前的状态。逐趟相加便得到：

$$\boxed{ 0\le C_{\mathrm{cmp},w}(x)-C_{\mathrm{move},w}(x) \le \sum_{j=1}^{p}(n-h_j) \le pn. }$$

这是逐输入结论，因此无需输入独立性，也无需均匀分布。它立即推出：

- 对任意输入分布，期望 comparisons 与期望 moves 之差不超过同一上界；
- 对最坏输入，两种 worst-case costs 之差也不超过同一上界；
- 对固定 `p`，若 move 主项是 `omega(n)`，comparisons 与 moves 具有相同主阶；
- 若 move 渐近为 `a_n+O(e_n)`，且 `e_n=Omega(n)`，则 comparison 渐近可写成 `a_n+O(e_n)`，主项常数不变。

特别地，两趟的 `n^(5/3)` 与本篇三趟构造的 `n^(23/15)` 都严格大于线性项，所以经典 exchange/inversion 主项可以合法转移到当前 comparison 模型。

## 2. 三趟成本的右作用记号

沿用第 00 篇约定，word `(h,g,1)` 从左到右执行：

$$X\longmapsto XF_h\longmapsto XF_hF_g\longmapsto XF_hF_gF_1.$$

标准 comparison 成本为

$$\begin{aligned} C_{\mathrm{cmp}}(n;h,g) ={}&\mathbb E[\chi_h(X)]\\ &+\mathbb E[\chi_g(XF_h)]\\ &+\mathbb E[\chi_1(XF_hF_g)]. \end{aligned}$$

move/exchange 成本则是

$$\begin{aligned} C_{\mathrm{move}}(n;h,g) ={}&\mathbb E[\kappa_h(X)]\\ &+\mathbb E[\kappa_g(XF_h)]\\ &+\mathbb E[\mathrm{inv}(XF_hF_g)]. \end{aligned}$$

固定三趟转移定理给出

$$\boxed{ 0\le C_{\mathrm{cmp}}-C_{\mathrm{move}} \le 3n-h-g-1<3n. }$$

## 3. 第一趟 moves 已有精确公式

若第 `r` 条 `h`-链长度为

$$\ell_r=1+\left\lfloor\frac{n-1-r}{h}\right\rfloor,$$

则均匀随机输入的第一趟 move 期望为

$$\boxed{ M_1(n,h) =\mathbb E[\kappa_h(X)] =\frac14\sum_{r=0}^{h-1}\ell_r(\ell_r-1). }$$

这一步完全精确，并且

$$M_1(n,h)=\frac{n^2}{4h}+O(n).$$

## 4. 第二趟 moves 也可由两链概率精确计算

第二趟 move 数是 `XF_h` 在各条模 `g` 位置链中的 inversion 数。考虑物理位置

$$i<j, \qquad i\equiv j\pmod g.$$

写成

$$i=r+qh, \qquad j=s+th.$$

若 `r=s`，两位置位于同一条已排序的 `h`-链中，inversion 概率为零。若 `r!=s`，它们分别是长度 `ell_r,ell_s` 两条链中的 order statistics，故第 26 篇的超几何概率给出

$$\Pr((XF_h)_i>(XF_h)_j) =p_{\ell_r,\ell_s}(q,t).$$

因此

$$\boxed{ M_2(n;h,g) =\mathbb E[\kappa_g(XF_h)] = \sum_{ \substack{i<j\\ i\equiv j\pmod g\\ i\not\equiv j\pmod h} } p_{\ell_{i\bmod h},\ell_{j\bmod h}} \left( \left\lfloor\frac ih\right\rfloor, \left\lfloor\frac jh\right\rfloor \right). }$$

这是任意有限 `n,h,g` 的精确有理公式。直接实现至多考察 `O(n^2)` 个位置对，不需要枚举 `h`-ordered permutations，更不需要第 29 篇的

$$\prod_r(\ell_r+1)$$

个计数状态。

当前工具已把该公式与 chain-counter oracle 的第二趟 move 分量逐项核验到全部 `n<=8`、`1<g<h<n`，35 个实例完全相等。

## 5. 真正困难的第三趟与 Yao 的 `psi`

以下先处理

$$\gcd(h,g)=1.$$

Janson–Knuth 把 Yao 的第三趟系数化为

$$\boxed{ \psi(h,g) =\frac12 \sum_{d=1}^{g-1} \sum_{r=0}^{h-1} \binom{h-1}{r} \left(\frac dg\right)^r \left(1-\frac dg\right)^{h-1-r} \left| r-\left\lfloor\frac{hd}{g}\right\rfloor \right|. }$$

换言之，对每个 `d`，内层是一个参数为 `(h-1,d/g)` 的 binomial 随机变量相对于 `floor(hd/g)` 的绝对偏差期望。这个有限和可以用精确有理数计算，也可以在 `O(hg)` 时间内用对数 PMF 稳定计算。

Janson–Knuth 的统一第三趟定理为

$$\boxed{ M_3(n;h,g) :=\mathbb E[\mathrm{inv}(XF_hF_g)] =\psi(h,g)n+O(g^3h^2), }$$

其中 `O` 常数不依赖 `g,h,n`。因此前两趟精确、第三趟渐近的混合 evaluator 满足

$$\boxed{ C_{\mathrm{move}}(n;h,g) =M_1(n,h)+M_2(n;h,g)+\psi(h,g)n+O(g^3h^2). }$$

再用 comparisons–moves 转移定理：

$$\boxed{ C_{\mathrm{cmp}}(n;h,g) =M_1(n,h)+M_2(n;h,g)+\psi(h,g)n +O(g^3h^2+n). }$$

这就是经典三趟分析在当前标准 comparison 模型中的统一接口。

## 6. `psi` 的尺度与算术变量

Janson–Knuth 式 (7.7) 给出

$$\boxed{ \psi(h,g) =g\sqrt{\frac{\pi h}{128}} +O(g^{-1/2}h^{1/2}) +O(gh^{-1/2}). }$$

必须注意主项是

$$g\sqrt h,$$

不是 `sqrt(h)/g`。后者属于第二趟主项。

`psi` 的精确有限和仍依赖

$$\left\lfloor\frac{hd}{g}\right\rfloor,$$

所以 `h mod g` 并不是无关紧要的有限噪声。连续尺度决定幂次，residue arithmetic 则可能进入有限主系数和最优整数 pair 的锯齿。

## 7. Janson–Knuth 三趟构造的严格 comparison 上界

对互质 gaps，三趟 move 各部分及误差的数量级是

$$\begin{array}{c|c} \text{部分}&\text{数量级}\\ \hline M_1&n^2/h\\ M_2&n^{3/2}\sqrt h/g+hn\\ M_3&ng\sqrt h+ng^{-1/2}\sqrt h+ng/\sqrt h+g^3h^2. \end{array}$$

取

$$h=\Theta(n^{7/15}), \qquad g=\Theta(n^{1/5}), \qquad \gcd(h,g)=1.$$

互质性不妨碍构造：可先取 `g=Theta(n^(1/5))`，再取

$$h=mg+1$$

逼近 `n^(7/15)`，自动有 `gcd(h,g)=1`。

代入后：

$$\frac{n^2}{h}=\Theta(n^{23/15}),$$

$$\frac{n^{3/2}\sqrt h}{g} =\Theta(n^{23/15}),$$

$$g^3h^2=\Theta(n^{23/15}),$$

而 `hn`、`ng sqrt(h)` 与 `psi` 的其余误差项都为更低阶。固定三趟 comparison correction 只有 `O(n)`，也更低阶。因此：

$$\boxed{ \min_{1<g<h<n}C_{\mathrm{cmp}}(n;h,g) =O(n^{23/15}). }$$

这是“存在一族 increments 达到该阶”的构造上界。它不推出：

- 全局最优 `h` 必须是 `Theta(n^(7/15))`；
- 全局最优 `g` 必须是 `Theta(n^(1/5))`；
- 三趟最小成本是 `Theta(n^(23/15))`；
- 该尺度具有唯一的连续最优常数。

Vitányi 给出的固定 `p` 平均一般下界在 `p=3` 时为

$$\Omega(n^{4/3}),$$

尚不能与 `n^(23/15)` 上界匹配。

## 8. 非互质 gaps 与 common-factor penalty

令实际 gaps 为

$$H=ch, \qquad K=cg, \qquad \gcd(h,g)=1,$$

其中

$$c=\gcd(H,K).$$

Janson–Knuth Theorem 2 对 `(ch,cg,1)` 给出三趟 moves：

$$M_1=\frac{n^2}{4ch}+O(n),$$

$$M_2 =\frac1{8g}\sqrt{\frac{\pi}{ch}} (h-1)n^{3/2} +O(hn),$$

以及

$$\begin{aligned} M_3={}&\psi(h,g)n +\frac18\sqrt{\frac\pi c}(c-1)n^{3/2}\\ &+O((c-1)g\sqrt h\,n) +O(c^2g^3h^2). \end{aligned}$$

这表明 `gcd(H,K)` 会直接产生跨越 `c` 个子数组的 cross-inversion 主项，而不只是改变低阶商余。特别是 common factor 增长时，额外的

$$\frac{c-1}{\sqrt c}n^{3/2}$$

可能显著惩罚非互质 pairs。

当 `K` 整除 `H` 时，无权变换有

$$F_HF_K=F_K,$$

但第一趟仍可能通过降低第二趟路径成本而有价值。这成为一个干净的“语义被吸收但成本可能有收益”的子问题；上式说明这种收益必须与 common-factor cross-inversions 和额外 pass comparisons 一起比较。

## 9. 新解析后端及三角验证

实现见

`tools/shell_sort_three_pass_yao.py`。

“evaluator”在这里指可计算经典主项、误差尺度和精确前两趟，并不表示它能可靠排序候选尺度内的不同 `(h,g)`。在 Janson–Knuth 尺度上，`O(g^3h^2)` 与总成本上界同阶；误差被进一步分解或改进之前，该工具只能证明构造族的 `O(n^(23/15))`，不能充当三趟最优 gap 优化器。

它提供：

1. `M_1(n,h)` 的精确有理值；
2. `M_2(n;h,g)` 的精确两链超几何和；
3. `psi(h,g)` 的精确有理计算或稳定浮点计算；
4. 互质情形的 `psi(h,g)n+O(g^3h^2)`，以及一般 common-factor cross term；
5. comparisons 相对 moves 的精确 `[0,3n-h-g-1]` 转移区间；
6. 自动构造互质的 Janson–Knuth 尺度 pair；
7. 与第 29 篇 count-vector DP 的前两趟 move 分量交叉验证。

作为文献公式回归，程序得到

$$\psi(901,30)=140.017522973\ldots,$$

与 Janson–Knuth 表中的 `140.018` 一致。

对小规模 oracle 例子

$$n=10, \qquad(h,g)=(5,3),$$

解析后端和 DP 都精确得到

$$M_1=\frac52, \qquad M_2=\frac{10}{3}.$$

同时

$$\psi(5,3)=\frac{59}{81}, \qquad \psi(5,3)n\approx7.28395,$$

而 DP oracle 给出精确最终 moves

$$M_3=\frac{1952}{315}\approx6.19683.$$

两者之差是有限误差，而不是公式矛盾；经典定理只保证它属于 `O(g^3h^2)`。

复现：

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'

python tools\shell_sort_three_pass_yao.py --verify-through 8
python tools\shell_sort_three_pass_yao.py `
    --n 10 --h 5 --g 3 --exact-psi --compare-oracle
python tools\shell_sort_three_pass_yao.py --n 1000 --constructed
```

## 10. 状态预算内的有限精确目标

作为解析后端的有限 oracle，而不是渐近证据，count-vector DP 新增了显式状态预算扫描。对 `n<=10`，全部 `(h,g)` pairs 的最大状态数只有 `768`，所以预算 `1000` 已完整覆盖，不发生候选剪枝。

| `n` | 最佳三趟 word | `gcd(h,g)` | 三趟 comparisons | 最佳两趟 comparisons | 三趟减两趟 |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 4 | `(3,2,1)` | 1 | `79/12` | `21/4` | `4/3` |
| 5 | `(4,3,1)` | 1 | `523/60` | `463/60` | `1` |
| 6 | `(5,4,1)` | 1 | `683/60` | `319/30` | `3/4` |
| 7 | `(6,4,1)` | 2 | `1511/105` | `2903/210` | `17/30` |
| 8 | `(7,5,1)` | 1 | `14923/840` | `2923/168` | `11/30` |
| 9 | `(8,5,1)` | 1 | `54041/2520` | `10729/504` | `11/70` |
| 10 | `(9,6,1)` | 3 | `64289/2520` | `1531/60` | `-13/2520` |

因此：

$$\boxed{ n=10 \text{ 是该精确范围内三趟首次严格击败最佳两趟的规模。} }$$

改善量只有

$$\frac{13}{2520},$$

说明这是一个非常细的有限相变。最优 word `(9,6,1)` 的逐趟 comparisons 分解为

$$1, \qquad 4, \qquad \frac{51689}{2520}.$$

它还有

$$\gcd(9,6)=3.$$

所以“小规模最优 pair 强烈偏好互质”已经被这个最小相变否定。Janson–Knuth 的 common-factor penalty 是渐近结构，不能机械地用于断言有限最优 pair 必须互质；预处理收益、pass correction 和 cross-inversions 在小规模仍会竞争。

复现时由状态预算而非 `n` 单独控制：

```powershell
python tools\shell_sort_three_pass_dp.py `
    --scan-through 10 `
    --state-budget 1000
```

## 11. 当前结论边界与下一步

**后续状态：**第 43 篇已把第三趟误差改进为一般互质参数下的 `O(g^3h^(3/2))`；第 44 篇据此把本篇的 `O(n^(23/15))` comparison 构造提升为 `O(n^(3/2))`。以下文字保留本篇完成时的证明边界。

本篇已经完成了经典三趟理论向当前代数成本模型的第一层翻译：

$$\boxed{ \begin{aligned} &\text{固定趟数 comparisons 与 moves 逐输入只差 }O(n);\\ &\text{三趟前两次 move 期望可精确多项式计算；}\\ &\text{第三趟由 }\psi(h,g)n+O(g^3h^2)\text{ 控制；}\\ &\text{标准 comparisons 存在 }O(n^{23/15})\text{ 的三趟构造。} \end{aligned} }$$

下一步不应立刻宣布三趟最优尺度，而应围绕解析 evaluator 做两类工作：

1. 用 `psi` 的精确有限和系统比较 `gcd`、`h mod g`、`h=ag+/-1` 与整除类型；
2. 研究 `O(g^3h^2)` 是否能在目标参数区间缩小，因为它当前与 `n^(23/15)` 主界同阶，阻止了类似两趟那样的显式最优常数和全局 argmin 定理。
