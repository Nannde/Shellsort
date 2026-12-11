# §530 CRT 方差的精确张量化：真实双费用来源与付费前缀的逐级 divisor 类

2026-10-16，root 独立续推529。正向结果是完整 CRT retained class 的
最大 binary rank-state 方差精确可算；由新的 variance-to-moves cubic
bound 得 actual moves 的匹配阶，并用同一个真实有限来源取得能量
首项。不是把独立最坏输入相加，也没有把取得 class 的前缀免费化。
未 Lean/未外部独立审阅，不主张 CRT、variance tensorization、Hölder
或 Fenwick 工具的优先权。主 ALL-schedule 最优 matching 仍 ACTIVE。

### 1. 任意两两互素 radices，不局限素数

取 m_1,...,m_k>=2 两两互素，q=product m_i，u_i=q/m_i，
h_i=q+u_i，S=<q,h_1,...,h_k>。对每个 residue s，CRT 唯一确定
0<=c_i(s)<m_i，使 s=sum c_i(s)u_i mod q。记

\[
 w_s=\sum_i c_i(s)h_i,\qquad
 A=\sum_i(m_i-1)h_i,\qquad
 V_* =\sum_i\frac{h_i^2(m_i^2-1)}{12},\qquad
 R_q=\frac{q^2-1}{12}.
 \tag{530.1}
\]

w 是 S 的精确 Apéry 向量：在任何非负表示中，模 m_i 只有 h_i
不被 m_i 整除，其系数必须等于 c_i(s) mod m_i，至少 c_i(s)；
这一下界由上述表示达到。故 max w=A、genus=(A-q+1)/2，
conductor=A-q+1。所有 scalar 可用 O(k) 次 exact arithmetic 算出，
不用建 q 个 Apéry 状态；显式来源的 q 展开另计资源。

### 2. 最大 rank-state 方差精确为 V_*

在任意真实 S-held rank ideal，counts a_s 给 beta_s=s+q a_s。
把 beta 看作 CRT product grid 上的一个确定函数；在 uniform residue
下各 c_i 独立均匀。这里的概率只表示同一状态的有限求和，既不是
随机 INPUT，也不是随机 WORD。保留 h_i-order 恰给
beta(c+e_i)-beta(c)<=h_i（坐标循环 modulo m_i）。

固定其它坐标，任意长度 m 的循环 y 满足 y_(j+1)-y_j<=h。
令 z_j=h-y_(j+1)+y_j>=0，sum z=mh。均值扣除后的 y 线性依赖 z；
variance 是凸二次函数，故在这个 simplex 上的 maximum 取在一个
vertex。vertex 的 y multiset 是0,h,...,(m-1)h 的平移，给
Var(y)<=h^2(m^2-1)/12。

对同一个 beta 函数使用 variance tensorization：
Var beta<=sum_i E Var_(c_i)(beta|其它坐标)。例如 product ANOVA 中
每个非空 interaction 的平方范数，在右侧出现其维数次，至少一次。
由此

\[
 \operatorname{Var}_s(\beta_s)\le V_*.
 \quad\text{且在 }\beta_s=w_s\text{ 时取等，}\quad
 \max M=\frac{V_*-R_q}{2}.
 \tag{530.2}
\]

取等是因为 w 在 CRT 坐标中是同一个 additive 函数 sum c_i h_i，
全部坐标在同一 profile 同时饱和。其 counts=(w_s-s)/q 非负，
最小值0，满足全部 S-ideal inequalities，确是真实可达 rank state。
没有将分别达到的边缘 maximum 假装成 common input。

coarea Q=2*sum_actual_rankcuts M 给全部 N 的 Q(x)<=N(V_*-R_q)。
这里用的是 all-state 方差界；不可把只在 cycle mean 意义成立的
intrinsic energy price 当成 pointwise variance 代进本证明。

### 3. 任意 pointwise 方差界都给 actual-moves 三次势

这一段不依赖 CRT。只要同一 q-retained class 的每个 rank ideal
Var beta<=V_*，就可选任意 H>0，并使用528/529的
Psi=(1/2-(q-2)/(2H))*M+sum centered(beta)^3/(6qH)。
真实 active residue j 的 centered beta 记 c，当前方差记 V。
f-Delta Psi 中的非线性主项是
E|beta_j-beta|/2-(c^2-V)/(2H)。Jensen 给 Eabs<=sqrt(c^2+V)，
而以下平方恒等式使 active c 消失：

\[
 \frac{\sqrt z}{2}-\frac{z}{2H}\le\frac H8,
 \qquad
 \frac H8-\left(\frac{\sqrt z}{2}-\frac{z}{2H}\right)
   =\frac{(2\sqrt z-H)^2}{8H},\qquad z=c^2+V.
 \tag{530.3}
\]

保留真实 ceil error<=q-1 和528.4的精确差分，得到每条真 rank edge
f<=U_V(H)+Delta Psi，其中

\[
 U_V(H)=\frac H8+
       \frac{V_*+(q-1)(q-2)/12}{H}+\frac{3(q-1)}4,
 \qquad
 I(S):=\sup_{N,x\in\operatorname{Fix}(S)}\frac{W_1(x)}N
 \le\sqrt{\frac{V_*+(q-1)(q-2)/12}{2}}+\frac{3(q-1)}4.
 \tag{530.4}
\]

右边取 H 的实数最优值；纯算术模块选 H=ceil sqrt(8[V_*+
(q-1)(q-2)/12])，输出 rational upper，超过最优值至多1/8。
任意 N 的初末 Psi 精确为0，故 bound 没有 endpoint 常数。
另可取既有304 half-genus bound (A-q+1)/4 的 minimum。
minimum 是两种完整上界取小；逐 edge 检验使用的是 U_V(H)，
不能把 half-genus 的较小数直接塞入同一个 cubic edge inequality。

### 4. 真正的 q-step cycle：按 Apéry 物理前沿递增读入

从 a_s=(w_s-s)/q 出发，按 w_s 严格递增的顺序，将每个 residue
增加一次。任何 generator v 的 tight ideal constraint 是
beta_t=beta_s+v，v>0；因此 source 的 w_s 小于 target 的 w_t。
所有非 tight constraints 的 slack 是 q 的正倍数，增加一次不会
违反它；tight 的 target 增加前 source 已增加。故这 q 条边全部
真实保留 S，最后 counts 同加1，normalized state 返回原处。
这也证明一般 retained class 的这个具体 cycle 合法，而非只检查
初始 Apéry state。

记排好的 beta 为 b_0<...<b_(q-1)，
P=sum_(i<j)(b_j-b_i)。其真实 1-pass fee 均价 D 和 rank moment
cycle 的 energy density K_c 可精确写为

\[
 D=\frac1q\left[
       \sum_{i<j}\left\lceil\frac{b_j-b_i}{q}\right\rceil
                  -\frac{q(q-1)}2\right],\qquad
 K_c=V_*+R_q-\frac Pq,\qquad
 \frac P{q^2}-\frac{q-1}{2}\le D\le\frac P{q^2}.
 \tag{530.5}
\]

读到第 j 个 residue 时，自己的 beta 尚未增加，其前面 j 个更小
beta 均已增加 q，每个使其初始 fee 恰减少1，得 D 公式。
energy 公式由真 edge 的 Delta M=b_j-mean(b)-j+(q-1)/2 做有限
加权求和得出。模块以 Fenwick 累计已经读过的 residues，O(q log q)
算真实 fees 和排序，moments 用闭合差分逐步算；不用 exponential 图。

令 B,B' 独立均匀取同一组 w_s。P/q^2=E|B-B'|/2。
B=sum h_i C_i，C_i 是上述独立离散均匀坐标。
每个中心均匀变量的 fourth moment<=3 variance^2，故独立和
Z=B-B' 也满足 EZ^4<=3(EZ^2)^2，且 EZ^2=2V_*。
Hölder 的 L1/L2/L4 插值给 E|Z|>=sqrt(2V_*/3)，Cauchy 给
E|Z|<=sqrt(2V_*)。于是

\[
 I(S)\ge D\ge\max\{0,\sqrt{V_*/6}-(q-1)/2\},\qquad
 V_*+R_q-q\sqrt{V_*/2}\le K_c\le K(S)\le V_*-R_q.
 \tag{530.6}
\]

K(S)=sup Q/N 的 lower 由下面普通有限来源实现，不能只报图上 cycle。
finite scalar 模块对 lower 的 sqrt 作向保守方向的整数舍入。

### 5. 全参数匹配结论与同源有限拼接

因为 h_i/q=1+1/m_i in(1,3/2]，V_*=Theta(q^2 sum m_i^2)，
常数对 k、全部 radices uniform。沿任何 q->infty 的两两互素 radix
family，sum m_i^2->infty，所以 q/sqrt(V_*)->0。
530.4/530.6 因此给真正的正向双费用结论：

\[
 I(S)=\Theta\!\left(q\sqrt{\sum_i m_i^2}\right),\qquad
 K(S)=V_*+O(q\sqrt{V_*}+q^2)\sim V_*.
 \tag{530.7}
\]

moves 是 matching order，不是 matching leading constant；energy
是 matching leading，不能互换这两个结论。
这个特定 Apéry cycle 也不声称是每个 finite q 的 exact optimum：
radices(2,3)、S=<6,9,8> 时 D=10/3、K_c=118/3，而完整独立
rank-graph 证书给真实 intrinsic I=11/3、K=125/3，二者都更大。
这里530.7的 order/leading 声明严格按增长参数范围使用。
这比单纯529 cut-density 的 O(q^2) move price 或 full-box half-genus
O(q sum m_i) 可强得多；模块仍总取已有安全 upper 的较小者。
不是给所有 schedules 的 matching，也不主张此前经典 upper 均被改进。

任意 N，以 a 为初始 ideal，T=max a_s=floor(A/q)：最大 w=A 的
residue 上达到这个 counts height。先按位置读完初始 ideal，再重复
ell=max(0,floor(N/q)-T) 个上面的真 q-cycles，余下空位按位置
填秩。N<qT 时用递增来源。全部位置在0..N-1，全部 rank prefixes
都持有 S，尾部包含 N mod q；来源 X_N 同时满足

\[
 (N-q(T+1))_+D\le\ell qD\le W_1(X_N)\le N U,
 \quad
 (N-q(T+1))_+K_c\le\ell qK_c\le Q(X_N)\le N(V_*-R_q),
 \quad q(T+1)\le A+q.
 \tag{530.8}
\]

这里若 K_c 的粗解析 lower 为负，只使用真实非负 K_c，
不把负 lower 当成正证书。同时 q->infty 且 N/(A+q)->infty 时，X_N 实现上述
finite moves matching order 和 finite Q leading；桥费用显式为
O(q sum m_i)，不免费丢掉。来源两个费用来自同一个输入/同一 cycle。

### 6. 原始取得前缀的每个阶段，究竟取得了哪个 divisor 类

现在执行真实固定 P=(q,h_1,...,h_k)，>=N 空趟删除。
第 j 个 h 完成后，置 q_j=product_(i<=j)m_i、d_j=q/q_j。
同一真实输出的每条 d_j-chain 持有 quotient generators

\[
 \left(\frac q{d_j},\frac{h_1}{d_j},\ldots,\frac{h_j}{d_j}\right)
   =\left(q_j,q_j+\frac{q_j}{m_1},\ldots,
                      q_j+\frac{q_j}{m_j}\right).
 \tag{530.9}
\]

所以530全部 variance/moves/energy 界可应用到实际 prefix 当时取得的
这个 quotient class。j<k 时全局 gcd=d_j，不能假装已经有 cofinite
global class；只在每个真 d_j atom 内声明预算。不同 atom 的原始
numeric ranks 可任意交错，proof 只在各自局部秩上进行。
从 j 到 j+1 的 h_(j+1) 会混合原 d_j atoms，局部预算可能再生，
其费用继续付在真实 pass 中，不能把530.9逐行相减当作全局摊还。

为明确没有漏掉获取费，给任意 N 的完整合法 word (P,1)。
对每个 prefix gap v，令 N=vL+t，标准 chain cap 为
t*binom(L+1,2)+(v-t)*binom(L,2)。其和记 B_acq；scans 为整条
word 的 sum(N-v)。于是一个完全付清的 all-input bound 是

\[
 W_{P,1}\le B_{\rm acq}+NU,\qquad
 C_{P,1}\le B_{\rm acq}+NU+B_{\rm scans},\qquad
 \mathrm{TOTAL}_{P,1}\le2B_{\rm acq}+2NU+2B_{\rm scans}.
 \tag{530.10}
\]

这是一条实际 fixed sorter 的合法完整上界，不声称其取得费用已优于
Pratt。对于上面 X_N，P 真0moves但 C=scans 全付，故 lower 也能接在
同一真实原始输入的已付前缀之后。N=1空 word；实际 gaps均<N。
若给 P 接任意后续 Q，可复用529 ordinary inversion 的一次预算，
但 Q 的 scans、prefix B_acq 和跨 d_j 交通照付。

### 7. 复现与边界

pure module scratch_root_crt_tensor_rank_budget.py 提供 O(k) scalar
界、显式 Apéry/真 q-cycle、同源有限来源、逐级 prefix atom profiles
与完整 acquisition/scan 上界。没有未知 suffix optimizer；展开预算
不足返回 UNKNOWN 且不输出 partial input/cycle。

新 verifier 独立检查 cycle-variance simplex 顶点与 tensorization，
完整小实际模型的全部 rank states/edges、CRT Apéry 等式/coin DP、
fourth-moment inequality、普通有限来源的真实 W/Q、逐次数值 rank
span、nonmultiple N、原始 prefix stages 的 d_j atoms 和比较 scans。
一般定理来自530.2--530.6的全参数代数/不等式；有限测试不替代证明。

新 verifier terminal exit0（13.3秒）：1 个 all-parameter Jensen square，
200 个离散 uniform fourth moments、765 个 exact circle simplex
variance cases；6 个完整 actual models（2 个 composite radix），
1515 个全部 rankstates/5126 条全部真实 edges；17 个 real Apéry cycles，
866 条逐条合法 cycle edges 与866个独立 coin-DP Apéry 值，17 个
sum fourth-moment checks；2 个有限 cycle 非最优的 exact global
calibrations。88 个普通有限同源来源（87 个 nonmultiple、30 个非空
cycles）及其逐次真实 rankspan/coarea 和 paid fixed-point prefix；
46233 个原始 permutations、138699 条完全付费的实际完整 sorting words；
48 条随机原始 prefix histories、956 个实际 local atom states；
6 个不建 q 数组的 scalar cases，最大 modulus730bits；1个同样大参数
small-N来源无需展开q的分支；4个UNKNOWN无partialwitness、5个非法参数拒绝。

| frozen file | sha256 |
|---|---|
| scratch_root_crt_tensor_rank_budget.py | b7b7266ded4e2594a73ef8963be7c03e2b6c8e75fd818b83e525b6050ba4f863 |
| verify_root_crt_tensor_rank_budget.py | 3b074096fd2fc07bc0085d21dbb617393bce256b26a887f50e23f1ccd048c10d |
| scratch-root-crt-tensor-rank-budget-audit.json | c568a2ab0c557af2fe876a85fac8c5de966f2735156ea49ecef93b37e13b95ed |
