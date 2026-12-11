# 第二趟临界 order-statistic 极限

第 45 篇已经计算三趟临界窗口中第三趟的 heat-kernel 主项。本篇完成第二趟：从有限位置对超几何公式出发，在

$$h=\Theta(\sqrt n), \qquad g=\Theta(n^{1/4})$$

下证明两条不同 `h`-chains 的局部 order statistics 收敛到独立 Gaussian fluctuations，并把 `g`-spaced 位置对变成二维 Riemann sum。

## 1. 主定理

设

$$h_n=m_ng_n+1,$$

$$\frac{h_n}{\sqrt n}\longrightarrow c>0, \qquad \frac{g_n}{n^{1/4}}\longrightarrow d>0.$$

令

$$M_2(n;h,g) =\mathbb E[\kappa_g(XF_h)]$$

为执行 `h`-sort 后第二趟 `g`-sort 的成功 comparisons／moves。则

$$\boxed{ \frac{M_2(n;h_n,g_n)}{n^{3/2}} \longrightarrow \frac{\sqrt{\pi c}}{8d}. }$$

该常数与 Janson–Knuth 第二趟形式主项一致；本篇所需的新内容是在 `h=Theta(sqrt(n))` 时把他们可为 `O(hn)` 的 remainder sharpen 到 `o(n^(3/2))`，从而得到真正的临界极限。

## 2. 精确位置对表示

第 30 篇已经证明有限恒等式

$$\boxed{ M_2(n;h,g) = \sum_{ \substack{ 0\le i<j<n\\ i\equiv j\pmod g\\ i\not\equiv j\pmod h }} \Pr((XF_h)_i>(XF_h)_j). }$$

写

$$i=r+qh, \qquad 0\le r<h.$$

若第 `r` 条 `h`-chain 长度为 `ell_r`，则 `(XF_h)_i` 是该 chain 中第 `q+1` 个 order statistic。用独立连续键值生成随机排列后，不同 `h`-chains 使用互不相交的独立样本，所以两条不同 chains 的 order statistics 独立。

具体地，若

$$U_{r,q} =(XF_h)_{r+qh},$$

则

$$U_{r,q} \sim \mathrm{Beta} (q+1,\ell_r-q),$$

并且不同 `r` 对应的整个 order-statistic vectors 相互独立。

## 3. 物理位置与 order quantile

令

$$\alpha_i =\frac{q+1}{\ell_r+1}$$

是位置 `i=r+qh` 对应 order statistic 的均值。由于所有 chain lengths 只取

$$L=\left\lfloor\frac nh\right\rfloor, \qquad L+1,$$

直接比较 `i=r+qh` 与 `n=Lh+rho` 得到统一估计

$$\boxed{ \alpha_i =\frac in+O\left(\frac hn\right). }$$

在当前尺度下

$$\frac hn=O(n^{-1/2}),$$

严格小于 order-statistic fluctuation 的 `n^(-1/4)` 尺度。因此 chain-length parity、floor 和 sawtooth 只影响低阶项。

若

$$\frac in\longrightarrow x\in(0,1),$$

则 Beta variance 公式给出

$$\mathrm{Var}(U_{r,q}) =\frac{\alpha_i(1-\alpha_i)}{\ell_r+2} =c x(1-x)n^{-1/2}(1+o(1)).$$

故

$$n^{1/4}(U_{r,q}-\alpha_i) \Longrightarrow N(0,cx(1-x)).$$

## 4. 局部两链极限

取合法位置对 `i<j`，并令

$$x_n=\frac in\longrightarrow x\in(0,1),$$

$$u_n=\frac{j-i}{n^{3/4}} \longrightarrow u\in[0,\infty).$$

假设 `i` 与 `j` 位于不同的 `h`-chains。由第 3 节，

$$n^{1/4}(\alpha_j-\alpha_i) =u+o(1).$$

两条 chains 独立，且 `j/n-x_n=O(n^(-1/4))`，所以两个 order statistics 的方差在主阶上相同。Beta density 的 Stirling 展开在

$$x\in[\varepsilon,1-\varepsilon], \qquad 0\le u\le A$$

上一致给出二维 Gaussian approximation。因此

$$\boxed{ \Pr((XF_h)_i>(XF_h)_j) \longrightarrow \Phi\left( -\frac{u}{\sqrt{2c\,x(1-x)}} \right). }$$

这里 `Phi` 是标准正态分布函数。

### 统一性说明

Beta order statistic 等价于二项尾事件。对参数位于 compact bulk 的 binomial PMF 使用局部 Stirling 公式，误差在 bounded standardized displacement 上一致；对超出该区域的 displacement 使用 Chernoff bound。由此同时得到：

1. 上述局部极限在每个固定 `epsilon,A` 上一致；
2. 大 separation 有 Gaussian tail envelope；
3. endpoint contribution 可由 `sqrt(x(1-x))` 型可积函数控制。

## 5. 大 separation 与 endpoints

对 `i` 固定，合法第二位置写成

$$j=i+sg, \qquad s\ge1.$$

定义

$$u_s=\frac{sg}{n^{3/4}}.$$

order-statistic Chernoff bound 和第 3 节的 quantile 误差给出统一求和界

$$\boxed{ \sum_{s\ge1} \Pr((XF_h)_i>(XF_h)_{i+sg}) \le C\left( 1+\frac{n^{3/4}}g \sqrt{x_i(1-x_i)+n^{-1/2}} \right), }$$

其中超出数组范围的 `s` 不计，`x_i=i/n`，同 chain pairs 可先保留在右侧。

该式有两个用途。

第一，在 bulk 中截去 `u_s>A` 后，归一化贡献随 `A->infinity` 一致趋于零。

第二，对 endpoint 集合

$$x_i\in[0,\varepsilon]\cup[1-\varepsilon,1]$$

求和并除以 `n^(3/2)`，上界为

$$C\int_{[0,\varepsilon]\cup[1-\varepsilon,1]} \sqrt{x(1-x)}\,dx+o(1),$$

它在 `epsilon->0` 时趋于零。因此可以先在 compact bulk 上使用一致 CLT，最后移除两个截断。

## 6. 同一 `h`-chain 的零 inversion pairs

精确位置对公式删除

$$i\equiv j\pmod h$$

的 pairs，因为同一条 `h`-chain 已经排序。又因

$$\gcd(h,g)=1,$$

同时满足模 `g` 与模 `h` 同余等价于

$$j-i\equiv0\pmod{hg}.$$

此类 pairs 总数至多

$$\sum_{q\ge1}(n-qhg)_+ =O\left(\frac{n^2}{hg}\right).$$

当前尺度下

$$\frac{n^2}{hg} =O(n^{5/4}) =o(n^{3/2}).$$

即使把每一项粗界为 `1`，删除它们也不改变主极限。

## 7. `g`-spaced pairs 的 Riemann sum

相邻 `u_s` 的网格宽度是

$$\Delta u =\frac{g}{n^{3/4}} \sim\frac d{\sqrt n}.$$

所以对每个 bulk 起点 `i`，第 4、5 节给出

$$\frac1{\sqrt n} \sum_{s\ge1} \Pr((XF_h)_i>(XF_h)_{i+sg}) \longrightarrow \frac1d \int_0^\infty \Phi\left( -\frac{u}{\sqrt{2c\,x(1-x)}} \right)du.$$

再对 `i/n` 作 Riemann sum，并使用第 5 节移除 endpoints、第 6 节移除同-chain pairs，得到

$$\boxed{ \frac{M_2(n;h,g)}{n^{3/2}} \longrightarrow \frac1d \int_0^1\int_0^\infty \Phi\left( -\frac{u}{\sqrt{2c\,x(1-x)}} \right)du\,dx. }$$

## 8. 闭式计算

对任意 `sigma>0`，

$$\int_0^\infty \Phi\left(-\frac u\sigma\right)du =\frac\sigma{\sqrt{2\pi}}.$$

取

$$\sigma=\sqrt{2c\,x(1-x)}$$

后，

$$\begin{aligned} \mathcal M_2(c,d) &=\frac{\sqrt c}{d\sqrt\pi} \int_0^1\sqrt{x(1-x)}\,dx\\ &=\frac{\sqrt c}{d\sqrt\pi} B\left(\frac32,\frac32\right)\\ &=\boxed{ \frac{\sqrt{\pi c}}{8d} }. \end{aligned}$$

这证明主定理。

## 9. 总临界 comparison functional

第一趟精确公式立即给出

$$\frac{M_1(n,h)}{n^{3/2}} \longrightarrow \frac1{4c}.$$

第 45 篇已经证明

$$\frac{M_3(n;h,g)}{n^{3/2}} \longrightarrow \mathcal M_3(c,d).$$

固定三趟 comparisons 与 moves 的逐输入差小于 `3n`，所以除以 `n^(3/2)` 后消失。于是得到直接推论：

$$\boxed{ \frac{C_\mathrm{cmp}(n;h_n,g_n)}{n^{3/2}} \longrightarrow \mathcal C_3(c,d), }$$

其中

$$\boxed{ \mathcal C_3(c,d) =\frac1{4c} +\frac{\sqrt{\pi c}}{8d} +\mathcal M_3(c,d). }$$

这只是 `h=mg+1` 临界窗口内的连续成本函数。本篇本身不优化 `(c,d)`，也不把它称为全局最优 gap 定理。

## 10. 结论边界

已经证明：

- `M2/n^(3/2)` 的闭式临界极限；
- `M1+M2+M3` 以及标准 comparisons 的完整临界 functional；
- floor、两类 chain lengths、同-chain pairs、endpoints 和大 separation 都是低阶修正。

本篇仍未证明：

- `C3(c,d)` 极小点的存在、唯一性或数值位置；
- 全局最优 gaps 必须位于该临界窗口；
- matching `Omega(n^(3/2))` lower bound；
- 一般互质 residues 的完整临界 functional；
- 整数 argmin consistency。

**后续状态：**第 47 篇已经把

$$\inf_{c,d>0}\mathcal C_3(c,d)$$

严格降为 `lambda=1/(cd^2)` 的一维优化，证明极小点存在并给出数值定位；第 48 篇又证明第二趟极限及完整 functional 对全部互质临界 residues 保持不变。第 53 篇进一步把本篇的临界 order-statistic 机制提升为不要求互质的全尺度 `M2` lower bound，并在正则互质区域中完成 localization；短链区域、一般非互质全局问题和整数 argmin consistency 仍未解决。
