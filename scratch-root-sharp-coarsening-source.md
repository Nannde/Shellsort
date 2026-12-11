# §535 定量 coarsening 的匹配普通输入构造：最佳常数、有限边界和真实 pass 全费

2026-10-16，root 独立续推534。本节给显式有限普通排列，而不是抽象
向量或可独立拼合的局部极值；与534的 uniform upper 配对，确定全部
嵌套原子的最佳常数，并精确连接真实 m-pass 的 moves、comparisons 和
残余能量。新增未 Lean / 外部独立审阅；不声称完整 Shellsort 的最优
渐近阶已经解决，也不主张周期排列或平方能量思想的文献优先权。

### 1. 结论与参数

沿532，E_d(x)=d/2 倍全部物理 d-chains 的 local-rank squared
displacement。固定整数 m>=2，选奇数 L>=3、gcd(m,L)=1；可以统一取
L=2m+1。记

\[
 h=\frac{L-1}{2},\quad P=mL,\quad D=(m+1)h,\quad
 b=\frac{m(L^2-1)}6,\quad
 a=\frac{(m+1)^2(L^2-1)}{24}=\kappa_m b.
 \tag{535.1}
\]

对每个 N>=1，下面算法产生一份普通排列 x_N。小 N 可以是恒等排列，
不是声称每个 N 都有非零 extremizer。有限误差统一满足

\[
 |E_1(x_N)-Na|\le9D^3,\qquad
 |E_m(x_N)-Nb|\le5D^3,\qquad
 0\le E_1(x_N)-\kappa_m E_m(x_N)\le50D^3.
 \tag{535.2}
\]

故534的系数不再只有单向保证；对任何固定 e|d、m=d/e>1，

\[
 \inf_{N\ge1,\ x\in\mathfrak S_N,\ E_d(x)>0}
       \frac{E_e(x)}{E_d(x)}=\kappa_m=\frac{(m+1)^2}{4m}.
 \tag{535.3}
\]

inf 是全部 finite ordinary sources 的下确界，不声称某个非平凡
finite N 取等。构造只证明 checkpoint 能量常数 sharp，不是新排序
schedule，也不是排除所有 schedules 的运行时间下界。

### 2. 无限周期模型是一个真正的排列

把整数 key a=jL+k (j 整数，0<=k<L) 放在位置

\[
 p_a=jL+D-mk,\qquad p_{a+P}=p_a+P,
 \quad p_a-a=(m+1)(h-k).
 \tag{535.4}
\]

这里 p 是 Z 到 Z 的双射。证明：一个 numeric block j 的 L 个 keys
都在 residue jL+D mod m 中，逆序相隔 m；j 改变 m 时整块位移 P。
由于 gcd(m,L)=1，j 的 m 种值遍历全部 fine residues；同一 residue
中的后继 block 从前块最后位置再加 m 开始，恰好铺满该双向链。
故不是只给 formal displacements 却无法同时实现的 rank vectors。

每个 block 连续的 numeric ranks 恰好占同一 fine-chain 的一个
连续区间，区间逆序，不同 blocks 在该 fine-chain 上按 numeric
顺序排列。设将 fine-chains 排序后该 key 的位置为 p'_a，则

\[
 p'_a=jL+D-m(L-1)+mk,\qquad
 u_a=(p_a-p'_a)/m=2(h-k),\qquad
 v_a=p'_a-a=-(m-1)(h-k)=-\frac{m-1}{2}u_a.
 \tag{535.5}
\]

这正好同时实现534正交余量为零的 bulk 条件。所有 fine inversions
都在一个 numeric block 内，端点之间的 numeric keys 也全在同一
fine-chain，因而534的 foreign-rank count F=0。对一个周期平均，
E1 每 key 为 a、Em 每 key 为 b，使用
sum_(k=0..L-1)(h-k)^2=L(L^2-1)/12 即得。

### 3. 截断、一次整体 rank compression 和有限误差

令 N0=P floor(N/P)。若 N0=0，输出恒等排列。否则只保留物理位置
0,...,N0-1 上的无限排列 keys，记 raw_i；将这一份 raw set 一次整体
rank-compress 到 0,...,N0-1，然后接上高位有序 tail N0,...,N-1。
没有分别压缩每个 fine residue、没有更改 keys 的跨链相对次序。

可直接计算 raw：对 a=0,...,P-1，写 p_a=r_a+P t_a。r_a 是一个
residue permutation，令 profile[r_a]=a-Pt_a，再置
raw_i=profile[i mod P]+P floor(i/P)。因为 sum_(a<P)(p_a-a)=0，
有 sum t_a=0。这里零 charge 是边界证明必需的，不能仅用有界位移
代替它。

具体地，在左边界0：a0 residue class 中非负 keys 落到负物理位置
的个数为 max(-t_a0,0)，负 keys 落到非负位置的个数为 max(t_a0,0)。
sum t=0 给二者总数相同。由于 |p_a-a|<=D，对 D<=t<=N0-D，右边界
不参与 rank threshold t，左边界的两种 crossing 相消，故保留集合
中严格小于整数 t 的 keys 恰好 t 个。尤其，所有 raw rank
a in [D,N0-D] 的 rank compression 为 a 本身。

任意 raw_i 满足 |raw_i-i|<=D。排序后第 j 个 raw key 仍在
[j-D,j+D]，所以任意 retained key 的压缩改动至多 D；普通输入的
|i-rank_i|<=2D。numeric block 的物理宽度为 m(L-1)<2D，因此距两端
至少2D的每个位置，其 block 完整，压缩未变，fine-sort 位移也未变。
受影响位置总数至多4D；若 N0<4D，直接把整段计入。

bulk ordinary E1 per-site 与无限值的差绝对值至多2D^2，故全误差
<=8D^3。fine energy 每 site 的位移 |u|<=L-1，误差<=
4D*m(L-1)^2/2<=2D^3（宽松用4D^3也成立）。N-N0<P；直接代入535.1
有 Pa<=D^3、Pb<=D^3，补上未贡献能量的有序 tail 就得535.2的两条
有限 density 界。这些是对全部 N 的解析界，不是从有限样本外推。

还要控制关键的强余量。partial block 中保留下来的 keys 仍连续于
该 retained numeric block，同 residue 中的其它 blocks 仍前后有序，
故 F=0 在截断和整体压缩后精确保留。沿534恒等式，此时所有 keys
（包括 u=0 的 keys）统一给

\[
 E_1-\kappa_m E_m
     =\frac12\sum_a\left(v_a+\frac{m-1}{2}u_a\right)^2.
 \tag{535.6}
\]

内部完整 blocks 的 summand 为零；tail 也为零。边界 |v|<=4D、
|(m-1)u/2|<D，故至多4D项、每项<=25D^2/2，总计<=50D^3，完成535.2。

### 4. 真实 pass 的精确费用与残余，非免费取得

对非空 core，令 c_j 为保留的 numeric block j 的大小。实际 m-pass
只把每个 block 反转回顺序，没有跨 block 交换。其费用及能量为

\[
 W_m=\sum_j\binom{c_j}{2},\qquad
 E_m=m\sum_j\frac{c_j(c_j^2-1)}6,\qquad
 C_m=W_m+N-\sum_{r=0}^{m-1} f_r,\quad B_m=N-m.
 \tag{535.7}
\]

f_r 是 fine-chain r 的第一个 surviving numeric block 的大小。
该链首块的插入 comparisons 全为成功 shifts，后续所有 keys 各多一次
失败 comparison，包括追加的高 tail；这直接给 C 公式。core=0 时
W=E=0、C=B=max(N-m,0)。只在 m<N 时称为实际合法 pass，其他情况
是零动作的分析标记，不执行非法 gap。

同一输入上有 E1(x)-E1(F_m x)=Em(x)：每个被交换 inversion 的
global rank span 等于 fine local rank span，真实 m-pass 的 Q/2
下降就是 m 倍这些 spans。因而有 exact 同源 residual

\[
 E_1(F_m x_N)=(\kappa_m-1)E_m(x_N)
                +\big(E_1(x_N)-\kappa_m E_m(x_N)\big).
 \tag{535.8}
\]

源同时真正 P-sorted：core 周期加 P 时 raw 加 P，rank compression
保序；跨入 tail 也有序。所以若需要在 actual history 中先取得该
order，可以真实执行 gap P（P<N 时），支付零 moves、N-P 次 comparisons
及 N-P scans。不能从这一特定 source 的零取得费推广到 ALL inputs。
m-pass 后保持 P-order，所有后续 costs 仍按原 schedule 支付。

### 5. 全部 divisor lift 和精确价格边界

任意 fixed e|d，m=d/e，将上述源分别放入每个物理 e-chain，用互不
重叠的连续全局 rank blocks 标记各链，得到一份真正普通输入。
链长可不相等；两种能量都是对应局部能量乘 e 再相加。若 n_r 为各
真实 e-chain 长度，余量总计<=50 e min(e,N)D^3，且
|Ed-eNb|<=5 e min(e,N)D^3。固定 e,d 后 N 趋于无穷，ratio 趋向 kappa；
和534对所有输入的下界一起证明535.3。

更定量地，e1 且 Nb>5D^3 时

\[
 0\le\frac{E_1(x_N)}{E_m(x_N)}-\kappa_m
     \le\frac{50D^3}{Nb-5D^3};\qquad
 [\ \beta E_d(x)-\alpha E_e(x)\le0\ \text{for all finite ordinary }x\ ]
 \ \Longleftrightarrow\ \beta\le\alpha\kappa_m
 \quad(\alpha,\beta>0).
 \tag{535.9}
\]

右侧充分性来自534；必要性用本节同一 ordinary lifted source，
其 betaEd-alphaEe 的单位长度极限为 e*b*(beta-alpha*kappa_m)。
这是 uniform frame-switch frontier，不是实际 pass 免费，也不是
排除某类完整 schedules。m1 的系数与价格边界平凡为1。

### 6. 可复现接口与证明边界

纯模块 scratch_root_sharp_coarsening_source.py 给 O(N log N) 的显式
ordinary source（profile/core/整体 ranks）、精确实际 m-pass W/C/B、
两层能量、有限余量和任意 e|d 的 lift；size/work 超限返回 UNKNOWN、
没有 partial witness/cost。scalar 参数允许巨大整数，不展开 source。
verifier 独立重算 physical local ranks、真实 saved-key insertion
comparisons、balanced crossings、F=0、有限边界以及 lifted histories。
解析 proof 负责 all N、全部 ratios，数值只作实现核对。

最终新 verifier terminal exit0：276个periodic bijections/zero charges、
98340个bulk vector keys；2133个普通输入、4266个独立 local-rank
energy checks、161142个边界/正交 keys、1342次literal F=0 pair核对；
916次已付P-prefix、1526条实际完整排序words、160个不等长divisor lifts；
36个exact rational收敛尺度、27个有限价格边界、4个UNKNOWN、5个非法
拒绝及1个巨大scalar参数。早期诊断误把右边界丢失的低keys也计入左
crossing，已在新verifier中改为直接检验p_a<0；最终通过，未改定理。

本节给上界匹配的真实普通输入与最佳常数，补足534留下的 sharpness
边界。取得前缀、不同 retained orders 的共同约束、跨尺度实际 occupation
及完整 comparisons 仍不能从单个 checkpoint 常数免费推出；主 goal
保持 ACTIVE。只找到无法改进的常数不足以结束研究，后续仍要用该
精确能量接口取得真正的全 word 正向预算。

| Frozen implementation / verifier / audit | SHA256 |
| --- | --- |
| scratch_root_sharp_coarsening_source.py | 90aca78094500633e1f016a6e22e96e768426d4fb9241564b72976cc131a33dc |
| verify_root_sharp_coarsening_source.py | 4d59186bb7fcae3e3b709cb362a2d20d997d4f567cc69ee4fd11578f55725bf2 |
| scratch-root-sharp-coarsening-source-audit.json | cc1a7b4cd2f9657eafa7992b9125cdb28c1e4cfe23de82cc8dae03d2dc525efc |
