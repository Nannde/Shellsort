# §500 正的 rank-pair × residue 储备核：Monge 耦合与 binary actual occupation

2026-10-16。Root 独立续 §499。将 rank×residue 的共同二次项拆成
逐 rank-pair 非负、逐完整 pass 耗散的储备核。证明依赖同一原始
轨道的 monotone rank coarsening 与 mixed Monge rearrangement；
不把各 ranks 的独立极值相加。给 binary actual crossing 与完整
divisor 加权 occupation 的逐条目付款。新增未 Lean。

### 1. 同一实际轨道的完整 rank basis

先在长度 M 的普通 rank permutation x 上定义，任意 n 可按 §499
有序 padding 到固定 dyadic M。阈值 tau 遍历 **1,...,M**，包括
block-boundary tau=M。定义全 Z 上的单调 staircase
F_tau(tM+r)=tM+M*1_(r>=tau)，0<=r<M。它满足 F_tau(z+M)=F_tau(z)+M。
对周期 rank-separated extension X，用 displacement basis

\[
 v_i^\tau(x)=M\,1_{x_i\ge\tau}-i,\qquad
 v_i(x)=x_i-i=\frac1M\sum_{\tau=1}^M v_i^\tau(x).
 \tag{500.1}
\]

每个 v^tau 可有非零 charge、value ties；分析沿 §497 实值 complete
sort 定义。因为 F_tau 单调，完整 gap-sort 与 rank coarsening 交换：
S_g(v^tau(x))=v^tau(F_gx)。更一般，所有非负权重和为1的 basis
mixture 也沿同一个 x 的排序路径交换。没有为不同 thresholds
重选输入或 background。tau=M 项一般不为零，不能删去。

### 2. Mixed Monge 非扩张：逐 rank-pair 的尾交叉项耗散

取任意两个单调函数 F,H，定义
c_(F,H)(a,b)=[F(a)-F(b)][H(a)-H(b)]。对 a<=b、c<=d，精确有

\[
 c(a,d)+c(b,c)-c(a,c)-c(b,d)
   =[F(b)-F(a)][H(d)-H(c)]
     +[H(b)-H(a)][F(d)-F(c)]\ge0.
 \tag{500.2}
\]

因此在同一 finite g-chain 上，分别将两个数组同序排序，会降低
该 mixed cost 的配对和。现在将两个数组取为 X(i) 与 X(i+a)，
并取 F=F_tau、H=F_sigma。mixed displacement translation seminorm
等于该 mixed cost 和加上在各自链排列下不变的线性项与常数项。
所以对 v^tau、v^sigma，有 mixed translation inner product 的
完整 pass 非增加。增长窗口的边界是固定宽度/有界值，除以 period
数趋零，与 §497 相同；此处使用 mixed Monge 而非错误的 PSD 推断。

令 R_d=I-Pi_d，Gamma_d^(tau,sigma)(x)=<R_d v^tau(x),R_d v^sigma(x)>。
任意 d|M 的 projection-tail bilinear identity 为

\[
 \Gamma_d^{\tau\sigma}
   =\frac1{2(M/d)}\sum_{j=0}^{M/d-1}
       \langle v^\tau-T_{jd}v^\tau,
               v^\sigma-T_{jd}v^\sigma\rangle,
 \qquad
 \Gamma_d^{\tau\sigma}(F_gx)\le\Gamma_d^{\tau\sigma}(x).
 \tag{500.3}
\]

这对每一对 tau,sigma 单独成立，不仅对它们总和成立。Gamma 本身
可能带符号，故还需扣除正确的 common sorted baseline。

### 3. 正的共同储备核与 exact rank-residue 公式

定义 K_d^(tau,sigma)(x)=Gamma_d^(tau,sigma)(x)-Gamma_d^(tau,sigma)(id)。
由最后一个 complete gap1 将 x 排到 id，以及 500.3，得到

\[
 \boxed{\quad
 K_d^{\tau\sigma}(x)\ge0,\qquad
 0\le K_d^{\tau\sigma}(F_gx)\le K_d^{\tau\sigma}(x),\qquad
 V_d(v(x))=\frac1{M^2}\sum_{\tau,\sigma=1}^M K_d^{\tau\sigma}(x).
 \quad}
 \tag{500.4}
\]

最后一式用 500.1 与 sum_tau v^tau(id)=0。sorted baseline 在逐
rank-pair 层不能忽略，但在完整平均后精确抵消。这个 positive
kernel 是同一输入的全 ranks 共同储备，不是独立 attainable maxima。

可用 §499 的 ordinary Green moments M_tau(x) 和 basis residue
电荷 z_(tau,a)^d=sum_(i mod d=a)v_i^tau(x) 显式计算：

\[
 K_d^{\tau\sigma}(x)
   =M[M_\tau(x)+M_\sigma(x)]
      -\frac d M\sum_{a<d}
       [z_{\tau,a}^{(d)}(x)z_{\sigma,a}^{(d)}(x)
        -z_{\tau,a}^{(d)}(id)z_{\sigma,a}^{(d)}(id)].
 \tag{500.5}
\]

对于 d=1，residue charges 全局均值不随 permutation 改变，第二
项为0；得到 K_1=M(M_tau+M_sigma)。d=M 则 R_M=0，K_M=0。
有序 padding 后 tau>=n 的 Green moments 为0，但 basis fields
及其 cross entries不能未经公式抵消就自行删除。

### 4. Binary actual-orbit 的 occupation 精确进入核耗散

令 I_tau(x,g) 为该 actual complete g-pass 中，original inverted
pairs 的两个 ranks 跨过 threshold tau 的对数。它精确等于从
同一输入投影出的 binary g-pass successful exchanges；LOW/HIGH
background 在整个 word 中真实更新。每次 crossing 将 ordinary
M_tau 减少 g，因此

\[
 K_1^{\tau\sigma}(x)-K_1^{\tau\sigma}(F_gx)
       =Mg[I_\tau(x,g)+I_\sigma(x,g)].
 \tag{500.6}
\]

所有 thresholds 都在同一个 actual pass 计数。sum_tau I_tau 是
actual inverted pairs 的总 rank-span，通常大于 W_g；不能把
它们直接当 successful moves 的一对一分解。

若 d|g，则每个 rank basis 的 mod-d 电荷逐个精确保留，故该 d
上的 projection bilinear term 不变，Delta K_d=Delta K_1。这里
有比整输入能量更细的逐 rank-pair residue 保留信息。

### 5. 正的 weighted rank-pair 势与全 word occupation

设 M 为 2 的幂，alpha>0，定义 kernel
P_alpha^(tau,sigma)=sum_(d<M) d^alpha[K_d-K_(2d)]^(tau,sigma)。
单独 rank-pair 的 atom 差可以为负；按 Abel 改写为

\[
 \mathcal P_\alpha^{\tau\sigma}
    =K_1^{\tau\sigma}
      +\sum_{2\le d<M}(d^\alpha-(d/2)^\alpha)K_d^{\tau\sigma}
      \ge0,\qquad
 P_\alpha(v)=\frac1{M^2}\sum_{\tau,\sigma}\mathcal P_\alpha^{\tau\sigma}.
 \tag{500.7}
\]

sum 的 d 仅取 dyadic divisors。所有 coefficients 非負、所有 K
逐 pass 耗散，所以 P_kernel 逐条目耗散。对 D=min(M,2^(v2(g)))<M，
lower divisor 电荷精确保留，使 lower atom 差的变化为0。对剩余
tail Abel 得 Delta P_kernel>=D^alpha Delta K_1。整条任意 word：

\[
 \boxed{\quad
 \sum_t M g_tD(g_t)^\alpha
       [I_\tau(x_t,g_t)+I_\sigma(x_t,g_t)]
    \le\mathcal P_\alpha^{\tau\sigma}(x_0)
          -\mathcal P_\alpha^{\tau\sigma}(x_T)
    \le\mathcal P_\alpha^{\tau\sigma}(x_0).
 \quad}
 \tag{500.8}
\]

D=M 的 pass zero moves/crossings，可略去。所有 t、全部 binary
actual-orbit crossings、同一 ordinary x，都在同一个正条目付款。
对 tau,sigma 平均恢复 §499 的 actual rank-span 加权账，并由
rank-span>=W 恢复全部 actual moves 账。

对任意 nonnegative rank-pair weights omega，可用相同 omega 加总
500.8；或整体对原始 INPUT law 取期望。跨 ranks 的耦合没有丢掉。
但若 time-dependent weights 上调，新增持仓仍须另付款；不能因为
条目正就把每个时间窗口重新赋予一次完整 initial kernel。

### 6. 精确边界与可复现核验

positive 指 **entrywise**，不指 PSD。例 M=2、x=(1,0)、d=1，
K=[[4,2],[2,0]]，det=-4；因此不能对任意带符号 rank 权重调用
二次型非负。另 M=4、x=(0,1,3,2)，rank pair(1,3)的
(K_1-K_2)=-4；tail positivity 也不等于 atomwise entry positivity。
程序核这两个边界，避免将本节声明扩大。

verifier 核728个 exact reserves/共同电荷公式/scalar recovery；
7046个同输入 binary complete pass 与 real staircase coarsening；
121364个逐条目 rank-pair tail dissipations、8480个 full-history
weighted occupation 条目。另3000个独立 mixed Monge 恒等式，
120个非负 rank mixtures 的实际路径交换；包含 d非2幂、重复/
vacuous gaps、任意长度有序 padding。全部通过。all-size 结论由
500.1–8 的 Monge/实际保留证明，而非有限样本外推。

本节将 §499 保留但仍整体平方的 rank×residue 共同项，推进成
**正的逐 rank-pair 储备、真实 binary occupation 与全部 divisor
加权付款**。主目标仍需要一个 fixed schedule，使可用 rank-pair
occupation 权重与初始储备给出匹配的总 moves/comparisons 阶。
比较和 scans 继续按 §499 实付；没有用 PSD 或逐 rank 独立极值
捷径。§496 平均 TOTAL O(Nlog^(3/2)N) 保持，主 worst matching 和
次平均 NlogN 继续 OPEN/ACTIVE，新结果未 Lean。

| verifier/source | SHA-256 |
|---|---|
| scratch_root_positive_rank_residue_kernel.py | 284203d98760367802c1079685016c3d8d30b6475ef38e0515c980d7cd145c36 |
| verify_root_positive_rank_residue_kernel.py | 88de3a08daa6bef30c222aad1e885a7c8ad0b35d7854e1a1c132acf14d12afb6 |
| scratch-root-positive-rank-residue-kernel-audit.json | 5a810aa3c451f441bb809e7dbac6b09b922c76ed8468a5e87fb3fb84109cd888 |
