# 突破二十：高度二两趟 Shellsort 的闭式 comparison-optimal gap

前面的 Pareto 相图显示，纯 comparisons 目标在 `n=8,9` 分别选择 `(5,1)` 与 `(6,1)`。本篇证明这不是偶然：在所有链高度至多为二的两趟 words `(h,1)` 中，均匀随机排列下的标准 insertion 元素比较次数存在闭式公式，并由

$$\boxed{h^*=\left\lceil\frac n2\right\rceil+1}$$

唯一最小化。完整搜索同时找到了这个正定理的精确边界：`n=10` 是高度二最优 gap 首次不再是全部两趟最优的规模，也是两个预处理 gaps 首次击败最佳单预处理 gap 的规模。

## 1. 模型与高度二参数化

沿用第 15 篇的标准 gapped insertion 比较模型。对一条互异元素链 `z`，若 `R(z)` 是从左到右严格新最小值的数量，则

$$\mathrm{cmp}(z)=\mathrm{inv}(z)+|z|-R(z).$$

令第一趟 gap 满足

$$h=n-m\ge\frac n2, \qquad s=n-2m.$$

此时一次 `h`-sort 恰有 `m` 条长度为二的链和 `s` 条 singleton。设均匀随机排列为 `X`，第一趟输出为

$$Y=XF_h.$$

每条二元链恰进行一次元素比较，所以

$$\boxed{\mathbb E[\chi_h(X)]=m.}$$

## 2. 第一趟后的期望 inversions

把每条二元链的低、高端点分别记为 `L_i=min(A_i)`、`H_i=max(A_i)`。输出位置依次为

$$L_1,\ldots,L_m, S_1,\ldots,S_s, H_1,\ldots,H_m.$$

不同位置对的 inversion 概率只依赖其类型：

| 类型 | 对数 | inversion 概率 | 期望贡献 |
| --- | ---: | ---: | ---: |
| `L/L` | `binom(m,2)` | `1/2` | `m(m-1)/4` |
| `H/H` | `binom(m,2)` | `1/2` | `m(m-1)/4` |
| 不同链的 `L/H` | `m(m-1)` | `1/6` | `m(m-1)/6` |
| `L/S` | `ms` | `1/3` | `ms/3` |
| `S/H` | `ms` | `1/3` | `ms/3` |
| `S/S` | `binom(s,2)` | `1/2` | `s(s-1)/4` |

同一链的 `L_i/H_i` 已排序，贡献为零。这里的 `1/6`、`1/3` 分别来自四个或三个独立随机值的相对次序。例如

$$\Pr(\min A>\max B)=\frac16, \qquad \Pr(\min A>S)=\frac13.$$

求和得到

$$\boxed{ \mathbb E[\mathrm{inv}(Y)] =\frac{2m(m-1)}3 +\frac{2ms}3 +\frac{s(s-1)}4. }$$

## 3. 第一趟后的期望 record minima

每个高端点 `H_i` 都不可能成为 left-to-right minimum，因为同一链的 `L_i` 已在它之前出现。

在前 `i` 个链低端点中，各链的 minimum 对称，因此

$$\Pr(L_i\text{ 是新最小值})=\frac1i.$$

对 singleton `S_j`，它成为新最小值，当且仅当它是此前 `2m` 个二元链原始值、此前 `j-1` 个 singletons 以及自身这 `2m+j` 个值中的最小者。因此

$$\Pr(S_j\text{ 是新最小值})=\frac1{2m+j}.$$

由期望的线性性，

$$\boxed{ \mathbb E[R(Y)] =H_m+\sum_{j=1}^{s}\frac1{2m+j} =H_m+H_n-H_{2m}, }$$

其中 `H_k=sum_{j=1}^k 1/j`。

## 4. 总 comparison 闭式公式

最终 gap-1 pass 的期望 comparisons 为

$$\mathbb E[\chi_1(Y)] =\mathbb E[\mathrm{inv}(Y)]+n-\mathbb E[R(Y)].$$

加入第一趟的 `m` 次比较，得到两趟总成本

$$\boxed{ \begin{aligned} C_{n,m}={}&m+n +\frac{2m(m-1)}3 +\frac{2m(n-2m)}3\\ &+\frac{(n-2m)(n-2m-1)}4 -H_m-H_n+H_{2m}. \end{aligned} }$$

整理后为

$$\boxed{ C_{n,m} =\frac{n^2+3n}{4} -\frac{nm}{3} +\frac{m^2}{3} +\frac{5m}{6} -H_n-H_m+H_{2m}. }$$

## 5. 唯一最优 gap

相邻差分化为

$$\boxed{ C_{n,m+1}-C_{n,m} =\frac{4m-2n+7}{6} +\frac1{(2m+1)(2m+2)}. }$$

该差分随 `m` 严格增加：线性项每步增加 `2/3`，正分式的下降量绝对值小于 `1/12`。因此 `C_{n,m}` 在允许的整数区间

$$1\le m\le\left\lfloor\frac n2\right\rfloor$$

严格单峰。

令 `Delta_m=C_{n,m+1}-C_{n,m}`，并令 `M=floor(n/2)`。对偶数 `n=2M`，当 `M>=3` 时，

$$\Delta_{M-2} =-\frac16+\frac1{(2M-3)(2M-2)}<0, \qquad \Delta_{M-1} =\frac12+\frac1{(2M-1)(2M)}>0.$$

对奇数 `n=2M+1`，当 `M>=3` 时，

$$\Delta_{M-2} =-\frac12+\frac1{(2M-3)(2M-2)}<0, \qquad \Delta_{M-1} =\frac16+\frac1{(2M-1)(2M)}>0.$$

`n=4,5` 的边界可直接代入。因此对每个 `n>=4`，唯一极小点为

$$m^*=\left\lfloor\frac n2\right\rfloor-1.$$

换回 gap：

$$\boxed{ h^*=n-m^* =\left\lceil\frac n2\right\rceil+1. }$$

这证明：

> 在所有 `h>=n/2` 的两趟 Shell words `(h,1)` 中，标准 insertion 元素比较次数的均匀期望由 `h=ceil(n/2)+1` 唯一最小化。

例如

$$n=8:\quad h^*=5,\quad C=\frac{2923}{168},$$

$$n=9:\quad h^*=6,\quad C=\frac{10729}{504}.$$

## 6. `n=10` 的双重相变

闭式定理只覆盖 `h>=n/2`，不能未经证明推广到较小 gap。完整 closure-active 枚举显示，`n=4,...,9` 时，高度二公式给出的 gap 同时也是全部两趟 words 中的最优 gap；`n=10` 首次失效。

在 `n=10`，高度二范围仍由公式唯一选择

$$(6,1), \qquad C(6,1)=\frac{4597}{180}.$$

但全部两趟 words 的最优解变为

$$\boxed{ (4,1), \qquad C(4,1)=\frac{1531}{60}. }$$

并且

$$C(6,1)-C(4,1)=\frac1{45}.$$

Gap `4` 会产生长度为三的链，因此它恰好越出了高度二定理的范围。

同一规模还首次出现“两个预处理 gaps 严格优于任意单预处理 gap”：

$$\boxed{ (9,6,1), \qquad C(9,6,1)=\frac{64289}{2520}. }$$

而

$$C(4,1)-C(9,6,1)=\frac{13}{2520}>0.$$

完整结果如下；右列是在全部至少三趟的 closure-active words 中取最小值。

| `n` | 最佳两趟 word 与成本 | 最佳至少三趟 word 与成本 | 多趟胜出 |
| ---: | --- | --- | --- |
| 4 | `(3,1)`, `21/4` | `(3,2,1)`, `79/12` | 否 |
| 5 | `(4,1)`, `463/60` | `(4,3,1)`, `523/60` | 否 |
| 6 | `(4,1)`, `319/30` | `(4,5,1)`, `34/3` | 否 |
| 7 | `(5,1)`, `2903/210` | `(6,4,1)`, `1511/105` | 否 |
| 8 | `(5,1)`, `2923/168` | `(7,5,1)`, `14923/840` | 否 |
| 9 | `(6,1)`, `10729/504` | `(8,5,1)`, `54041/2520` | 否 |
| 10 | `(4,1)`, `1531/60` | `(9,6,1)`, `64289/2520` | **是** |

这给出了一个比有限最优表更有解释力的结构：高度二阶段存在任意 `n` 的闭式 gap；当 `n=10` 首次允许更深链带来微小优势时，最优单 gap 从 `ceil(n/2)+1` 跳到 `4`，同时第二个预处理 gap 也首次变得值得付出额外比较。

## 7. 证明与计算的边界

本篇对任意 `n>=4` 严格证明的是**高度二范围**的唯一最优公式。以下是完整有限枚举结论，而不是已证明的一般定理：

- `n<=9` 时该 gap 也是全部两趟 words 的最优 gap；
- `n=10` 是这个推广的首个反例；
- `n=10` 是至少三趟方案首次击败最佳两趟方案的规模。

下一步应寻找一般 `h` 的 order-statistic 公式，解释为何 `h=4` 在 `n=10` 首次胜出，并研究后续最优预处理 gap 数量的相变。

这一问题已在第 26 篇解决：任意 `h` 的两趟 comparisons 可由两链超几何 interleaving 精确计算。第 27 篇进一步表明，最佳链高度并不单调变化，连续渐近模型指向立方根而不是平方根 gap 尺度。

## 8. 复现

闭式公式与全部排列核验：

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'

python tools\shell_sort_two_pass_comparisons.py `
    --maximum-n 9 `
    --verify
```

`n=10` 的 pass-count 最优值由紧凑后端输出：

```powershell
build\shell_sort_pareto_compact.exe `
    --n 10 `
    --output build\shell-sort-pareto-n10-pass-best.json
```

程序全程累计所有 `10!` 个输入的整数成本分子，报告中的期望值再以 `10!` 约分，没有使用浮点比较。
