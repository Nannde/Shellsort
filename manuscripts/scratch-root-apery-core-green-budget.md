# §522 phase-free core覆盖、Apéry–Green显式储备与可降序执行的确定性共同后缀

2026-10-16。Root独立续521。正向推进是：将共同moment状态商去
恰好q个LOW-prefix相位，以bad-core hitting代替巨大整数power势，
得到每个温度阶段任意顺序均可、整体可严格递减执行的确定后缀。
同时给不枚举完整状态的Apéry二次预算、线性时间更新和同一实际
轨道的精确slack运输。不是最终matching，也没有新的主worst阶。
所有actual prefix、最终1、comparisons/scans继续实付。新未Lean。

### 1. binary moment正是经典core partition的size；只商moment，不商marked费用

LOW set B={b1<...<bt}的M=sum b_i-t(t-1)/2，是partition
lambda_i=b_(t-i+1)-(t-i)的size。删除完整leading LOW prefix并
将剩余tail左移，不改变partition；canonical beta-set不含0。
持有gap s等价B对减s向下封闭。canonical B因不含0，不含S的
任何正元素，恰是数值半群孔洞poset的order ideal；这就是经典
simultaneous S-core partition。完整g-pass按每个g-residue将LOW
压到链首，是该partition的g-core operation。

这里的beta-set/abacus解释与双生成元最大size不是本节首创。
原作者论文[Olsson–Stanton, Block inclusions and cores of partitions,
Lemma2.1–2.3、Theorem4.1](https://web.math.ku.dk/~olsson/manus/OS-inclusions8.pdf)
给出相关经典结果；以下给所用界的自足推导，新的研究用途是
实际Shellsort共同入口、阶段覆盖和费用运输接口。Report01保序
继续作为实际pass依据，不从其它core文献推断额外模型性质。

旧q为S任意正成员。V_S(q)为430的完整normalized q-prefix states，
a>=0,min a0。删除首个HIGH以前的LOW，恰给一个canonical core。
反过来在任何canonical core前加d个LOW并右移，d=0,...,q-1，
恰得其q个不同normalized states；再加q行只改common offset。
因此

\[
 |V_S(q)|=q\,|\mathcal C_S|,\qquad
 M(a)=|\lambda(a)|,\qquad
 \lambda(\phi_g(a))=\operatorname{core}_g(\lambda(a)).
 \tag{522.1}
\]

具体O(q)规范化：先减min a；令d为首个a_d=0的位置，再取
c_r=a_((r+d)modq)-floor((r+d)/q)。其c0=0，是canonical counts。
不用展开a的高度。完整g-pass与任意长度的leading LOW prefix
平移交换，所以g-active与moment更新均不依这q个相位。

这只是moment状态的精确商。实际rankpath的eligible next residue、
marked-key W及early failed comparisons仍可能依相位/common offset；
不得把430完整weighted rank automaton或comparison graph免费商掉。

### 2. 同一Apéry距离的二次Green上界及非负逐项slack

S cofinite，w_r是其模q的Apéry向量，w0=0。对真实S-held state a，
令b_r=r+qa_r，bar b=q^{-1}sum b_r。直接展开521.1得

\[
 M(a)=\frac1{2q}\sum_{r<q}(b_r-\bar b)^2-
              \frac{q^2-1}{24},\qquad
 -w_{-d}\le\Delta_{r,d}:=b_{r+d}-b_r\le w_d.
 \tag{522.2}
\]

下标均模q。第二式由同一held semigroup的正、反两个路径给出。
固定d时sum_r Delta=0，且sum_(d,r) Delta²=2q sum_r(b_r-bar b)²。
展开非负乘积(w_d-Delta)(w_-d+Delta)，得精确等式

\[
 \boxed{\quad M(a)+R_S(a)=\mathcal G_q(S),\quad
 \mathcal G_q(S):=\frac1{4q}\sum_{d<q}w_dw_{-d}
                         -\frac{q^2-1}{24},\quad
 R_S(a):=\frac1{4q^2}\sum_{d,r<q}
                 (w_d-\Delta_{r,d})(w_{-d}+\Delta_{r,d})\ge0.\quad}
 \tag{522.3}
\]

这给全部states共同M<=G，求G只需q个Apéry entries，不枚举V。
对一般多生成元G只为upper。例如<6,10,15>有259个cores，
max M60而G=195/2；<4,6,9>有17cores，max M14而G=37/2。
非负逐项slack保留了独立pair距离upper的相容性损失。

若S=<q,r>且gcd(q,r)=1，w_(kr modq)=kr，0<=k<q。逐项计算
sum w_dw_-d，并取b=w这个真实ideal；其每个Delta恰在对应
两个端点中，R0，故

\[
 \max_{a\in V_{\langle q,r\rangle}(q)}M(a)
  =\mathcal G_q(\langle q,r\rangle)
  =\frac{(q^2-1)(r^2-1)}{24}.
 \tag{522.4}
\]

这是上述经典Olsson–Stanton maximal-core size公式在当前binary
moment语义中的复现，不声称新的最大partition定理。这里b=w
对应a_s=(w_s-s)/q，满足全部retained constraints，真实可取到。
一般多生成元不保证b=w达到max，也不保证G sharp。

### 3. 加入真实gap的O(q)更新与同一input的slack运输

真实执行g后S'=S+gN，保持同一个旧q。令e=gcd(q,g)，则

\[
 w'_r=\min_{0\le k<q/e}\{kg+w_{r-kg}\},\qquad
 \mathcal G_q(S')\le\mathcal G_q(S).
 \tag{522.5}
\]

因为(q/e)g是q的正倍数，更多g系数可以归到原S。将模q的g-step
分成e个有向cycle，边权g；任何最短path最多q/e-1条边。
按每个cycle顺序做两圈relaxation，恰2q次edge操作即得到全部
minimum，无须枚举系数k或a_r高度。重算G再O(q)算术操作。
最初Apéry可Dijkstra求；大整数bit工作另计，不声称unit-bit成本。

每个真实rankcut沿完整g-pass从a到a'，522.3给

\[
 M(a)-M(a')=\mathcal G_q(S)-\mathcal G_q(S')+
                                  R_{S'}(a')-R_S(a),\qquad
 \frac{Q(x)-Q(F_gx)}2=(N-1)[\mathcal G_q(S)-\mathcal G_q(S')]
                    +\mathscr R_{S'}(F_gx)-\mathscr R_S(x),
 \quad\mathscr R_S(x)=\sum_{\tau=1}^{N-1}R_S(a_\tau).
 \tag{522.6}
\]

全部ranks在同一ordinary input、同一完整pass上相加；common
offset不影响M/R。slack本身会下降，不能把结构G下降直接当actual
费用下界，亦不能删除有符号运输项。此式用于对接真实Green/
Abel账，而非把独立pair maxima拼成实际总成本。

### 4. bad-core cover：每个超标core被常比例候选真正击中

固定温度h>=3，G_h为全部odd g in[h,2h)。当前实际retained
class的全部cores为C。取绝对阈值K=2^61=2*2^50/(1/1024)，
bad set D_h={lambda in C:|lambda|>Kh²}。518的同binary drift
及Mnext<=M给每个bad core

\[
 \Pr_{g\sim\operatorname{Unif}(G_h)}
       [\operatorname{core}_g(\lambda)\ne\lambda]
 \ge\frac{M-\mathbb E M_{\rm next}}{M}
 \ge\frac1{1024}-\frac{2^{50}h^2}{M}>\frac1{2048}.
 \tag{522.7}
\]

为使用518，可以添足够长HIGH tail使所有候选合法，LOW output
和moment完全不变；这只是精确binary表示，不是额外物理排序。
g击中某core等价该canonical beta-set不持g-order，是精确算术
predicate，无需模拟更新大高度或计算M的高次幂。

贪心选击中当前bad cores数最多的第一个g，删除被击中的bad
cores，直到空。每步删比例>1/2048；设m_j=|D_h|，m_j0时不做
pass，否则b_j=bitlength(m_j)，有

\[
 |A_h|\le2048b_j,\qquad
 \mathcal C_{S+\langle A_h\rangle}
   =\{\lambda\in\mathcal C_S:\lambda\text{ held every }g\in A_h\},
 \qquad \max_{\lambda\in\mathcal C_{S+\langle A_h\rangle}}|\lambda|
                 \le Kh^2.
 \tag{522.8}
\]

因(1-1/2048)^2048<1/2，m_j*2^{-b_j}<1，整数剩余数必0。
已选gap对所有剩余cores都inert，不能重复被选。精确image等于
共同held class由433的实际retraction/fixedpoints保证。

关键是覆盖只依support：**A_h的每一种执行顺序都达到同一
完整入口类的max moment结论。** 不是声称同一输入的中间state、
moves或最终binary输出在所有顺序下相同。费用upper另用下面
同一stage入口的moment上限，故任意顺序均被支付。

### 5. 全温度拼接成严格递减后缀，全部N与actual TOTAL

conductor c<=1入口已排序；否则h0=max(3,ceil(c/2))。初始binary
inversion spans<c，混合区长<=c，故max M<=floor(c²/4)<=h0²。
每次完成上述cover，令hnext=max(3,ceil(h/2))。前一阶段max
M<=Kh²给下一入口max<=4K*hnext²；阶段内任意pass使M不增。
每个A_h按数值降序执行，最后接真实gap1。

除h4降到3的末端特例外，相邻band至多在前一h为奇数时共享
端点h；末端特例的共同候选只有5，亦为前一band最小候选。
共同gap若先前已选便对全部当前core惯性，不会再次选择；若未
选则小于前一阶段每个已选gap。因此串接出的U_S严格递减。
任何gap>=实际N都为vacuous pass，删除仍严格递减且不改
其他pass轨道/费用。令H_core(S)=sum_j bitlength(|D_(h_j)|)，
空bad stage贡献0。温度h期间同一input的全部rankmoments<=4Kh²，
故Q<=8KNh²；既有actual W_g<=2sqrt(NQ)/g和C<=W+B给
每stage pass TOTAL<= (4sqrt(8K)+2)N<2^35N。末h3后Q<=18KN，
最后1的TOTAL同样<2^35N。于是

\[
 |U_S|\le1+2048\mathcal H_{\rm core}(S),\qquad
 \boxed{\sup_{x\in\operatorname{Fix}(S)\cap S_N}
       T_{U_S}(x)\le2^{47}N[1+\mathcal H_{\rm core}(S)]
       \quad\text{全部有限 }N.}
 \tag{522.9}
\]

任何预先固定prefix P取得S，真实全word upper为T_P(x)加右端；
prefix取得费绝不免除。通常P可能含比U首gap更小的gap，因此
仅后缀严格递减，不自动声称任意P U也严格递减。

另取S_N={0} union[N,infinity)，由生成元N,...,2N-1表示。
对原始长度N的任意input，此类完全vacuous，不用任何取得pass。
上述构造剪去gap>=N后，因而确实定义一个依N不依INPUT的严格
递减完整Shellsort family。它的同一上界由H_core(S_N)给出；
**尚未证明该预算达到主matching阶**。这不比已知Pratt给出新
worst渐近；正向结果是精确共同cover构造、顺序自由与付款接口。
离线完整core枚举可能指数级，不能计作高效在线选gap算法。

对这个特定uniform moment closure义务，覆盖条件其实必要且充分。
若遗漏bad core，选择一个足够长finite binary表示，则所有所选
gap对它真noop，moment仍超标；LOW ideal可先排LOW再排HIGH
作S-poset的linear extension，得到普通互异key input同一rankcut
witness。因此必要性并非来自不可能的抽象state。记最小整数
cover数为kappa_h(S)；均匀分数权z_g=2048/|G_h|可行，故

\[
 \inf\left\{|A|: A\subset G_h,\quad
    \sup_{a\in V_{S+\langle A\rangle}(q)}M(a)\le Kh^2\right\}
       =\kappa_h(S),\qquad
       \kappa_h^{\rm frac}(S)\le2048,\qquad
 T_{U_S^{\rm opt}}(x)\le2^{35}N
                   \left[1+\sum_j\kappa_{h_j}(S_j)\right].
 \tag{522.10}
\]

最后式每阶段取lex-first最小cover并重新计算真实共同image。
有限subset枚举给可计算的最小cover，普通greedy仍有522.9的
entropy保证。最小cover程序只声称provided全core family上的
exact最优；应用ALL-entry必须另证该family确实完整，不能输入
sample然后冒充全类。验证中这一完整性由独立孔洞ideals枚举给出。

必要性只针对此uniform moment ceiling，不是任意完整schedule
的运行费下界。不能据此要求每个最优schedule都必须逐温度闭合。
取vacuous S_N时，若能证明沿同一被选history的sum kappa达到
主目标预算，便有相应确定性上界；目前没有该估计，不能把这个
充分构造接口替代原ALL-schedule minimax问题。522.6的真实
rank×residue slack运输仍是主接口之一，并不被cover模型取代。

### 6. 多生成元/全部divisor交集的有限全word校准

给定原始N和任意合法word，prefix已执行gap的截断加法闭包S_t
可由unbounded-coin DP精确维护，所有lag>=N为vacuous held。
当前g-chain持有T_g={k>=0:kg in S_t}。设m=ceil(N/g)，其中全部
k>=m均已持；其Apéry向量可由held membership在[0,m+q)中求出。
这包括多个旧gap相加后才成为g倍数的共同义务，不只取单个可
整除旧generator。对长度ell的chain，局部rank正规化后
Q_local<=2(ell-1)G(T_g)。经典Kendall–footrule inequality给

\[
 W_{\rm chain}\le\left\lfloor\sqrt{2\ell(\ell-1)
                      \mathcal G(T_g)}\right\rfloor,\quad
 W_{\rm chain}\le\frac{\ell(\ell-1)}2,\quad
 W_{\rm chain}\le\sum_{1\le k<\ell,\ k\notin T_g}(\ell-k),\quad
 W_{\rm chain}\le\left\lfloor\frac{\ell G_\ell}2\right\rfloor,
 \quad G_\ell=\#\{1\le k<\ell:k\notin T_g\}.
 \tag{522.11}
\]

footrule upper可自足证明：每次把最大未固定键j从i<j交换到j，
设原j位键b<j。Kendall下降1+2t，而t<=min(j-i-1,j-b-1)，
footrule下降2min(j-i,j-b)，故逐交换相加K<=footrule；再Cauchy。
最后的genus bound来自同一key的左右inverse距离集A/B：它们是
孔洞，且max(A)+B也是孔洞并与A不交，所以incident degree
<=G_ell；求和除2。没有独立位置max相加成lower的错误。

逐chain取这些有效upper的minimum，再付C<=W+(N-g)、B=N-g，
得到完整word的ALL原始输入TOTAL certificate，从第一pass起
全部付款。此辅助功能用于校准和测试，不声称它总严于genus
界或给新worst阶。Pratt降序word的每个g-chain已持2、3（越出
数组的作为vacuous约束），所以G<=1、genus<=1，证书直接给
TOTAL<=3N*passes=O(Nlog²N)，恢复正确baseline。

### 7. 新验证与接续义务

新pure模块不写文件，资源耗尽UNKNOWN，无partial证书。
生产阈值K2^61才使用统一2048*bits定理；小阈值仅标CALIBRATION，
只接受完整枚举确实cover全部bad cores、逐阶段max真实达标的
有限参数证书，不把小实例当大常数的渐近证据。

独立整数DP核3200次Apéry更新/33456个min-plus residues；60个
100bit高度更新未展开高度；92031非负directed products、2721
q-phase states、16326真实phase-quotient retractions、6个pair
最大值。40真实已付prefix histories，13216实际rankcut slack，
280同history运输恒等，含72个slack真实下降，未偷删signed项。

27个完整corecover构造，独立beta-set ideals核27候选贪心，
58种stage执行顺序、186被覆盖bad cores；<6,10,15>小阈值校准
以同一word(7,5,3,1)覆盖259个cores，其中一个stage有两个gap。
57个exact integer covers另以13个更小support的真实bad fixedpoint
核最小性；该history的h3、K1阶段有19个bad cores，最小cover
恰为{3,5}，不能由一个gap完成。生产阈值仍为K2^61，非此小阈值。
138696原始INPUT/word检查、461398同history pass fee、46232
vacuous入口严格递减全词、30579 retained入口均过；10个Pratt
尺寸核至10000，9个真UNKNOWN、1个小阈值不可覆盖校准分支，
以及非法held入口拒绝均核。verifier exit0。
旧frozen verifiers/audits未运行/改写，新增未Lean。

下一主义务是以同一已付history证明H_core或更精细cover数的
growing-S预算，或直接运输522.6的共同slack以减少逐stage付款。
当前没有这个matching估计，也没有因得到一个全Nfamily就宣称
最优复杂度完成。原worst moves/comparisons matching保持ACTIVE；
次519项目内结论保持，WORD随机与原始INPUT随机继续区分。

| verifier/source | SHA-256 |
|---|---|
| scratch_root_apery_core_green_budget.py | ab5c56d97c73c4346f1a531bc08c4b16fc81c1216703e600e729041954cff53d |
| verify_root_apery_core_green_budget.py | 77e515be4b0962acf5e3477eb7ee1f6a4210c4cc828ae3ab309b7a587bea550d |
| scratch-root-apery-core-green-budget-audit.json | 9bf1d83f73ba3831c069c8879ffb9ef413fc7ce126ce507c679ddd1955088cfe |
