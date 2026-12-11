# 固定 gcd 的三趟临界分解与 cross-class functional

第 48 篇处理了全部互质临界 families。本篇固定

$$\gamma=\gcd(H,G)\ge2, \qquad H=\gamma h, \qquad G=\gamma g, \qquad \gcd(h,g)=1,$$

并设

$$\frac H{\sqrt n}\to C>0, \qquad \frac G{n^{1/4}}\to D>0.$$

主要结论是：第三趟可精确拆成已知的 reduced within-class heat 项和新的 cross-class 项；cross 项有 sharp 的 Hunt--Knuth 下界及由 within inversions 控制的统一上界。仅凭这些界已经能够严格排除所有 `gamma>=4` 击败互质临界最优常数，故完整的新两副本极限只需继续研究 `gamma=2,3`。

## 1. 按模 `gamma` 的精确状态分解

令

$$Y=XF_HF_G$$

是前两趟后的排列。由于 `H`、`G` 都是 `gamma` 的倍数，这两趟从不交换不同位置 residue classes 中的元素。定义

$$P_a=\{i:0\le i<n,\;i\equiv a\pmod\gamma\}, \qquad 0\le a<\gamma.$$

第三趟成功 moves 等于 `inv(Y)`。逐输入精确拆分为

$$\boxed{ \mathrm{inv}(Y) =I_\mathrm{within}(Y)+I_\mathrm{cross}(Y), }$$

其中

$$I_\mathrm{within}(Y) =\sum_{\substack{i<j\\ i\equiv j\pmod\gamma}} \mathbf1\{Y_i>Y_j\},$$

$$I_\mathrm{cross}(Y) =\sum_{\substack{i<j\\ i\not\equiv j\pmod\gamma}} \mathbf1\{Y_i>Y_j\}.$$

取期望后记为

$$\boxed{ M_3^{(\gamma)} =M_\mathrm{within}^{(\gamma)} +M_\mathrm{cross}^{(\gamma)}. }$$

## 2. Within-class 项的精确归约

第 `a` 个 residue class 的长度为

$$N_a=|P_a|\in \left\{ \left\lfloor\frac n\gamma\right\rfloor, \left\lceil\frac n\gamma\right\rceil \right\}.$$

把位置 `a+gamma*j` 压缩为 `j`。原 gap `H=gamma*h`、`G=gamma*g` 在该类内精确变成 reduced gaps `(h,g)`。均匀随机排列在各类内的相对次序是独立均匀排列；各类获得的值集合则构成均匀随机划分。因此有有限恒等式

$$\boxed{ M_\mathrm{within}^{(\gamma)}(n;H,G) =\sum_{a=0}^{\gamma-1}M_3(N_a;h,g). }$$

写

$$N=\frac n\gamma+O(1).$$

相对于 reduced input length `N`，临界参数是

$$\boxed{ c_\gamma =\frac h{\sqrt N} \longrightarrow \frac C{\sqrt\gamma}, }$$

$$\boxed{ d_\gamma =\frac g{N^{1/4}} \longrightarrow \frac D{\gamma^{3/4}}. }$$

第 48 篇适用于 reduced coprime pair `(h,g)`，故

$$\boxed{ \frac{M_\mathrm{within}^{(\gamma)}}{n^{3/2}} \longrightarrow W_\gamma(C,D) := \frac1{\sqrt\gamma} \mathcal M_3\!\left( \frac C{\sqrt\gamma}, \frac D{\gamma^{3/4}} \right). }$$

这部分不需要新的 heat-kernel 极限。

## 3. 完全类内排序的 common-factor baseline

令 `S_gamma(Y)` 表示分别把每个 `P_a` 中的元素升序排列，同时保持各 residue class 的物理位置不变。定义

$$B_\gamma(n) =\mathbb E I_\mathrm{cross}(S_\gamma(Y)).$$

`S_gamma(Y)` 只依赖每个类获得的值集合，而不依赖前两趟在类内留下的排列。对任意两个不同 classes `a,b`，它们的值集合是均匀随机二分；在全局值顺序中得到一条均匀 binary label word，而物理位置中的两类 labels 交替出现。Hunt--Knuth 两有序链公式给出

$$\mathbb E I_{a,b}(S_\gamma(Y)) =\frac{\sqrt\pi}{4}N^{3/2}+O(N),$$

其中 `N=n/gamma+O(1)`，长度相差至多一不改变主常数。对全部 `binom(gamma,2)` 个 class pairs 求和，固定 `gamma` 时得到

$$\boxed{ \frac{B_\gamma(n)}{n^{3/2}} \longrightarrow b_\gamma := \frac{\sqrt\pi}{8} \frac{\gamma-1}{\sqrt\gamma}. }$$

这就是 common-factor contribution。它与 within heat 项同为 `n^(3/2)` 级，不能吸收到低阶误差。

## 4. Cross-class 的逐输入交换定理

### 定理

对任意互异键数组 `y`，都有

$$\boxed{ 0\le I_\mathrm{cross}(y)-I_\mathrm{cross}(S_\gamma y) \le 2(\gamma-1)I_\mathrm{within}(y). }$$

### 证明

在某个 residue class 内取一对相邻的压缩位置。它们在原数组中的物理距离为 `gamma`，中间恰有 `gamma-1` 个其他 classes 的位置。若这对值为 `x>z`，交换为升序 `z,x`。

对任一中间值 `u`，交换前后涉及它的两个 cross indicators 分别是

$$\mathbf1\{x>u\}+\mathbf1\{u>z\}$$

和

$$\mathbf1\{z>u\}+\mathbf1\{u>x\}.$$

两者之差在 `z<u<x` 时为 `2`，否则为 `0`。因此每次类内相邻逆序交换：

- 从不增加 cross inversions；
- 最多减少 `2(gamma-1)` 个 cross inversions。

把每个类用相邻交换排序所需的交换总数精确等于 `I_within(y)`，逐步求和即得定理。

### 期望推论

应用于 `Y=XF_HF_G`，有

$$\boxed{ B_\gamma(n) \le M_\mathrm{cross}^{(\gamma)} \le B_\gamma(n) +2(\gamma-1)M_\mathrm{within}^{(\gamma)}. }$$

因此 fixed `gamma,C,D` 下，`M_cross/n^(3/2)` 有界，必有收敛子列。每个 subsequential limit `X_gamma(C,D)` 都满足

$$\boxed{ b_\gamma \le \mathcal X_\gamma(C,D) \le b_\gamma+2(\gamma-1)W_\gamma(C,D). }$$

这已经严格建立 cross functional 的统一上下界，但尚未证明不取子列的极限存在。

## 5. 新的两副本局部 functional

上节说明完整 cross 极限所需的信息比单个 inversion 常数更多。设一个 reduced class 在前两趟后的输出 permutation 为 `sigma_N`：压缩位置 `i` 上放置该类内部 rank `sigma_N(i)`。定义尺度化 rank displacement

$$U_N(i) =\frac{\sigma_N(i)-i}{\sqrt N}.$$

两个不同 classes 给出独立副本 `U_N,V_N`。若在某个子列上存在足够强的局部极限

$$U_N(i)\Longrightarrow U_x, \qquad V_N(i)\Longrightarrow V_x, \qquad \frac iN\to x,$$

则均匀随机值划分的两链 order-statistic CLT 给出 Gaussian label fluctuation

$$\sqrt{2x(1-x)}Z, \qquad Z\sim N(0,1).$$

对物理 separation `z*sqrt(N)` 的正负两侧先求和，有恒等式

$$\begin{aligned} &\int_0^\infty \left[ \Phi\!\left(\frac{a-z}{\sigma}\right) +\Phi\!\left(\frac{-a-z}{\sigma}\right) \right]dz\\ &\qquad =\mathbb E|a+\sigma Z|. \end{aligned}$$

因此候选 pair functional 是

$$\boxed{ \mathcal B[U,V] =\int_0^1 \mathbb E\left| U_x-V_x+\sqrt{2x(1-x)}Z \right|dx. }$$

若这个局部极限成立，则

$$\boxed{ \mathcal X_\gamma(C,D) =\frac{\gamma-1}{2\sqrt\gamma} \mathcal B[U,V]. }$$

完全类内有序对应 `U=V=0`，此时

$$\mathcal B[0,0] =\int_0^1 2\sqrt{\frac{x(1-x)}\pi}\,dx =\frac{\sqrt\pi}{4},$$

恰好恢复 `b_gamma`。

这个公式目前是**在局部 displacement limit 假设下的候选表示**，不是本篇已经无条件证明的极限。第 45、48 篇计算了单副本 inversion functional，但尚未给出这里所需的两尺度 rank-displacement process convergence。

已有的 tightness 输入是 Spearman footrule 不等式

$$\sum_i|\sigma_N(i)-i| \le2\mathrm{inv}(\sigma_N).$$

结合第 48 篇的 `O(N^(3/2))` within 成本，它给出尺度化 displacement empirical measures 的一致一阶矩界。下一步仍需排除 `sqrt(N)` mesoscale oscillation，才能把 subsequential scalar bounds 升级为上述显式两副本极限。

## 6. 前两趟主项

第一趟使用实际 gap `H`，所以

$$\boxed{ \frac{M_1(n;H)}{n^{3/2}} \longrightarrow \frac1{4C}. }$$

第二趟的位置对公式只需删除同时位于同一 `H`-chain 的 pairs。其周期是

$$\mathrm{lcm}(H,G) =\frac{HG}{\gamma}.$$

固定 `gamma` 时，被删除的 pairs 至多

$$O\left( \frac{n^2}{\mathrm{lcm}(H,G)} \right) =O\left(\frac{\gamma n^2}{HG}\right) =O(n^{5/4}) =o(n^{3/2}).$$

第 46 篇的局部 order-statistic CLT 和 Riemann sum 因而仍给出

$$\boxed{ \frac{M_2(n;H,G)}{n^{3/2}} \longrightarrow \frac{\sqrt{\pi C}}{8D}. }$$

## 7. 固定 gcd 的临界 functional 与夹逼

固定三趟的标准 comparisons 与成功 moves 逐输入只差 `O(n)`，除以 `n^(3/2)` 后消失。因此以下 functional 同时适用于两种成本口径的临界主常数。

若 cross limit 存在，则固定 gcd functional 是

$$\boxed{ \mathcal C_{3,\gamma}(C,D) =\frac1{4C} +\frac{\sqrt{\pi C}}{8D} +W_\gamma(C,D) +\mathcal X_\gamma(C,D). }$$

在尚未证明极限存在时，同一公式描述每个 subsequential limit，其中 `X_gamma` 位于第 4 节区间。

令

$$c=\frac C{\sqrt\gamma}, \qquad d=\frac D{\gamma^{3/4}}.$$

前三个已知项恰好满足

$$\frac1{4C} +\frac{\sqrt{\pi C}}{8D} +W_\gamma(C,D) =\frac1{\sqrt\gamma}\mathcal C_3(c,d).$$

因此所有 subsequential total constants 统一满足下界

$$\boxed{ \underline{\mathcal C}_{3,\gamma}(C,D) =\frac1{\sqrt\gamma} \mathcal C_3\!\left( \frac C{\sqrt\gamma}, \frac D{\gamma^{3/4}} \right) +\frac{\sqrt\pi}{8} \frac{\gamma-1}{\sqrt\gamma}. }$$

对 `(C,D)` 优化后得到闭式 lower envelope：

$$\boxed{ L_\gamma^* :=\inf_{C,D>0} \underline{\mathcal C}_{3,\gamma}(C,D) =\frac{ \mathcal C_{3,1}^* +\frac{\sqrt\pi}{8}(\gamma-1) }{\sqrt\gamma}. }$$

这里 `C_(3,1)^*` 是第 47、48 篇的互质临界最优常数。

## 8. 只剩 `gamma=2,3` 可能竞争

记

$$b=\frac{\sqrt\pi}{8}.$$

首先有一个不依赖数值认证的严格排除。由 `v_s(y)<=y(1-y)`，在第 47 篇的一维 functional 中取 `lambda=1/2` 得到

$$\mathcal C_{3,1}^* \le \frac{(\pi/2)^{1/4}}{2\sqrt2}+b <3b,$$

其中最后一个不等式等价于 `2<pi`。把

$$L(x)=\frac{\mathcal C_{3,1}^*+b(x-1)}{\sqrt x}$$

视为实变量函数；`C_(3,1)^*<3b` 说明 `L'(x)>0` 对全部 `x>=2` 成立。又有

$$L_4^* =\frac{\mathcal C_{3,1}^*+3b}{2} >\mathcal C_{3,1}^*.$$

所以

$$\boxed{ \gamma\ge4 \quad\Longrightarrow\quad L_\gamma^*>\mathcal C_{3,1}^*. }$$

即使 cross-class functional 达到其理论最小 baseline，所有固定 `gamma>=4` 也不可能击败互质临界最优常数。

使用第 47 篇的数值中心 `C_(3,1)^*=0.6082699596`，前几项为：

| `gamma` | cross floor `b_gamma` | optimized total floor `L_gamma^*` | 当前结论 |
| ---: | ---: | ---: | --- |
| 1 | 0 | 0.6082699596 | 互质基准 |
| 2 | 0.1566642672 | 0.5867760804 | 不能排除 |
| 3 | 0.2558316770 | 0.6070165019 | 不能排除；非常接近互质值 |
| 4 | 0.3323350970 | 0.6364700768 | 严格排除 |
| 5 | 0.3963327298 | 0.6683593254 | 严格排除 |
| 6 | 0.4522507841 | 0.7005759552 | 严格排除 |

所以完整两副本 cross functional 只需优先计算 `gamma=2,3`。有限最优 pair `(9,6,1)` 的 gcd 为 `3`，与这个剩余候选集合一致，但有限现象本身不证明临界最优性。

## 9. 增长 gcd 必须有界

现在允许 `gamma=gamma_n` 随 `n` 增长，同时保持

$$H=\Theta(\sqrt n), \qquad G=\Theta(n^{1/4}).$$

因为 `gamma<=G=O(n^(1/4))`，每个 residue class 的长度 `N=n/gamma+O(1)` 一致趋于无穷。Hunt--Knuth 两链式对每个 class pair 的 remainder 为 `O(N)`；对全部 pairs 求和后的总 remainder 是

$$O(\gamma^2N)=O(\gamma n)=o(n^{3/2}).$$

故 common-factor baseline 一致满足

$$\frac{B_{\gamma_n}(n)}{n^{3/2}} =\frac{\sqrt\pi}{8} \frac{\gamma_n-1}{\sqrt{\gamma_n}} +o(1).$$

若 `gamma_n->infinity`，右侧趋于无穷。于是：

$$\boxed{ \frac{C_\mathrm{cmp}(n;H,G)}{n^{3/2}}=O(1) \quad\Longrightarrow\quad \gcd(H,G)=O(1) }$$

在临界 gap 尺度内成立。这把非互质竞争严格缩减为固定整数 gcd；结合第 8 节，真正可能改善当前常数的只剩 `gamma=2,3`。

## 10. 计算机辅助核验

新增

`tools/shell_sort_fixed_gcd_bounds.py`。

它完成两类检查：

1. 穷举互异键 permutations，验证逐输入交换界；
2. 输出 `b_gamma` 和 `L_gamma^*` 的数值表。

在所有长度 `2<=n<=8` 的 46,232 个 permutations、316,646 个 `(permutation,gamma)` checks 上，

$$0\le I_\mathrm{cross}(y)-I_\mathrm{cross}(S_\gamma y) \le2(\gamma-1)I_\mathrm{within}(y)$$

全部精确通过，零失败。

复现：

```powershell
python -B tools\shell_sort_fixed_gcd_bounds.py `
    --verify-through-length 8 `
    --floor-through-gcd 10
```

穷举只验证实现和交换论证；主定理不依赖有限计算。

## 11. 结论边界与下一步

已经证明：

- 固定 gcd 的第三趟精确 within/cross 分解；
- within 项的已知 coprime heat 极限；
- cross 项的 Hunt--Knuth sharp lower baseline；
- cross excess 由 `2(gamma-1)` 倍 within inversions 统一控制；
- cross normalized costs 存在收敛子列并有显式统一区间；
- 所有 `gamma>=4` 已严格排除；增长 gcd 与有界临界成本不相容。

尚未证明：

- `gamma=2,3` 的 cross normalized cost 不取子列也收敛；
- rank-displacement process 的局部极限；
- 候选两副本 functional `B[U,V]` 的无条件成立；
- `gamma=2` 或 `3` 是否真正击败互质常数；
- 非临界窗口的 localization 或全局 lower bound。

所以下一步已经缩减为：

$$\boxed{ \gamma=2,3 \quad\Longrightarrow\quad \text{证明 reduced output 的局部 rank-displacement 极限，} \text{并计算两副本 }\mathcal B[U,V]. }$$

**后续状态：**第 50 篇已经通过 signed sawtooth counters 得到 annealed local-rank Gaussian-mixture law、统一矩界和显式两副本 functional；phase drift 的凸性说明 `h=mg±1` 最小化 cross 项。第 51 篇进一步用 FLINT/Arb 严格认证 `inf G_2>0.63`、`inf G_3>0.66`，二者均高于互质构造的认证上界 `0.61`，从而与本篇的 `gamma>=4` 解析排除共同封口全部固定 gcd 临界 families。随机 quenched empirical measure 的确定性收敛不是该 expected-cost 结论的必要条件，也未被宣称。

**进一步状态：**第 55 篇把本篇 fixed-gcd baseline 升级为统一于全部 `n,gamma` 的有限下界，由此在进入临界窗口前就排除增长 gcd，并完成全部整数 gaps 的全局主常数与 eventual coprimality。
