# 三趟 Shellsort 的标准 comparisons `O(n^(3/2))` 构造上界

第 43 篇证明：对全部

$$1<g<h, \qquad \gcd(h,g)=1, \qquad n\ge4h,$$

第三趟剩余 inversions 满足

$$M_3(n;h,g) =\psi(h,g)n+O(g^3h^{3/2}).$$

本篇把该 residual 定理与前两趟经典估计、固定趟数 comparisons–moves 转移结合，得到标准 gapped-insertion 元素比较模型中的构造上界：

$$\boxed{ \min_{1<g<h<n} C_\mathrm{cmp}(n;h,g) =O(n^{3/2}). }$$

这里输入是 `S_n` 上的均匀随机排列，gap word 是 `(h,g,1)`。

## 1. 一般互质参数的 comparison envelope

三趟 move 成本写为

$$C_\mathrm{move}(n;h,g) =M_1(n,h)+M_2(n;h,g)+M_3(n;h,g).$$

第 30 篇记录的前两趟统一界为

$$M_1(n,h) =O\left(\frac{n^2}{h}+n\right),$$

$$M_2(n;h,g) =O\left( \frac{n^{3/2}\sqrt h}{g} +hn \right).$$

Janson–Knuth 对 `psi` 的估计给出

$$\psi(h,g) =g\sqrt{\frac{\pi h}{128}} +O(g^{-1/2}h^{1/2}) +O(gh^{-1/2}),$$

特别地，当 `1<g<h` 时，

$$\psi(h,g)=O(g\sqrt h).$$

第 43 篇再给出

$$M_3(n;h,g) =\psi(h,g)n+O(g^3h^{3/2}).$$

因此对全部满足上述互质条件和 `n>=4h` 的参数，

$$\boxed{ \begin{aligned} C_\mathrm{move}(n;h,g) =O\bigg(& \frac{n^2}{h} +\frac{n^{3/2}\sqrt h}{g} +hn\\ &+ng\sqrt h +g^3h^{3/2} +n \bigg). \end{aligned} }$$

固定三趟 comparisons–moves 转移是逐输入不等式

$$0\le C_\mathrm{cmp}-C_\mathrm{move} \le3n-h-g-1<3n.$$

所以同一个 envelope 对标准 comparisons 成立：

$$\boxed{ \begin{aligned} C_\mathrm{cmp}(n;h,g) =O\bigg(& \frac{n^2}{h} +\frac{n^{3/2}\sqrt h}{g} +hn\\ &+ng\sqrt h +g^3h^{3/2} +n \bigg). \end{aligned} }$$

## 2. 不依赖数论子序列的显式互质 gaps

固定任意常数

$$c>0, \qquad d>0.$$

对充分大的 `n` 定义

$$\boxed{ g_n=\left\lfloor d n^{1/4}\right\rfloor, }$$

$$\boxed{ m_n =\left\lfloor \frac{c n^{1/2}}{g_n} \right\rfloor, \qquad h_n=m_ng_n+1. }$$

则恒有

$$\gcd(h_n,g_n)=1.$$

而且

$$g_n =d n^{1/4}+O(1),$$

$$h_n =c n^{1/2}+O(n^{1/4}),$$

所以

$$g_n\sim d n^{1/4}, \qquad h_n\sim c n^{1/2}.$$

特别地，充分大的 `n` 自动满足

$$1<g_n<h_n<n, \qquad n\ge4h_n.$$

该构造对每个充分大的整数 `n` 都定义，不需要限制到素数或其他数论子序列。

## 3. 五项全部落在 `n^(3/2)`

把上一节的 gaps 代入 comparison envelope：

$$\frac{n^2}{h_n}=O(n^{3/2}),$$

$$\frac{n^{3/2}\sqrt{h_n}}{g_n} =O(n^{3/2}),$$

$$h_nn=O(n^{3/2}),$$

$$ng_n\sqrt{h_n}=O(n^{3/2}),$$

以及

$$g_n^3h_n^{3/2}=O(n^{3/2}).$$

comparison correction `O(n)` 为严格低阶。因此

$$\boxed{ C_\mathrm{cmp}(n;h_n,g_n) =O(n^{3/2}). }$$

取所有合法 pairs 的最小值便得到：

$$\boxed{ \min_{1<g<h<n} C_\mathrm{cmp}(n;h,g) =O(n^{3/2}). }$$

## 4. 当前 envelope 中幂指数选择的唯一性

考虑幂尺度

$$h=n^{a+o(1)}, \qquad g=n^{b+o(1)}, \qquad 0<b<a<1.$$

第 1 节五个主要 monomials 的指数依次为

$$E_1=2-a,$$

$$E_2=\frac32+\frac a2-b,$$

$$E_3=1+a,$$

$$E_4=1+b+\frac a2,$$

$$E_5=3b+\frac{3a}{2}.$$

令

$$\mathcal E(a,b) =\max\{E_1,E_2,E_3,E_4,E_5\}.$$

若

$$\mathcal E(a,b)\le\frac32,$$

则由

$$2-a\le\frac32$$

与

$$1+a\le\frac32$$

分别得到 `a>=1/2` 和 `a<=1/2`，所以

$$a=\frac12.$$

再由

$$\frac32+\frac a2-b\le\frac32$$

与

$$1+b+\frac a2\le\frac32$$

分别得到 `b>=1/4` 和 `b<=1/4`，所以

$$b=\frac14.$$

直接代入可见 `E_5=3/2`。因此：

$$\boxed{ \min_{0<b<a<1}\mathcal E(a,b) =\frac32, \qquad \mathcal E(a,b)=\frac32 \Longleftrightarrow (a,b)=\left(\frac12,\frac14\right). }$$

这只是当前五项解析 upper envelope 的指数优化定理。它不表示真实成本具有相同下界，也不表示所有全局最优整数 gaps 必须落在该尺度窗口。

## 5. 与第 39、43 篇的准确依赖关系

本篇的显式构造使用

$$h_n=m_ng_n+1.$$

因此，单就“存在一个 `O(n^(3/2))` 三趟构造族”而言，第 39 篇的 `h=mg+1` 子族 residual 定理已经足够。第 43 篇提供的更强结论是：同一个 comparison envelope 对**任意**满足

$$h=\Theta(n^{1/2}), \qquad g=\Theta(n^{1/4}), \qquad \gcd(h,g)=1$$

的 gap family 一致成立，不再要求 `h congruent ±1 (mod g)`。

所以准确的 provenance 是：

- Janson–Knuth 指出了若 residual 改进成立便可达到的新尺度；
- 第 39 篇已经使一个显式 `+1` 构造族无条件成立；
- 第 43 篇消除 residue 限制；
- 本篇把这些结果正式转移到标准 insertion comparisons，并完成 upper-envelope 指数唯一性证明。

## 6. 结论边界

已经证明的是构造上界

$$\min_{1<g<h<n}C_\mathrm{cmp}(n;h,g) =O(n^{3/2}).$$

不能推出：

- 三趟最小平均 comparisons 是 `Theta(n^(3/2))`；
- 全局最优 gaps 必须满足 `h=Theta(sqrt(n))`、`g=Theta(n^(1/4))`；
- 存在三趟连续最优常数或 argmin consistency；
- 相邻整数候选可以由当前 asymptotic evaluator 可靠排序；
- residual 的 `O(g^3h^(3/2))` 在该尺度上是低阶项。

已知一般三趟平均下界仍只有

$$\Omega(n^{4/3}),$$

与本篇上界之间仍有指数缺口。并且在本篇尺度上，

$$g^3h^{3/2}=\Theta(n^{3/2}),$$

所以 residual 与其他主要项同阶，当前结果不能确定连续最优常数。

本篇完成时的下一瓶颈是研究

$$\frac{M_3(n;h,g)-\psi(h,g)n}{n^{3/2}}$$

在

$$h\sim c\sqrt n, \qquad g\sim d n^{1/4}$$

窗口中是否有极限、显式第二主项，或至少能否一致改进为 `o(n^(3/2))`。

**后续状态：**第 45 篇已经证明该窗口中的 `M3/n^(3/2)` 存在显式 heat-kernel 极限，且 residual 的归一化极限严格为负，因此不能一致改进为 `o(n^(3/2))`。下一项变为推导 `M2/n^(3/2)` 的临界常数。
