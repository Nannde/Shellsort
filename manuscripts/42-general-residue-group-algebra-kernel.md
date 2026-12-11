# 一般 residue 的群代数核与普适一阶抵消

第 39、41 篇分别在

$$h\equiv 1\pmod g, \qquad h\equiv-1\pmod g$$

上证明第三趟 residual 的平方根改进。看起来，这两个 residue 的特殊性可能来自它们保持循环区间。然而，对 list pairs 的全部 active anchors 求和以后，kernel 具有一个更强的普适对称。本篇证明：**均匀参考 residue 下的一阶 mean-shift response 对每个互质 residue 都严格消失。**

这消除了“一般 residue 可能产生非零一阶算术第二主项”的候选机制，但尚未把第 39、41 篇的完整 residual 界推广到所有互质 `(h,g)`；一般 residue 的二阶不均匀度和 reference/nonreference 交叉项仍需统一控制。

## 1. 一般 residue geometry

固定

$$h=mg+r, \qquad 1\le r<g, \qquad \gcd(r,g)=1.$$

条件于 `X_l=t` 后，第 `k` 条 `h`-chain 的最终 list residue 为

$$J_{k,l}(t) =(k+rB_{k,l}(t))\bmod g.$$

取两个数值上满足 `j<j'` 的最终 lists。令 `d` 是从 `j` 沿步长 `r` 到 `j'` 的唯一距离：

$$j+rd\equiv j'\pmod g, \qquad 1\le d<g.$$

写

$$t_d=[rd]_g\in\{1,\ldots,g-1\}.$$

若 anchor list 为 `a=j`，则 endpoint 是 `[a+t_d]_g`。数值条件 `j<j'` 等价于没有发生自然顺序下的回绕，因而 active anchors 精确为

$$\boxed{ \mathcal A_{r,d} =\{0,1,\ldots,g-t_d-1\}. }$$

从 anchor 出发经过的 step interval 为

$$\boxed{ H^{(r)}_{a,d} =\{a+r,a+2r,\ldots,a+dr\}\pmod g. }$$

这两个集合分别记录数值顺序和 `r`-step 循环顺序；一般 `r` 下不能把它们混为同一个循环区间。

## 2. 普适的二项反射

令

$$M=h-1, \qquad c_{r,d}=\left\lfloor\frac{hd}{g}\right\rfloor,$$

$$D_{r,d} =\mathbb E\left| \mathrm{Binomial}\left(M,\frac dg\right)-c_{r,d} \right|,$$

以及

$$\theta_{r,d} =\mathbb E\Delta|\cdot-c_{r,d}| \left( \mathrm{Binomial}\left(M-1,\frac dg\right) \right).$$

因为 `gcd(h,g)=1`，对 `1<=d<g` 有 `g` 不整除 `hd`，所以

$$\boxed{ c_{r,g-d}=M-c_{r,d}. }$$

若 `Y~Binomial(M,d/g)`，则

$$M-Y \sim \mathrm{Binomial}\left(M,1-\frac dg\right).$$

互补变换给出

$$|M-Y-(M-c_{r,d})|=|Y-c_{r,d}|,$$

从而

$$\boxed{ D_{r,g-d}=D_{r,d}. }$$

对 `theta` 使用 `M-1-Y`，并注意

$$M-1-Y\ge M-c_{r,d} \quad\Longleftrightarrow\quad Y<c_{r,d},$$

便得到

$$\boxed{ \theta_{r,g-d}=-\theta_{r,d}. }$$

所以反射关系不依赖 `r=±1`；所有 residue dependence 都在 interval kernel 中。

## 3. Group-algebra kernel

令 `e_x` 是群代数 `C[Z_g]` 的标准基，并定义

$$a_{r,d} =\sum_{a=0}^{g-t_d-1}e_a, \qquad p_{r,d} =\sum_{u=1}^{d}e_{ru}.$$

对 active anchors 和 step interval 求和后的 coefficient vector 是循环卷积

$$\boxed{ k_{r,d}=a_{r,d}p_{r,d}\in\mathbb Z[\mathbb Z_g]. }$$

取

$$\omega=e^{2\pi i/g}$$

并按

$$\widehat v(\nu)=\sum_{x\in\mathbb Z_g}v_x\omega^{-\nu x}$$

定义 Fourier character。则

$$\boxed{ K_{r,d}(\nu) =\widehat k_{r,d}(\nu) = \left( \sum_{a=0}^{g-t_d-1}\omega^{-\nu a} \right) \left( \sum_{u=1}^{d}\omega^{-\nu ru} \right). }$$

这就是一般 residue kernel 的有限 roots-of-unity 闭式。

## 4. Kernel reflection theorem

### 定理

对任意 `gcd(r,g)=1`、`1<=d<g`，有群代数恒等式

$$\boxed{ k_{r,d}-k_{r,g-d} =(d-t_d)\mathbf 1_{\mathbb Z_g}, \qquad t_d=[rd]_g, }$$

其中

$$\mathbf 1_{\mathbb Z_g}=\sum_{x=0}^{g-1}e_x.$$

等价地，对每个非零 character，

$$\boxed{ K_{r,g-d}(\nu)=K_{r,d}(\nu), \qquad 1\le\nu<g. }$$

### 证明

固定非零频率并写

$$z=\omega^{-\nu}, \qquad y=z^r.$$

由 `gcd(r,g)=1`，`y` 也不是 `1`。又因

$$rd\equiv t_d\pmod g,$$

有

$$y^d=z^{t_d}.$$

因此

$$K_{r,d}(\nu) = \frac{1-z^{-t_d}}{1-z} \frac{z^r(1-z^{t_d})}{1-z^r}.$$

互补距离 `g-d` 的 endpoint shift 是 `g-t_d`，而

$$\sum_{u=1}^{g-d}y^u =-\sum_{v=0}^{d-1}y^{-v}.$$

所以

$$\begin{aligned} K_{r,g-d}(\nu) &= \frac{1-z^{t_d}}{1-z} \left( -\frac{1-z^{-t_d}}{1-z^{-r}} \right)\\ &= \frac{1-z^{-t_d}}{1-z} \frac{z^r(1-z^{t_d})}{1-z^r}\\ &=K_{r,d}(\nu). \end{aligned}$$

故差向量的全部非零 Fourier characters 都为零，它必为常向量。两边 coefficient 总和之差是

$$d(g-t_d)-(g-d)t_d =g(d-t_d),$$

所以该常数正是 `d-t_d`。

## 5. 完整一阶缺陷严格为零

定义

$$\Gamma_r(\nu) =\sum_{d=1}^{g-1} \theta_{r,d}K_{r,d}(\nu).$$

利用第 2 节的 `theta` 反对称，

$$\Gamma_r(\nu) =\frac12 \sum_{d=1}^{g-1} \theta_{r,d} \left( K_{r,d}(\nu)-K_{r,g-d}(\nu) \right).$$

第 4 节遂给出：

$$\boxed{ \Gamma_r(\nu)=0 \qquad (1\le\nu<g) }$$

对每个互质 residue `r` 都成立。

因此原先候选分类

$$\Gamma_r\equiv0 \quad\Longleftrightarrow\quad r\equiv\pm1\pmod g$$

是错误的。`r=±1` 的确是唯一显然保持自然循环区间几何的乘法 residues，但 `Gamma` 使用的是**对全部 active anchors 求和后的群代数卷积**；这个求和恢复了所有互质 `r` 的反射对称。

## 6. 定量 defect

若只看 coefficient vectors，则每一对距离仍可有非零常数缺陷：

$$k_{r,d}-k_{r,g-d} =(d-t_d)\mathbf1_{\mathbb Z_g}.$$

它完全位于 trivial representation。其非零频谱能量精确为

$$\boxed{ \sum_{\nu=1}^{g-1} |K_{r,d}(\nu)-K_{r,g-d}(\nu)|^2 =0. }$$

同理，完整一阶缺陷满足最强可能的定量估计

$$\boxed{ \sum_{\nu=1}^{g-1}|\Gamma_r(\nu)|^2=0. }$$

零频常数已经包含在 uniform-residue baseline `psi(h,g)` 中，不会产生第三趟 residual 的非零 Fourier response。因此这里既不需要 discrepancy、Dedekind sum 或 continued-fraction 上界，也不需要增加算术第二主项 `Phi_r`。

这不表示一般 residue 没有算术效应。它只严格排除了如下机制：

> deterministic centering 的一阶 mean-shift 与 uniform anchor 配对后，产生一个 residue-dependent 非零 Fourier 主项。

一般 `r` 的算术依赖仍可出现在：

- reference residue 的非均匀项；
- `epsilon*beta` 二阶交叉项；
- Poisson-binomial heterogeneity；
- unequal chain capacities 的 aggregate discrepancy；
- 更高阶 Fourier/ANOVA 响应。

## 7. 精确 oracle

新增

`tools/shell_sort_general_residue_kernel.py`。

它完全在 `Q[Z_g]` 中计算，不使用浮点 roots of unity，并精确核验：

- `c_(r,d)+c_(r,g-d)=h-1`；
- `D_(r,g-d)=D_(r,d)`；
- `theta_(r,g-d)=-theta_(r,d)`；
- `k_(r,d)-k_(r,g-d)=(d-[rd]_g)1`；
- `Gamma_r` 的全部非零 Fourier energy 为零。

诊断范围

$$2\le g\le18, \qquad 1\le m\le4$$

覆盖 404 个 `(m,g,r)` 参数组和 1,141 个 `(g,r,d)` kernel pairs，无失败。有限核验只是实现检查；第 2–5 节的证明适用于全部参数。

复现：

```powershell
python -B tools\shell_sort_general_residue_kernel.py `
    --diagnostic-through-g 18 `
    --diagnostic-through-m 4
```

## 8. 结论边界与下一步

本篇已经证明：

$$\boxed{ \text{uniform-anchor mean-shift 的一阶 Fourier defect} =0 }$$

对所有互质 `(h,g)` 成立。

本篇自身没有证明：

- 一般互质 `(h,g)` 的完整 `O(g^3h^(3/2))` residual 界；
- residual 非正；
- 二阶项不含算术主项；
- Janson–Knuth §10 的一般改进猜想已经解决。

后续第 43 篇已把第 36–39 篇剩余的二阶估计改写为一般 `r` 的 permutation-interval 形式，并证明 `n>=4h` 下的一般互质 residual 界。`Gamma_r` 不再需要 defect 估计：它已被本篇证明为恒等于零。
