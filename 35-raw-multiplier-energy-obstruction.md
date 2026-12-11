# 原始 multiplier level energy 的指数障碍

本篇检验第 34 篇留下的 level-wise multiplier 路线。定义

$$M_l(\nu) =\sum_{s=0}^{N} \prod_{k=0}^{h-1} q_{\nu_k}(s/N)^{c_{k,l}},$$

$$B_r(l) =\sum_{|\mathrm{supp}\nu|=r} |M_l(\nu)|^2.$$

结论是：collision-kernel factorization 完全正确，但希望证明的

$$\sum_r\frac{B_r(l)}r=O(g^4h^2)$$

对原始 `M_l` 一般为假；端点 rank 产生了指数级全频谱能量。

## 1. 精确 collision-kernel factorization

对 ranks `s,t` 和容量 `c` 定义

$$H_c(s,t) =\sum_{a=1}^{g-1} q_a(s/N)^c \overline{q_a(t/N)^c}.$$

若

$$X\sim\mathrm{Binomial}(c,s/N), \qquad Y\sim\mathrm{Binomial}(c,t/N)$$

相互独立，则有限群 Fourier inversion 给出

$$\boxed{ H_c(s,t) =g\Pr(X\equiv Y\pmod g)-1. }$$

展开 `|M_l(nu)|^2` 并按 frequency support 选择坐标，得到

$$\boxed{ B_r(l) =\sum_{s,t=0}^{N} e_r\left( H_{c_{0,l}}(s,t), \ldots, H_{c_{h-1,l}}(s,t) \right). }$$

等价生成函数为

$$\boxed{ \sum_{r=0}^{h}z^rB_r(l) =\sum_{s,t=0}^{N} \prod_{k=0}^{h-1} \left(1+zH_{c_{k,l}}(s,t)\right). }$$

并且

$$\sum_{r=1}^{h}\frac{B_r(l)}r = \sum_{s,t} \int_0^1 \frac{ \prod_k(1+zH_{c_{k,l}}(s,t))-1 }{z} \,dz.$$

这些都是有限精确恒等式，但不能据此得到所期待的多项式上界。

## 2. Parseval 给出的指数下界

对每个 rank `s`，令 `mu_(l,s)` 是独立 binomial counter 向量模 `g` 后在 `Z_g^h` 上的概率分布，并令

$$\mu_l(a) =\sum_{s=0}^{N}\mu_{l,s}(a).$$

`M_l(nu)` 正是这个非归一化正测度的 Fourier transform。因此 Parseval 给出

$$\sum_{\nu\in\mathbb Z_g^h} |M_l(\nu)|^2 =g^h \sum_{a\in\mathbb Z_g^h} \mu_l(a)^2.$$

当 `s=0` 时，全部 binomial counters 确定等于零，所以

$$\mu_l(0)\ge1.$$

因此

$$\sum_{\nu}|M_l(\nu)|^2\ge g^h.$$

零 mode 满足

$$M_l(0)=N+1=n,$$

也就是 `B_0(l)=n^2`。所以

$$\boxed{ \sum_{r=1}^{h}B_r(l) \ge g^h-n^2. }$$

再由 `1/r>=1/h` 得到

$$\boxed{ \sum_{r=1}^{h}\frac{B_r(l)}r \ge \frac{g^h-n^2}{h}. }$$

当 `g^h` 超过 `n^2` 后，这已经是指数级下界。在

$$h\asymp n^{7/15}, \qquad g\asymp n^{1/5}$$

的候选尺度上，`g^h` 远大于任何 `g^4h^2`。因此：

$$\boxed{ \sum_r\frac{B_r(l)}r=O(g^4h^2) \quad\text{对原始 multiplier 不成立。} }$$

这不是证明技术不足，而是目标量本身选得过大。

## 3. 为什么原始 Cauchy–Schwarz 丢失结构

端点 `s=0` 在 residue 空间中是一个点质量。点质量的 Fourier transform 在全部 `g^h` 个 modes 上都有单位模，因此拥有指数级 Fourier `L2` 能量。

但它与 `f_l` 的真实配对并不大。Fourier inversion 把端点贡献直接还原为某个确定 residue tuple 上的

$$f_l(a),$$

其大小至多为 `O(gh)`。指数损失完全由把点值 evaluation 放进无权 Cauchy–Schwarz 产生。

同理，`s=N` 也是确定性 counter vector。它也应当在物理空间精确配对，而不是进入原始 `B_r`。

## 4. 修正后的 Fourier 任务

指数下界说明完整联合 residue law 的无权 `L2` 距离过强，和实际 observable 不匹配。正确下一步不是任意减去 endpoints 后继续测量联合 `L2`，而是先与 `F_l` 收缩。

条件于参考 residue `a` 后，`F_l` 是若干 interval counts

$$Z_{a,b} =\sum_{k\ne r_l} \mathbf1\{a<J_{k,l}\le b\}$$

的绝对偏差之和。在 independent model 中，每个 `Z_(a,b)` 只是一维 Poisson-binomial 随机变量。因此应直接估计标量

$$D_{l,s}=I_{l,s}-\psi(h,g),$$

而不是 residue cube 上的全分布距离。

仅删除两个端点不够。更一般地，只保留 ranks

$$b\le s\le N-b$$

并记对应 multiplier 为 `M_l^(b)`。在第一个保留 rank `s=b` 上，全部 independent binomial counters 同时为零的概率是

$$\left(1-\frac bN\right)^{\sum_kc_{k,l}} =\left(1-\frac bN\right)^N.$$

因此同一个 Parseval 论证给出

$$\sum_{\nu}|M_l^{(b)}(\nu)|^2 \ge g^h\left(1-\frac bN\right)^{2N}.$$

若 `b=o(N)`，右侧的指数主项约为

$$\exp(h\log g-2b).$$

所以要把未经加权的 multiplier energy 降到多项式量级，至少必须有

$$\boxed{b=\Omega(h\log g),}$$

或者改用带符号的 rank summation by parts，使点质量在进入 Fourier `L2` 范数前就被消去。`Theta(hg^2)` 是否是最终充分宽度仍需进一步分析，但有限个端点 ranks 肯定不够。

rank summation by parts 仍可作为 interval-count 的 rank-local 衰减失败后的第二路线，但不再先构造任意 endpoint-subtracted multiplier。第 36 篇沿这条修正路线建立精确 interval-count 后端和均值偏差的 character cancellation。

## 5. 精确核验

新增 `tools/shell_sort_hmg1_multiplier_energy.py`。它同时：

- 直接枚举 Fourier tuples 计算 `B_r`；
- 用 collision kernels 和 elementary-symmetric DP 计算同一 `B_r`；
- 输出 Parseval 指数下界。

代表实例：

| `(n,h,g)` | `sum_(r>=1) B_r` | `sum B_r/r` | factorization 最大误差 |
| --- | ---: | ---: | ---: |
| `(5,4,3)` | `314.2666015625` | `154.6083170573` | `1.43e-14` |
| `(8,5,2)` | `121.2613717446` | `61.7912075844` | `1.43e-14` |

## 6. 复现

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'

python tools\shell_sort_hmg1_multiplier_energy.py `
    --n 5 --h 4 --g 3 --position 0 --mode-budget 1000
```
