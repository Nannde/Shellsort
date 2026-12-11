# §523 相邻秩相容性强制genus退款：整输入Green上界、actual Abel付款与sharp双链族

2026-10-16。Root独立续522。这里不将单个core的最大moment当作
同一input全部rankcuts可同时取得。证明合法相邻rank states有
额外genus级松弛，由此给全部N/全部真实S-held输入的显式能量
上界和逐项非负余量；沿完整word作Abel求和时一次支付并保留
所有退款。另有全参数sharp双链来源与实际rank-energy graph。
新未Lean，无首创声明，主ALL-schedule matching仍ACTIVE。

### 1. 同一输入的合法相邻rankcut，而非两个独立极大值

S为真实held cofinite semigroup，固定q in S，Apéry为w_r，w0=0。
沿用522的binary moment M、Green上界G_q(S)和非负R_S(a)。
半群genus记gamma(S)，按每个residue的孔洞数直接求和，有

\[
 \gamma(S)=\frac1q\sum_{d<q}w_d-\frac{q-1}{2},\qquad
 \mathcal E_q(S):=2\mathcal G_q(S)-\gamma(S).
 \tag{523.1}
\]

取真实相邻rankcut a→a+e_z，两端均持S。先不减common minimum；
moment与所有边界差不受normalize影响。写b_r=r+qa_r，b'_z=b_z+q，
其余b不变。对每个r≠z令d=z-r modq，U=w_d、V=w_-d、
x=b_z-b_r。前后两端同时合法，给**更窄的同一interval**
-V<=x<=U-q。这是额外相容性，不能只用两个孤立states的边界。

记f_(U,V)(x)=(U-x)(V+x)。恰有

\[
 f_{U,V}(x)+f_{U,V}(x+q)
   =q(U+V-q)+2(x+V)(U-q-x),\qquad
 (x+V)(U-q-x)\ge0.
 \tag{523.2}
\]

522.3的R(a)+R(a+e_z)中，每个incident unordered pair计两个
方向。把523.2的第一项对r≠z相加，恰为gamma(S)。其余所有
untouched directed pairs在两端的乘积仍非负。因此

\[
 M(a)+M(a+e_z)+\zeta_S(a,z)=\mathcal E_q(S),\qquad
 \zeta_S(a,z)=
 \frac1{4q^2}\sum_{\substack{r,s<q\\r,s\ne z}}
       [f_{w_{s-r},w_{r-s}}(b_s-b_r)
         +f_{w_{s-r},w_{r-s}}(b'_s-b'_r)]
 +\frac1{q^2}\sum_{r\ne z}
       (b_z-b_r+w_{r-z})(w_{z-r}-q-b_z+b_r)\ge0.
 \tag{523.3}
\]

这给每条合法rank edge的统一upper，系数只由同一S的Apéry求出。
非负各项使用同一edge实际边界，未把不同positions/ranks的极值
硬拼；也没允许每一步重选同图numeric ranks。

### 2. 全部N的整输入能量恒等与共同退款

普通长度N的互异rank input x持S，Q(x)=sum_i(i-x_i)^2。
逐rank揭示LOW ideal，M0=MN=0，Q=2sum_(tau1..N-1)M_tau。
将523.3沿这条**完整共同rankpath**的N条边相加，得到

\[
 \boxed{\quad Q(x)+\mathcal Z_S(x)=N\mathcal E_q(S),\qquad
 \mathcal Z_S(x):=\sum_{\tau=0}^{N-1}
                       \zeta_S(a_\tau,z_\tau)\ge0,\qquad
 Q(x)\le N[2\mathcal G_q(S)-\gamma(S)].\quad}
 \tag{523.4}
\]

Z有523.3的逐项非负表示，也可直接用N E-Q在O(N+q)算术操作
求值，前提Apéry已知。相邻edge相容性强迫这笔共同退款；它不
是假定某个平均INPUT law。相比逐rank独立upper2(N-1)G，在
N gamma>2G时严格更小；其他尺寸可取两者的minimum，不声称
对每个短N都严格改善。取得S的prefix成本仍另外完整付款。

### 3. 加入实际gap时结构价单调；slack变化保持signed

真实完整g-pass将S扩成S'=S+gN，旧q继续held。522.5给w'<=w。
对所有d≠0，w_d,w'_d>=1，直接改写523.1的差为

\[
 \mathcal E_q(S)-\mathcal E_q(S')
  =\frac1{2q}\sum_{d=1}^{q-1}
       [(w_d-1)(w_{-d}-1)-(w'_d-1)(w'_{-d}-1)]\ge0,
 \qquad
 Q(x)-Q(F_gx)=N[\mathcal E_q(S)-\mathcal E_q(S')]
                    +\mathcal Z_{S'}(F_gx)-\mathcal Z_S(x).
 \tag{523.5}
\]

q1时各项0，仍成立。与522一样，实际Z不必单调；不能删掉其
有符号变化后把结构降价叫作actual耗散lower。Apéry更新仍是
固定旧q的2q次relaxation，此处只增加O(q)重算E。
若换q，Q不变但E/Z表示改变；没有免费跨表示望远镜。

### 4. 任意顺序/重复word的完整Abel等式

固定ordinary x0、输入无关合法word(g0,...,g_(T-1))，actual
states x_t，真实retained classes S_t。记E_t=E_q(S_t)、
Z_t=Z_(S_t)(x_t)。取a_t=max_(u<=t)1/g_u，是已知word决定的
非降price；若gaps本就非增则a_t=1/g_t。
沿504真实rankspan excess身份，定义
D_t=Q_t-Q_(t+1)>=0、X_t=H_(g_t,1)(x_t)>=0，
以及reordering退款J=sum_t(a_t-1/g_t)D_t/2>=0。
把523.5乘a_t/2后逐项Abel求和，严格得到

\[
 \boxed{\quad
 W_{\rm word}(x_0)=\frac N2\sum_{t<T}a_t(E_t-E_{t+1})
      +\frac{a_{T-1}}2Z_T-\frac{a_0}2Z_0
      -\frac12\sum_{t=1}^{T-1}(a_t-a_{t-1})Z_t
      -J-\sum_{t<T}X_t.\quad}
 \tag{523.6}
\]

这是exact ledger，不是把结构费用和另一个worst input的退款
拼合。保留同一input的初始相容性、涨价时剩余slack、实际
rank-excess、非单调gap的额外price退款；不终止在sorted时的
terminal Z项也必须保留。所有退款只按该真实轨道计算。

若S_T含1，则E_T=Z_T=0；特别最后接实际gap1时如此。由全部
退款非负可得完整确定性upper及comparison transfer

\[
 W_{\rm word}(x_0)\le\frac N2\sum_{t<T}a_t(E_t-E_{t+1}),\qquad
 T_{\rm word}:=W+C+B\le2W+2\sum_{t<T}(N-g_t),
 \quad B=\sum_{t<T}(N-g_t).
 \tag{523.7}
\]

若前置真实P取得S0，则总费用加回T_P；若取S0={0}union[N,infty)，
其全部orders对原N输入vacuous，可从空prefix使用旧q=N表示。
由此523.6可直接用于ALL合法fullword，而非仅有条件小像。
但丢掉退款后的结构价通常仍过大：本节没有宣称523.7对某个
family达到新matching阶。要改善主上界应保留并共同量化退款，
不是将这个结构functional自行改名为最优运行费。

例：x=(0,2,1,3,4)，已持<2,3>，word(4,3,2,1)。真实W1。
结构项5/2，初始slack退款3/8，price-release退款9/8，J/excess0，
精确5/2-3/8-9/8=1。整个例子使用同一input，没有逐阶段重选。

### 5. 全参数sharp校准：两条residue链真正约束所有ranks

S=<2,2k+1>，k>=1，q2，w=(0,2k+1)。已有522单core最大
G=k(k+1)/2，而gamma=k。因此523.4给**全部N/全部此入口**
Q<=Nk²。下面ordinary来源证明其leading sharp：取任意N>=4k，
raw y_i=i+k for even i，y_i=i-k for odd i，并将全部raw值
严格rank正规化为x。两组raw值的parity相反，故无重复。
y_(i+2)-y_i=2；2k+1步的增量根据parity为1或4k+1，均正，
因此x真持2和2k+1全部orders。

在2k<=i<N-2k的bulk，y_i位于两条AP都有完整密度的区间，
直接数两个parity AP的元素，rank(y_i)=y_i，故|i-x_i|=k。
于是有整个无限族

\[
 (N-4k)k^2\le Q(x)\le Nk^2,\qquad
 \sup_{x\in\operatorname{Fix}(2,2k+1)\cap S_N}Q(x)
       =Nk^2+O(k^3)\quad(N\ge4k).
 \tag{523.8}
\]

这里O(k³)统一显式可取4k³，既适用fixed k，也适用k=o(N)。
这是整输入平方位移能量的matching leading定理，不是已取得
该类prefix的免费upper，也不是moves/comparisons的最终matching。
该输入族及单core最大值都未替代真实sorting suffix付款。

### 6. 实际rank-energy graph：更精细的共同路径预算

复用430完整rank automaton，边u→v赋weight M(v)；所有state/
background和terminal phase保持。则对于所有finite N，max
sum_(tau1..N-1)M_tau为从0走N步到terminal e^(Nmodq)的max-plus
weight（最后一条edge的M=0）。因此恰给ALL-entry最大Q/2，
不是sum各rank独立max。

令rho_E为此图最大cycle mean；其all-edge有理dual H可由430
相同算法证，设其振幅osc(H)。所有有限path直接给

\[
 \max_{x\in\operatorname{Fix}(S)\cap S_N}Q(x)
    \le2\rho_E(N-1)+2\operatorname{osc}(H),\qquad
 2\rho_E\le\mathcal E_q(S),\qquad
 \max_xQ(x)=2\rho_E N+O_S(1)\quad\text{固定 }S.
 \tag{523.9}
\]

最后式lower由真实tightcycle、0到该cycle再到terminal的固定
bridges及0处q-rootcycle填补剩余长度得到；所有cycle长度为q倍，
各terminal residue可分别选固定bridge。O_S(1)可能很大，不能在
growing S_N时免费当常数；有限DP/边dual才是实际N的证据。
这仅将既有精确rankpath接口接到joint energy，不声明新的
一般max-plus工具，也不假设criticalcycle只有q条边。

例如S=<4,5>，G15，closed式E24，真实energycycle rho_E10，
故Q leading20N而非独立core上界30N；S=<6,10,15>无互素
generator pair，G195/2、E180、rho_E275/6，joint Q leading
275N/3。后者cycle证仅对这个固定S，未从它外推全部多生成元。

### 7. 证明/验证边界与接续

新模块只读复用冻结算法，不写文件。先前未登记验证草稿曾误用
key值作residue且逐input重复cycle求解，已停止该进程并整体
修正检查器；没有用那次草稿输出登记任何结论。最终独立检查
均使用物理positions，并直接核Q=sum(i-x_i)²。

10485合法edge非负产品、953个100bit common LOW行平移，
10完整energygraphs/cycle dual、120finite DP，56个独立完整
ordinary枚举max，21055真实retained inputs，726逐edge-slack
ledger；不是只核一个source或只核所报attainer。

200真实已付prefix完整word账、1104同input全rank运输，含100
降序suffix，200个正初始相容性退款、191个正release、4个正
reorder退款；另30个incomplete word全部保留非零terminal项。
另96个完全vacuous初始S_N上的原始input/任意word完整账，
其中90个有实际正rank-excess退款；未把已排序条件当免费prefix。
7000结构E单调更新、13个100bit高度history、90个sharp族参数，
4个真UNKNOWN无partial value。最后verifier8秒exit0。
有限检查不替代523.1–9的全尺寸推导，新增未Lean/无优先权声明。

下一步需把这些rank×residue非负slack接入跨scale occupation
与503–505共享exactlag clocks，得到同一预选schedule下的
结构付款减退款的matching量级。当前还没有这样的全schedule
uniform估计，也没有完成最优复杂度目标。主goal保持ACTIVE，
次519项目内结论保持；INPUT与WORD随机性继续分开。

| verifier/source | SHA-256 |
|---|---|
| scratch_root_energy_cycle_green.py | 0dcfd50a968c168b50075c5030a6c639cd4469b01162047359bcb97c0bf1d380 |
| verify_root_energy_cycle_green.py | 03e72f2eea9ec7ddb27dac79a81a20adf4e84f42fffa401ffb9dd8c12d5309f3 |
| scratch-root-energy-cycle-green-audit.json | 420a2960af5da2d9aaa424f95b97d9e7c06270516885304555fd3d38fff22825 |
