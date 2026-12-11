# 固定 gcd 临界最优性的 FLINT/Arb 严格证书

第 49 篇解析排除了全部固定 `gamma>=4`；第 50 篇把剩余的 `gamma=2,3` 化为一维 functional，但当时的比较仍是普通浮点数值定位。本篇使用 FLINT/Arb 的 outward-rounded balls，把最后两项升级为全局严格不等式：

$$\boxed{ \mathcal G_1\!\left(\frac{189}{400}\right)<0.61, }$$

$$\boxed{ \inf_{\lambda>0}\mathcal G_2(\lambda)>0.63, \qquad \inf_{\lambda>0}\mathcal G_3(\lambda)>0.66. }$$

证明不使用驻点唯一性，也不认证第 47、50 篇给出的十位小数最优点；它只认证足以严格分离三种 gcd 情形的粗界。

## 1. 待认证的 functional

沿用第 47、50 篇的记号：

$$\mathcal G_\gamma(\lambda) =\frac1{\sqrt\gamma} \left[ A(\lambda) +\frac{\mathfrak F(\lambda)}{\sqrt\lambda} +\frac{\gamma-1}{2}\mathcal B_0(\lambda) \right],$$

其中

$$A(\lambda) =\frac{(\pi\lambda)^{1/4}}{2\sqrt2},$$

$$\mathfrak F(\lambda) =\int_0^1\int_0^1 (1-y) \sqrt{\frac2\pi v_{\lambda t(1-t)}(y)} \,dy\,dt,$$

以及

$$\mathcal B_0(\lambda) =\frac2{\sqrt\pi} \int_0^1 \sqrt{ x(1-x) +\frac1\lambda w_{\lambda x(1-x)} }\,dx.$$

variance kernels 的两个正项表示是

$$v_s(y) =2\sum_{\nu=1}^{\infty} \left( \frac{\sin(\pi\nu y)}{\pi\nu} \right)^2 \left(1-e^{-4\pi^2s\nu^2}\right),$$

$$w_s =\frac1{2\pi^2} \sum_{\nu=1}^{\infty} \frac{1-e^{-4\pi^2s\nu^2}}{\nu^2}.$$

同时，`v` 的 subtractive 表示为

$$v_s(y) =y(1-y) -2\sum_{\nu=1}^{\infty} \left( \frac{\sin(\pi\nu y)}{\pi\nu} \right)^2 e^{-4\pi^2s\nu^2}.$$

## 2. Fourier 截断的逐点严格夹逼

令 `K>=1`。从 subtractive 表示直接得到上界

$$v_s(y) \le y(1-y) -2\sum_{\nu=1}^{K} \left( \frac{\sin(\pi\nu y)}{\pi\nu} \right)^2 e^{-4\pi^2s\nu^2}.$$

对被省略的尾部，使用 `sin^2<=1`、`nu>=K+1` 和

$$\sum_{\nu>K}\frac1{\nu^2}\le\frac1K$$

得到

$$0\le T_K(s,y) \le \frac2{\pi^2K} e^{-4\pi^2s(K+1)^2}.$$

所以

$$\boxed{ y(1-y)-S_K(s,y) -\frac2{\pi^2K}e^{-4\pi^2s(K+1)^2} \le v_s(y) \le y(1-y)-S_K(s,y), }$$

其中 `S_K` 是前 `K` 个 subtractive Fourier 项之和。负的下端点统一截成零，仍是合法下界。

对 `w`，正项截断立即给出

$$\boxed{ w_{s,K} :=\frac1{2\pi^2} \sum_{\nu=1}^{K} \frac{1-e^{-4\pi^2s\nu^2}}{\nu^2} \le w_s. }$$

本篇的下界只需要这个方向，因而不需要对 `w` 的尾部作数值近似。

## 3. 认证区间求积

由 `t->1-t`、`y->1-y` 的对称性，

$$\mathfrak F(\lambda) =2\sqrt{\frac2\pi} \int_0^{1/2}\int_0^{1/2} \sqrt{v_{\lambda t(1-t)}(y)} \,dy\,dt.$$

同样，

$$\mathcal B_0(\lambda) =\frac4{\sqrt\pi} \int_0^{1/2} \sqrt{ x(1-x)+\lambda^{-1}w_{\lambda x(1-x)} }\,dx.$$

工具把每个半区间均匀分割，并把每个 cell 作为一个 Arb ball 输入整个 integrand：

- 对 `mathfrak F` 下界，使用第 2 节的 `v` 下界和每个 rectangle 上的 interval infimum；
- 对 `mathfrak F` 上界，省略正的 Fourier 尾部，并使用每个 rectangle 上的 interval supremum；
- 对 `mathcal B_0` 下界，使用正项截断 `w_(s,K)` 和每个 interval 上的 infimum；
- 所有 `pi`、指数、正弦、平方根和四次根均由 Arb outward rounding 包围；
- 所有 cell endpoints、`lambda` endpoints 和比较阈值均为 FLINT `fmpq` 精确有理数。

因此这里的 Riemann sums 本身就是区间上下和，不依赖 Gauss--Legendre 分辨率稳定性，也不把普通 double 当作误差估计。

## 4. 两端的解析排除

### 4.1 小 `lambda`

对固定 `(t,y)`，正项表示说明

$$\lambda\longmapsto v_{\lambda t(1-t)}(y)$$

是从零出发的非负凹函数，因为每一项 `1-exp(-a*lambda)` 都具有这个性质。因此对 `0<lambda<=lambda_0`，

$$v_{\lambda t(1-t)}(y) \ge \frac\lambda{\lambda_0} v_{\lambda_0t(1-t)}(y),$$

从而

$$\boxed{ \frac{\mathfrak F(\lambda)}{\sqrt\lambda} \ge \frac{\mathfrak F(\lambda_0)}{\sqrt{\lambda_0}}. }$$

此外 `w>=0` 给出 Hunt--Knuth baseline

$$\mathcal B_0(\lambda) \ge \frac2{\sqrt\pi} \int_0^1\sqrt{x(1-x)}\,dx =\frac{\sqrt\pi}{4}.$$

取

$$\lambda_0=\frac1{1000},$$

Arb 认证得到：

$$0<\lambda\le\frac1{1000} \Longrightarrow \mathcal G_2(\lambda)>0.9784, \qquad \mathcal G_3(\lambda)>0.9267.$$

### 4.2 大 `lambda`

所有 integral 项非负，所以

$$\mathcal G_\gamma(\lambda) \ge\frac{A(\lambda)}{\sqrt\gamma}.$$

`A` 单调递增；在 `lambda=40` 处，Arb 给出

$$\frac{A(40)}{\sqrt2}>0.8370, \qquad \frac{A(40)}{\sqrt3}>0.6834.$$

故 `[40,infinity)` 同时被排除。

## 5. 紧区间上的分支定界

还需覆盖

$$J_0=\left[\frac1{1000},40\right].$$

`A(lambda)` 和 `mathfrak F(lambda)` 单调递增。另一方面，

$$\lambda\longmapsto \frac{1-e^{-a\lambda}}\lambda$$

对每个 `a>=0` 单调递减；这可由 `e^z>=1+z` 直接验证。因此 `mathcal B_0(lambda)` 单调递减。

于是对每个有理区间 `J=[L,U]`，

$$\boxed{ \inf_{\lambda\in J}\mathcal G_\gamma(\lambda) \ge \frac1{\sqrt\gamma} \left[ A(L) +\frac{\underline{\mathfrak F}(L)}{\sqrt U} +\frac{\gamma-1}{2} \underline{\mathcal B}_0(U) \right]. }$$

这一步避免了对一个宽 `lambda` ball 直接计算所产生的 dependency inflation。工具先按 dyadic ranges 分块；若某块尚不能越过目标阈值，就按有理中点二分。最终结果是：

- 认证区间数：`45`；
- 未认证区间数：`0`；
- `gamma=2` 的最弱 branch lower ball 位于 `[116/125,24/25]`，其值严格大于 `0.6302167`；
- `gamma=3` 的最弱 branch lower ball 位于 `[256/125,64/25]`，其值严格大于 `0.6612483`。

结合第 4 节的两个端点，得到全局严格结论

$$\boxed{ \inf_{\lambda>0}\mathcal G_2(\lambda)>0.63, \qquad \inf_{\lambda>0}\mathcal G_3(\lambda)>0.66. }$$

## 6. 互质构造的认证上界

只需在一个固定有理点计算上界。取

$$\lambda_1=\frac{189}{400}.$$

使用 `256*256` 个 half-square interval rectangles 和 `24` 个 subtractive Fourier 项，Arb 输出

$$\overline{\mathfrak F}(\lambda_1) <0.150758511,$$

进而

$$\boxed{ \mathcal G_1\!\left(\frac{189}{400}\right) <0.609571376 <0.61. }$$

所以

$$\inf_{\lambda>0}\mathcal G_1(\lambda)<0.61.$$

与第 5 节合并即得严格分离：

$$\inf\mathcal G_1 <0.61 <0.63 <\inf\mathcal G_2,$$

$$\inf\mathcal G_1 <0.61 <0.66 <\inf\mathcal G_3.$$

## 7. 全部 gcd 类型的临界最优性

第 49 篇已经用解析不等式证明

$$\gamma\ge4 \Longrightarrow \inf\mathcal G_\gamma >\inf\mathcal G_1.$$

本篇严格排除了仅剩的 `gamma=2,3`。因此：

$$\boxed{ \text{在每个固定 gcd 的临界 family 中，非互质情形都严格劣于互质情形。} }$$

第 49 篇还证明，有界的 `n^(-3/2)` 临界成本迫使 `gamma_n=gcd(H_n,G_n)=O(1)`。若一个 gcd 变化的临界 family 能达到不高于互质最优值的 `liminf`，则可在实现该 `liminf` 的子列上再取固定 `gamma` 子列；上面的逐固定 `gamma` 严格分离给出矛盾。因此最终得到

$$\boxed{ \inf_{\substack{\text{全部临界 gap families}\\ \gcd(H,G)\ge1}} \liminf_{n\to\infty} \frac{C_\mathrm{cmp}(n;H,G)}{n^{3/2}} = \inf_{\lambda>0}\mathcal G_1(\lambda). }$$

即：

$$\boxed{ \text{在全部 gcd 类型的临界窗口中，互质 families 严格最优。} }$$

这里“严格”指每个固定 `gamma>=2` 的最优临界常数严格较大；不声称所有达到互质最优值的 residue families 已经完成等号分类。

## 8. 机器证书与复现

工具位置：`tools/shell_sort_fixed_gcd_certificate.py`。

依赖：

```powershell
python -m pip install python-flint==0.9.0
```

复现：

```powershell
python -B tools\shell_sort_fixed_gcd_certificate.py
```

正式运行参数为：

- Arb precision：`96` bits；
- lower half-axis cells：`128`；
- upper half-axis cells：`256`；
- lower heat Fourier terms：`80`；
- lower cross Fourier terms：`80`；
- upper heat Fourier terms：`24`；
- maximum rational bisection depth：`12`。

正式输出中，令 `U_1` 为互质测试点的认证上和，令 `L_2,L_3` 为紧区间覆盖中最弱的认证下和。关键 balls 为：

$$U_1\in [0.6095713757206637673206404944 \mathbin{+/-}3.61\cdot10^{-29}],$$

$$L_2\in [0.6302167091121041804075846723 \mathbin{+/-}1.16\cdot10^{-29}],$$

$$L_3\in [0.6612483551996069826909802491 \mathbin{+/-}4\cdot10^{-33}].$$

这里 `G_1(189/400)<=U_1`，而每个 compact branch 上的 `G_2,G_3` 分别不小于相应下和；三个 balls 的整个区间分别位于 `(-infinity,0.61)`、`(0.63,infinity)`、`(0.66,infinity)`。每个结论比较均由 Arb 直接对精确 `fmpq` 阈值执行；如果任一比较不能被 ball arithmetic 判定，工具以非零状态退出。

另以 `128` bits 重跑同一网格和分支树，仍得到相同的 `45` 个通过区间、零失败区间和相同的两个最弱分支；三个目标比较全部保持严格成立。这个复核不参与 96-bit 证书的逻辑，只用于检查实现的精度稳定性。

## 9. 结论边界

本篇已经严格证明：

- `inf G_1<0.61`；
- `inf G_2>0.63`；
- `inf G_3>0.66`；
- 结合第 49 篇，互质 families 在全部 gcd 类型的临界窗口中严格最优。

本篇没有证明：

- `lambda_*` 的解析唯一性；
- 第 47、50 篇十位小数中心值的逐位认证；
- 临界窗口之外的 localization；
- 所有整数 gaps 的全局 argmin consistency；
- 全局 matching `Omega(n^(3/2))` 下界。

因此下一主线才是证明

$$C_\mathrm{cmp}(n;H,G)=O(n^{3/2}) \Longrightarrow H=\Theta(\sqrt n), \qquad G=\Theta(n^{1/4}),$$

并建立相应的全局下界。

**后续状态：**第 52–54 篇已完成互质 all-scale lower envelopes 与全局 localization；第 55 篇再用 uniform common-factor baseline 排除增长 gcd，并把本篇的临界严格证书用于证明全部整数 exact minimizers 最终互质及全局主常数极限。第 56 篇另以 FLINT/Arb 导数与曲率证书证明 `G_1` 的全局极小点唯一；本篇没有认证的十位小数中心仍未被改写成窄 interval certificate。
