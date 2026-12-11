# §518 同一binary偏差的大筛控制：绝对常数低温收缩

2026-10-16。Root独立续517。本节把517的log损失消去，证明普通
finite arrays上full odd-band随机完整pass的绝对常数能量drift。
证明自含：Fejér核的大筛估计、binary偏差的restricted加权版本、
低分母用517吸收、高分母用dyadic求和。没有新增INPUT均匀重置，
没有把每个modulus的独立极值相加。新增未Lean，不作Fejér/大筛
一般方法首创声明。全排序与固定word后果在下一节完整付款。

### 1. 固定一个binary输入，所有频率共用同一个偏差

长度n的binary x，LOW为0、总数tau。与packed LOW prefix比较，
平移坐标使boundary在0，令f_i=1_(x_(i+tau)=0)-1_(i<0)，只在
原finite区间的差异处非零。f是finite support，负坐标只取-1，
非负坐标只取+1，sum f=0。令m为positive sites数，moment
M=I1=sum |i||f_i|，则M>=m²，sum |f|=2m。
定义F(theta)=sum_i f_i exp(2pi i*i*theta)。若m0则F0，以下平凡。

给g，记modg偏差counts b_r=sum_(i congruent r)f_i。完整g-sort后
的moment M_g只由LOW counts决定。展开packed prefix的基准counts
并用Parseval，有

\[
 M_g=\frac12\sum_{a=1}^{g-1}|F(a/g)|^2+\ell_g,
 \qquad |\ell_g|\le gm\le g\sqrt M.
 \tag{518.1}
\]

详细系数：原坐标r modg的packed count a_r0，线性系数为
r+g(a_r0-1/2)-tau；按tau modg循环后在[-g/2,g/2)内，且sum b0。
因此线性项绝对值<=g/2*sum|b|<=gm。平移只旋转F的相位，平方
不变。整个F和所有b_r由同一个实际LOWmask决定。

### 2. 自含的有限频率大筛：常数不依输入跨度

Theta在R/Z上1/L-separated，L>=2为整数。对任意长度N的整数
interval I及复数coefficients a_i，有

\[
 \sum_{\theta\in\Theta}\left|\sum_{i\in I}a_i e^{2\pi i i\theta}\right|^2
       \le8(N+L)\sum_{i\in I}|a_i|^2.
 \tag{518.2}
\]

证明取整数A=max(2N,L)，在I左端作中心的triangular time weight
w_j=(1-|j|/A)_+，I上w>=1/2。其Fourier变换为Fejér核
K_A(theta)=(sin(pi*A*theta))²/[A(sin(pi*theta))²]，对角A，
非对角<=1/[4A||theta||²]。每个frequency左右第j个邻点距离
至少j/L，故每行绝对值和<=A+(L²/(2A))*sum_(j>=1)j^-2
<=A+L²/A<=2A。由2|uv|<=|u|²+|v|²，weighted dual quadratic
form<=2A sum|c_theta|²。I上去weight只多因子2，再用有限矩阵
duality得4A<=8(N+L)。没有引用依赖跨度的额外hidden常数。

### 3. binary偏差restricted版本：跨度换成moment

对第1节的f，有

\[
 \boxed{\quad
 \sum_{\theta\in\Theta}|F(\theta)|^2
       \le16384\{\log_2(2L)M+Lm\}.
 \quad}
 \tag{518.3}
\]

证明s=ceil(sqrt M)。core |i|<=L用518.2，norm<=8sqrt(Lm)。
其余分成R<|i|<=2R，R=L*2^j。每shell质量a_R<=2R，moment
M_R>=R*a_R；518.2给squared norm<=48R*a_R。
R<=s的shell norm之和<=10 sumR<=20s<=40sqrt M。
s<R<=Ls的shell个数至多J=ceil(log2 L)+1，Cauchy给norm和
<=sqrt(48JM)。R>Ls用|Theta|<=L及total far mass<=M/(Ls)，
norm和<=sqrt M/sqrt L。由Minkowski，总norm
<=8sqrt(Lm)+(41+sqrt(48J))*sqrt M。
平方<=128Lm+4608JM；J<=2log2(2L)，故被518.3覆盖。
关键是binary系数密度a_R<=2R；此断言不推广到任意实数小振幅f。

### 4. primitive denominators的同输入拆分

记Phi_d=sum_(1<=a<d,gcd(a,d)=1)|F(a/d)|²>=0。
对G_h=odd[h,2h)，令w_h(d)=#{g∈G_h:d|g}/|G_h|。只需odd d>=3，
且w_h(d)<=5/d。记A_h为518.1的quadratic部分对G_h的平均。
给D=2^b，high d>D按d∈[R,2R)、R=2^j分组。primitive fractions
在circle上至少1/(4R²)-separated，用L=4R²代518.3并乘5/(2R)。
sum_(j>=b)(3+2j)/2^j=(4b+10)/2^b，有限sum_(R<2h)R<4h，得

\[
 \frac12\sum_{d>D}w_h(d)\Phi_d
    \le\frac{40960(4b+10)}{2^b}M+655360hm.
 \tag{518.4}
\]

primitive能量不做独立输入优化。实现可由exact divisor inversion
求Phi_d：g sum b_r²=sum_(d|g)Phi_d，避免浮点复数当证明。

### 5. low denominators由同一个INPUT上的517吸收

固定b64、D=2^64、T=D²=2^128。先考虑h>=T，故ordinary n>=2h
时对T的全部gaps也合法。odd d<=D，有
w_h(d)<=1/d+2/h，w_T(d)>=1/d-3/T，因此
w_h(d)<=(1+10/D)w_T(d)。设epsilon=10/D，a=40960(266)/D。
对同一F和同一binary输入，low部分不超过(1+epsilon)A_T。
令t_T=ceil(log2(2T))=129，delta_T=1/393。
517.9给E M_T<=(1-delta_T)M+delta_T*(154T)²。
再用518.1的线性项及518.4，得到

\[
 \mathbb E_{g\in G_h}M_g
   \le(1-\delta_T+\epsilon+a)M+128h^2+2^{20}h\sqrt M.
 \tag{518.5}
\]

此处需要避免重复计费：518.4已经含high部分的hm项；当前band
线性<=2hm，lowband线性
<=(1+epsilon)*2Tm<=4hm，总计655366<2^20。lowband noise
<=(1+epsilon)*delta_T*154²*T²<=128h²。所有项只出现一次。

### 6. 全部常数精确吸收，h<T不留无限basecase

上面的明确整数满足

\[
 \epsilon+a\le\delta_T/4,\quad
 2^{20}h\sqrt M\le(\delta_T/4)M+(2^{40}/\delta_T)h^2,
 \quad \delta_T/2\ge1/1024,\quad
 128+393\cdot2^{40}<2^{50}.
 \tag{518.6}
\]

h<T时直接用517.9，t_h=ceil(log2(2h))<=129，delta_h>=1/393；
其noise<=154²*h²/15<2048h²。故不需枚举T个temperatures或moduli，
两分支统一得到对每一个finite binary输入、每个h>=3：

\[
 \boxed{\quad
 \mathbb E_{g\sim Unif(G_h)}M(F_gx)
       \le(1-1/1024)M(x)+2^{50}h^2.
 \quad}
 \tag{518.7}
\]

期望仅在预先独立选取的完整gap pass，不在INPUT；不要求n整除g。
大常数为证明统一性，不提供实用性能估计。小M时还可同时用M不增。

### 7. 同一actual numeric输入的全部rank共同转移

普通rank permutation x的threshold投影b_tau，moment M_tau有

\[
 Q(x)=2\sum_{\tau=1}^{n-1}M_\tau(x),\qquad
 b_\tau(F_gx)=F_g b_\tau(x),\quad
 b_\tau(x)_i=1_{\{x_i\ge\tau\}}.
 \tag{518.8}
\]

第二式LOW0/HIGH1，投影和完整chain sort交换。
同一随机g作用全部threshold，期望线性不要求threshold独立。
把518.7对同一actual input的各rank相加，得任意n>=2h：

\[
 \boxed{\quad
 \mathbb E_g Q(F_gx)
      \le(1-1/1024)Q(x)+2^{51}nh^2.
 \quad}
 \tag{518.9}
\]

不是把各rank最大值的同时可达性当证明；这里只用每个实际moment
的有效upper来证明一个统一upper，未声称常数sharp。
本文直接在ordinary finite arrays证明，不需要随机periodic近似、
padding-input law或493–494的cycle transfer。

### 8. 任意真实prefix和合法input-independent word接口

518.9是每个当前state的pointwise WORD-mean断言。于是若g_t在
INPUT前独立均匀选于G_(h_t)，h_t事先确定且2h_t<=n，则

\[
 \mathbb E[Q(x_{t+1})\mid\mathcal F_t]
       \le(1-1/1024)Q(x_t)+2^{51}nh_t^2.
 \tag{518.10}
\]

没有prefix后均匀重置、没有按当前输入选gap。所有oldorders由
实际完整passes保留；全部divisor/nondivisor已包括在证明中。
该constant drift的全排序付款（moves、actual comparisons、scans、
末gap1、所有N和固定word选择）必须另行完整给出；不能只用一个
quadratic drift就宣布主ALL-schedule worst matching完成。

新核验：2046个全部binary moments、18434个modulation/实际pass
身份、4800个完整binary drift；1728个独立Ramanujan primitive
身份、432个exact Farey blocks、1440个high splits、114个稀疏远
距离偏差blocks；1004000个primitive权重、984个low转移、3000
个restricted shell计数、60个exact常数吸收。6941个numeric共同
coarea入口、252023个实际projection-sort交换、7818个numeric
drift；1691个descriptor对literal的独立核对及3个严格非平凡的
巨大普通binary来源。全部通过，UNKNOWN真触发；有限检查不
承担allsize证明，Fejér/restricted/low-high推导为其依据。

| verifier/source | SHA-256 |
|---|---|
| scratch_root_binary_large_sieve_drift.py | feca394f17647af2076ce46ff182abb8ff6e7d4ba4bf16436bfaa3e2c4abf447 |
| verify_root_binary_large_sieve_drift.py | e6b15d0d7875cec076bbde877cdfd6993909d7d7e129928c7fe1fd0993dcba93 |
| scratch-root-binary-large-sieve-drift-audit.json | 20645f610f09ab3230b86d857f44446d0b7d64216113c301a6073a5612d893d0 |
