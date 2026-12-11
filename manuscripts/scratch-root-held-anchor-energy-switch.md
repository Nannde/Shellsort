# §533 持有 anchor 的精确有限能量包络与 lcm frame 切换：gcd 坍缩后继续使用旧约束

2026-10-16，root 独立续推532。正向结论包括：任意有限 N 的
m-sorted 输入最大 squared displacement Q 的精确公式/普通极值来源；
任意 held anchor 对局部 rank energy 的 sharp cap；任意固定 word
沿全部 retained closure 的带实付切换 frame 证书。运行 gap 不依赖
输入，frame 只选择证明坐标，不增删实际算法 passes。
新增未 Lean/外部审阅，不主张凸重排、链调度、CRT 或DP首创。
完整 ALL-schedule 最优 matching 仍未完成，goal ACTIVE。

### 1. 不等长旧链的正确极值是按位置均值排序

记 Q_m^*(N)=max_(x m-sorted) sum_i(i-x_i)^2。把按 numeric ranks
递增读入的物理位置视为单位时间 jobs，weight 为物理位置 i。
每个 m-chain 内 jobs 必按其递增物理位置先后。由于 sum x_i^2
固定，最大 Q 等价于最小 sum_i i*x_i。

取剩余链中平均 weight 最高的一条 A，把全部 A-jobs 提到前面，
保持每条链内部和其它 jobs 的相对次序。对另一条 increasing chain B，
被跨过的 pairs 是 B_j 原本在 A_i 前面的那些 pairs。每个 A_i 被跨过
的 B 个数随 i 不减，所以这些 pairs 上 A-weight 的平均至少为
whole-A mean；每个 B_j 后面的 A 个数随 j 不增，所以 B-weight 的
平均至多 whole-B mean。Chebyshev 对两个单调序列给这两条结论。
A-mean>=B-mean，故提块的目标变化 sum_cross(w_B-w_A)<=0。
移出 A 后归纳，得到一个最优解由整个 chain blocks 组成，按平均
物理位置递减排，块内顺序不变。

链 r 长度 n_r，centroid mu_r=r+m(n_r-1)/2。先将高 centroid 的
chain 赋较低连续 numeric ranks，就得到真实普通极值来源。
这证明的是所有 linear extensions 的 maximum，而不只是 block 中优化。

### 2. 全部 N,m 的 O(1) exact arithmetic 公式

写 N=m a+b，0<=b<m。较早 b 条链长 a+1，其余长 a。
centroid 除共同常数后为 r+(m/2)1_(r<b)。先以 residue 倒序
block 输入为基线，其 Q 记 Q_rb。对 r<b<=s，若 s-r<m/2，
centroid 排序把 long chain r 提到 short chain s 前，Q 增加
a(a+1)[m-2(s-r)]；其它 pairs 不变。因此

\[
 Q_m^*(N)=Q_{\rm rb}
       +a(a+1)\sum_{\delta=1}^{h}(m-2\delta)\min(\delta,b,m-b),
 \qquad h=\lfloor(m-1)/2\rfloor.
 \tag{533.1}
\]

因为这些 delta<m/2，cross-boundary distance为delta的pairs数
恰 min(delta,b,m-b)。这把全部不等长边界显式付清；无需padding。
令 u=min(b,m-b)、v=min(u,h)，S1(t)=t(t+1)/2、
S2(t)=t(t+1)(2t+1)/6，则修正和精确为

\[
 mS_1(v)-2S_2(v)
   +u\{m(h-v)-2[S_1(h)-S_1(v)]\}.
 \tag{533.2}
\]

Q_rb也只有两个二次幂和。定义 G(n,A,B;s,t) 为
n sum_(r=s)^(t-1)(Ar+B)^2 +2(m-1)binom(n,2)sum(Ar+B)
 +(m-1)^2*n(n-1)(2n-1)(t-s)/6。用 sum r、sum r^2 的有限公式，

\[
 Q_{\rm rb}=G(a+1,a+2,-a(m-1)-b+1;0,b)
              +G(a,a+1,-a(m-1);b,m).
 \tag{533.3}
\]

所以给定 N,m 后无需遍历 m residues，O(1) exact arithmetic 可算。
bit complexity另计。m=1结果0，m>=N时精确等于普通全逆序的
N(N^2-1)/3，N=0为0，均由同一公式处理。
显式极值输入只需遍历 min(m,N) 个非空 chains。

### 3. 任意 held anchor 的 sharp local-rank energy cap

沿532定义 E_e=(e/2)sum Q_local。若实际已持 q-order、e|q，
每条 e-chain 的局部秩排列真 m=q/e-sorted。写 N=eL+t，则

\[
 \max_{x\in\operatorname{Fix}(q)}E_e(x)
   =\Phi(N,q,e):=\frac e2
       [tQ_{q/e}^*(L+1)+(e-t)Q_{q/e}^*(L)].
 \tag{533.4}
\]

upper用实际不等长链；lower在每条 e-chain 放上述极值来源，再给
不同 e-chains 分离的连续全局 rank blocks，所有 q-order 同时保留。
这是 conditional maximum，尚未支付取得 q 的 prefix，不能当免费初值。

对固定 word checkpoint t，S_t是实际 prefix 的 positive additive
closure，截断到1,...,N-1。全部 retained orders 由真实 pass 保序取得。
定义安全包络

\[
 \overline E_e(t)=\min\left\{C_e(N),
       \min_{\substack{q\in S_t\\e\mid q}}\Phi(N,q,e)\right\}.
 \tag{533.5}
\]

C_e为532的全输入 cap；e>=N时0。>=N的vacuous orders由该baseline
覆盖，不执行它们。多个 held q 取minimum是有效upper，不声称全部
交集约束的exact maximum。即使 running gcd早已1，旧 q 仍在 S_t，
所以这条包络没有随gcd坍缩丢掉已付约束。530的更强jointclass预算
也可作为另一个已证upper加入，但本节实现只用533.5。

### 4. 任意合法 proof frame 的实际动作等式

word g_1,...,g_T预先固定。每趟选分析frame e_t|g_t，可完全不同于
running gcd；不改变任何实际 pass。由于本趟不离开 e_t atoms，
用实际局部 rank-span excess X_t>=0有

\[
 W=\frac{E_{e_1}(x_0)}{g_1}-\frac{E_{e_T}(x_T)}{g_T}
    +\sum_{t<T}\left[
        \frac{E_{e_{t+1}}(x_t)}{g_{t+1}}-
        \frac{E_{e_t}(x_t)}{g_t}\right]-\sum_tX_t.
 \tag{533.6}
\]

全部 switch terms 用同一个真实 checkpoint x_t，不重置 input。
terminal和negative switch是实际退款；取upper时可保守丢掉，但
不能将它们先当已付购买又重复退款。

### 5. lcm 交集只返价一次，frame switch 有具体安全上界

在checkpoint t，旧frame e、新frame f，价格 alpha=1/g_t、
beta=1/g_(t+1)，令 l=lcm(e,f)。532的非负 R 给精确分解

\[
 \beta E_f-\alpha E_e
  =(\beta-\alpha)E_l+\beta R_{f,l}-\alpha R_{e,l}.
 \tag{533.7}
\]

共享 fine intersection E_l 只重新计价一次。用532共同reserve上界
及533.5，R_(f,l)<=min(C_f-C_l,barE_f)，因此该switch有确定upper

\[
 T_t(e,f)=\min\left\{\beta\overline E_f,
       (\beta-\alpha)_+\overline E_l
       +\beta\min(C_f-C_l,\overline E_f)\right\}.
 \tag{533.8}
\]

所有量只依固定word/N，不依realized input。nested refinement且
新价格不增加时upper可为0；若某frame本身已held，其energy真0。
更一般的实际negative switches仍须由533.6保留，不把0 upper说成
实际免费取得新的 orders。

### 6. 一个可复现的固定 word 全输入证书

在第t趟以全部divisors e|g_t为有限proof states，初价
V_1(e)=C_e/g_1，转换

\[
 V_{t+1}(f)=\min_{e\mid g_t}[V_t(e)+T_t(e,f)],\qquad
 B_{\rm frame}=\min_{f\mid g_T}V_T(f),\qquad W\le B_{\rm frame}.
 \tag{533.9}
\]

从533.6丢掉nonnegative terminal/excess、以安全upper定价switch，
得到每条proofpath有效；minimizing这些已证relaxations仍是all-input
upper。它不是最坏运行费的exact optimizer，也不是选更有利的实际
gap word。保留真实S_t closure的更新、所有prefix acquisition与扫描。

另外进入本趟时任意held q使每条 g-chain真 m=q/gcd(q,g)-sorted，
故531的exact unweighted chain cap U_m(N,g)仍可用。实现最后取
B_frame、这些逐passupper之和、globalInv cap的minimum。C<=W+Bscan、
TOTAL<=2W+2Bscan，Bscan=sum(N-g_t)。N1/emptyword为0；所有执行gaps<N。

有限正向例子 N12、word(5,8,4,6,9,1)，533的proof frame path为
(5,8,4,6,1,1)。runninggcd默认从N开始在首gap5已经为1，后续仍
使用held8等约束。B_frame=168，结合held-pass bounds给所有原始输入
W<=56；532原通用certificate给66。是证书数值变小，非声称真实max=56，
也不声称渐近阶已改善。

### 7. proof boundary 与复现

本轮还检验过未注册candidate：local L_d 的positive birth由单个
H_(d,1)clockloss付款。N<=8穷举未反例，但N24真实x
(18,0,13,2,6,8,1,9,3,16,4,14,7,21,12,11,23,22,17,5,20,10,19,15)，
d4、完整g11使localhalfQ增长3而clock仅降2。该candidate已拒绝，
不把小值证据当全参数证明。最终positive结果使用上述独立的
centroid极值证明与实付lcm frame switches，不依赖该candidate。

pure module scratch_root_held_anchor_energy_switch.py：O(1)最大Q scalar、
普通centroidattainer、sharpheldanchorcap、有限retained-frame DP。
DP明确限制N、wordlength和work；超限UNKNOWN无partialbound。
它在有限certificate space里优化分析，不是一个隐藏的futurecostoracle。
新 verifier全排列核maxQ、独立blockorders、实际switch equality、
普通insertion histories、已持closure及framepath付款。
全部参数 proof在533.1--533.8，finite核验审实现。主目标仍需证明
成长schedule的这些upper/退款达到匹配渐近阶，不能把有限DP当最终答案。

新 verifier terminal exit0：46233 个原始排列中的136329个 held-anchor
inputs、44个完整 all-input maxQ tables；4040个显式 centroid block
极值来源、36550个独立 whole-block orders；52209个 conditional
local energy checks、96个普通 simultaneous attainers；6984个 signed
lcm switch identities；330个固定word证明路径、990条独立普通实际
histories、2541个持久anchor转换；1个严格有限证书改进56<66。
另保留上述未注册single-clock candidate的birth3/loss2校准；
3个N到2^10000的O(1)exact scalar cases、3个UNKNOWN无partialcertificate、
4个非法声明拒绝。实际insertion用savedkey/rightshifts独立执行。

| frozen file | sha256 |
|---|---|
| scratch_root_held_anchor_energy_switch.py | cf0ec9007b34a3eca44a89ab8c4719e3dbacbe245b2b4d9d2207ec1cfa5a686e |
| verify_root_held_anchor_energy_switch.py | bc0c53baec85e4ea69ed7a07e209dd9abfb302338039aa3b88b7bac0585ab182 |
| scratch-root-held-anchor-energy-switch-audit.json | b68057c6cdcc00cec0beba1e4e3956dc9f51f1218ce6292d1a7e1cc7676d83d1 |
