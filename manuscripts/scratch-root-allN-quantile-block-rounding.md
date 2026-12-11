# §476 任意 N 的共同分位数 rounding：无 padding 误差的静态共同极值及实付首两趟

2026-10-16。Root 独立继续主方向。这里关闭 §428 明列的 unequal-chain
静态极值缺口；不是整条 suffix 的 block 压缩。新证明未 Lean 验证。
只使用标准 insertion 的逐趟 inversion/move 恒等式和链内单调性。

### 1. 任意 N 的 exact block theorem

令 1<=h<N，旧 gap h 的实际 residue chains 是 A_r=(x_r,x_{r+h},...)。
写 N=hL+a，0<=a<h。前 a 条链长 L+1，余下链长 L。入口 x 真 h-sorted。
对任意非负距离权 lambda_d，定义同一 checkpoint 的能量，并以 b_pi
表示给各旧链按共同 low-to-high 顺序 pi 分配互不交叠连续 rank blocks：

\[
 E_\lambda(x)=\sum_{0\le i<j<N}\lambda_{j-i}[x_i>x_j],
 \qquad
 \max_{x\in\operatorname{Fix}(h)}E_\lambda(x)
   =\max_{\pi\in S_h}E_\lambda(b_\pi).
 \tag{476.1}
\]

该结论对每个 N 精确成立，没有 §428 的 A_pad 误差。

取一个共享 U 在 [0,1) 上均匀。链 r 的代表是
A_r(floor(U*len(A_r)))；以这些真实 keys 的共同顺序产生 pi_U。
证明下面更强的同时支配：对所有距离 d 使用同一个 U、同一个 pi_U，

\[
 \#\{i:x_i>x_{i+d}\}\le
 \mathbb E_U\#\{i:(b_{\pi_U})_i>(b_{\pi_U})_{i+d}\},
 \qquad
 E_\lambda(x)\le\mathbb E_U E_\lambda(b_{\pi_U}).
 \tag{476.2}
\]

每个 b_pi 本身是合法的 h-sorted 普通排列，因此平均不超过 block 最大值，
而 block 类包含于原入口类；两边给出 476.1。分位数只用于证明极值，
实际 schedule 不观察输入，也不进行随机操作。

### 2. Unequal pair 的关键证明

等长两链由 §428 的 interval-run 论证直接成立。不同长度时，长链 A
一定在物理 residue 顺序中先于短链 B：A 长 L+1，B 长 L。定义
S0={i<L:A_i>B_i}，S1={i<L:B_i>A_{i+1}}。

前向物理 diagonal A_i/B_(i+c) 有 L-c 个 pairs。每个逆序迫使
[i,i+c] 包含于 S0。若 S0 的 consecutive runs 长 ell_j，则数量不超过
sum_j(ell_j-c)_+。反向物理 diagonal B_i/A_(i+c) 的 c>=1，
有 L-c+1 个 pairs；每个逆序迫使 [i,i+c-1] 包含于 S1。故

\[
 n_c^{A\to B}\le\frac{L-c}{L}|S0|
       \quad(0\le c<L),\qquad
 n_c^{B\to A}\le\frac{L-c+1}{L}|S1|
       \quad(1\le c\le L).
 \tag{476.3}
\]

两式分别使用 (ell-c)_+ <= (L-c)*ell/L 和
(ell-c+1)_+ <= (L-c+1)*ell/L；不为不同 directions 选择不同 block 输入。

条件 floor(UL)=i 时，floor(U(L+1)) 恰为 i 或 i+1。
如果 i 属于 S0，无论哪种高度都有 A_rep>B_rep；如果 i 属于 S1，
无论哪种高度都有 B_rep>A_rep。因此同一个 U 满足

\[
 \Pr(A_{\rm rep}>B_{\rm rep})\ge |S0|/L,\qquad
 \Pr(B_{\rm rep}>A_{\rm rep})\ge |S1|/L.
 \tag{476.4}
\]

Block 输入在对应 direction 反序时让该 diagonal 的所有 pairs 反序，
否则全部有序。将 476.3 与 476.4 相乘配对，即得每个 physical diagonal
的平均支配。共同 U 给所有 pairs 一个真实的全序，因而不累加不相容的
独立 pair maxima。N 的实际链长位置（所有长链在前）是本证明的前提，
没有推广到任意重排的任意 unequal-length 链族。

### 3. 全 N 可计算 joint static oracle

令 M_rs 为物理起点在旧链 r、终点在旧链 s 的全部 weighted pairs 数；
M_rr=0。Block 费用和 subset DP 为

\[
 E_\lambda(b_\pi)=
   \sum_{\substack{r,s\\\pi^{-1}(r)>\pi^{-1}(s)}}M_{rs},\qquad
 V(U)=\max_{r\in U}
   \left\{V(U\setminus\{r\})+
          \sum_{s\in U\setminus\{r\}}M_{sr}\right\}.
 \tag{476.5}
\]

这里 U 在 476.5 仅指 subset，和分位数随机变量不是同一个对象。
算法时间 O(h^2*2^h+h*#nonzero distances)，内存 O(2^h+h^2)，
整数 bit complexity 另计。输出 actual block witness 和 exact value；
状态超过预设上限返回 UNKNOWN，不输出 optimum 或伪造 witness。

若有多个 static nonnegative distance energies，则 476.2 对它们同时成立；
任何坐标单调的凸目标 Phi 均有
Phi(E_vector(x)) <= E_U Phi(E_vector(b_pi_U))，所以也能在 block 类上取最大。
这只作用于同一入口，不将先后发生的多个 W_g 当作同一个 static 向量。

### 4. actual next gap 与实付首两趟

对目标 g，取 lambda_d=[g divides d]。单趟标准 insertion moves 恰为
该 g-chain 的全部入口 inversions，因此令 M_(N,h,g) 为 476.5 的最优值，
就精确得到 max_Fix(h) W_g=M_(N,h,g)。

首 h-pass 在所有 original 输入上的最大 moves/comparisons 都是各链
insertion 的长度上界 U_h。把任意 block maximizer 的每条 h-chain
分别逆序，得到同一 original z；首 h-pass 恰支付 U_h 并输出该 maximizer。
所以这是完整两趟的同源精确结论：

\[
 U_h=\sum_{r=0}^{h-1}\binom{\lvert A_r\rvert}{2},\qquad
 \max_z W_{(h,g)}(z)=U_h+M_{N,h,g}.
 \tag{476.6}
\]

比较数保留实际记录，不能由静态 inversion 压缩得到 exact maximum。
逐趟 transfer 和上面的同源 attainer 给合法窄包络

\[
 U_h+M_{N,h,g}\le\max_z C_{(h,g)}(z)
       \le U_h+M_{N,h,g}+N-g.
 \tag{476.7}
\]

这移除了任意 N 下首两趟 moves oracle 的 padding 损失，同时完整支付
旧约束取得费。若 h-held 是任意更早 prefix 的输出，则 476.1 仍是合法
single-next-pass upper，但不保证 block witness 属于该 prefix 的像；
不能把这种 actual first-pass attainer 向任意 later prefix 迁移。

### 5. 验证与研究边界

独立 verifier 枚举 N<=8 的全部 h-held 入口，逐距离核验同一个分位数
rounding，另用 original 全排列枚举 N<=7 的两趟最大 moves。还以普通
长短链输入核验较大随机参数和共同非负 distance weights。

通过：43863 个全部小入口、44163 个总共同 rounding 实例、314550 个
逐距离不等式、140 个独立 ALL-entry next-gap 最优值及同源首两趟 attainers、
91 个 unrestricted original 两趟最优值、2400 个独立 weighted matrix
核验、300 个较大 joint weighted 最优值。UNKNOWN 与非法入口边界另核。
全尺寸证明来自以上 run/quantile 推导，不从这些有限实例外推。

本节是正向的 exact all-N 静态/首两趟接口，主问题没有被替换成该接口：
全部 divisor atoms 的 sequential actual-orbit 付款、rank-residue 拥塞、
不同尺度 block stitching 和 complete-word comparison matching 仍须完成。
前缀 pushforward 的 uniform-original-input 平均问题也未由本定理解决。
保留用户终止约束：反向结果不能结束任务，goal 保持 ACTIVE。

| verifier/source | SHA-256 |
|---|---|
| scratch_root_allN_quantile_block.py | 282850c3639c974c5b17d2e3cf5b6e6d2d0047c4fe93d750b3d70b71153eaa4c |
| verify_root_allN_quantile_block.py | 8deb1758059604087b93a9a58777ab576f22fc92b5283f6856f401b79f2d5024 |
| scratch-root-allN-quantile-block-audit.json | d27296f513fda05921992ea98aa2f570b2a714049b5e362af44c6d0c85c06303 |
