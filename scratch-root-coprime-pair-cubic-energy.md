# §525 任意增长互素双生成元的显式三次势：精确内在能量价与额外旧序的共同占用退款

2026-10-16。Root独立续524。本节把双生成元的energy price从
指数状态cycle oracle变为全参数闭式，给每条合法rank edge的
三次dual和非负乘积余量；继续推得任意额外孔洞order的共享
定量改进，并把一般多生成元真实入口的收紧精确写成共同余量
的minimum cycle occupation。不是最终Shellsort matching。
新增未Lean/未外部独立审阅，不声明文献首创；经典abacus/
convex simplex与max-plus方法仍按原出处定位。

### 1. 结论、量词与真实入口

令2<=q<r、gcd(q,r)=1，S=<q,r>，K为524已证modulus-independent
的真实单位能量sup。所有N、全部普通S-held输入x均有

\[
 \boxed{K(\langle q,r\rangle)=\frac{(q^2-1)(r-1)^2}{12},\qquad
 \rho_E(\langle q,r\rangle)=\frac{(q^2-1)(r-1)^2}{24},\qquad
 Q(x)\le N\frac{(q^2-1)(r-1)^2}{12}.}
 \tag{525.1}
\]

两个参数均可随目标N增长；不以fixed-q常数或小表外推。q1时
入口已经完全有序，K0。一般输入尚未持q/r时，取得它们的实际
prefix费用不能省略；本式是exact入口能量，不是完整moves/
comparisons复杂度。给无序的一对gap时先取q=min、r=max。

### 2. 全部rank states与循环队列的精确双射

旧q-prefix counts a，b_s=s+qa_s。将physical residues按r-step
排列，记b_j=b_(jr modq)，下标j模q。held r-order恰等价

\[
 z_j:=\frac{r+b_{j-1}-b_j}{q}\in\mathbb Z_{\ge0},\qquad
 \sum_{j<q}z_j=r,\qquad
 a\longmapsto a+e_{jr\bmod q}\text{合法}
       \Longleftrightarrow z_j\ge1,\qquad
 z_j\mapsto z_j-1,\quad z_{j+1}\mapsto z_{j+1}+1.
 \tag{525.2}
\]

这是每步将一个队列单位向前移一格的真实rank-revelation图，
不是Shellsort passes期间允许按输入重新选择数值秩的模型。
全部ordinary输入仍各自选择一条共同合法rankpath。

反向给任意非负整数z、sumz=r，先取b0=0，再取
b_j=jr-q*sum_(k1..j)z_k；其physical residue正是jr modq。
把(b_j-residue)/q作为counts，再减共同minimum，得唯一
normalized合法a。因此这是全部状态的双射，不删background。
坐标变换O(q)，不枚举counts的高度。

### 3. 三次势与逐边费用的精确代数

令c_s=b_s-bar b、sum c0，C0=(q²-1)/24，moment
M=sum c_s²/(2q)-C0。选中next rank的physical residue为v，
记d=b_v-sum a=c_v+(q-1)/2。真实合法edge更新后
c'=c+q e_v-1，M'=M+d。定义

\[
 H(a):=\frac{M(a)}2+
              \frac1{6q(r-2)}\sum_{s<q}c_s^3,\qquad
 \frac{\sum_s(c'_s)^3-\sum_sc_s^3}{6q}
                     =\frac{d(d-1)}2-M(a).
 \tag{525.3}
\]

展开立方即得，不假设c独立或counts小。H对共同LOW行平移
不变，因此能用于完整normalized图，任意高度同一公式。
由此记edge到达moment的reduced fee为F，严格有

\[
 F(a,v):=M(a')-[H(a')-H(a)]
     =\frac{(r-1)[M(a)+d/2]-d^2/2}{r-2}.
 \tag{525.4}
\]

### 4. 全维convex simplex证明，不枚举指数状态

将active queue重标为0。其z0>=1，令u=z-e0，sumu=r-1。
合法edge的连续放宽恰为e0+(r-1)*simplex。c是z的线性函数。
F的二次型Hessian在sum h=0的子空间上，由

\[
 \frac{r-1}{q}\sum_sh_s^2-h_v^2
   \ge\frac{r-q}{q}\sum_sh_s^2\ge0,
 \qquad
 F\big(e_0+(r-1)e_j\big)=
       \rho:=\frac{(q^2-1)(r-1)^2}{24}\quad(0\le j<q)
 \tag{525.5}
\]

得到convex且所有顶点同价，故F<=rho。第一个式子只用了
h_v²<=(q-1)sum h²/q和r>q，参数范围明确；不把放宽的非整数
点当实际input，连续simplex只用于upper。

顶点值可直接复核：队列Green展开给
M(z)=C0(r²-1)-sum_(h<k)z_hz_k(k-h)(q-k+h)/2。
令t0=-(q-1)/2，t_j=(q+1)/2-j for j>=1。对顶点j有
d=(r-1)t_j，t_j²-t_j=(q²-1)/4-j(q-j)。代入525.4，各j
恰等rho。这里没有调用任何finite cycle优化结果。

更强地，convex Jensen的亏损可精确展开为

\[
 \boxed{\delta(a,v):=\rho+H(a')-H(a)-M(a')
  =\frac1{2(r-2)}\sum_{0\le h<k<q}
      u_hu_k\,s_{hk}[(r-1)q-rs_{hk}]\ge0,\quad
 s_{hk}=|t_h-t_k|\in\{1,\ldots,q-1\}.}
 \tag{525.6}
\]

证明是对F的二次型作polarization：两个顶点的c差的norm²
为q(r-1)²*s(q-s)，active c差平方为(r-1)²*s²，simplex权
u_h/(r-1)恰消去(r-1)²。每个系数严格正，因为
(r-1)q-rs>=(r-1)q-r(q-1)=r-q>0。
因此它是一份全部参数的all-edge dual，逐state求H为O(q)，
逐edge直接展开余量为O(q²)；不需要枚举整个rank图。

### 5. 全部N上界、同一输入余量与达到price的真cycle

取任意普通held输入x，作524的q个实际rank-separated副本X，
其闭合rankwalk长qN，energy费qQ(x)/2。525.6在该walk相加，
H完全抵消，得

\[
 Q(x)+\frac2q\sum_{e\in\operatorname{walk}(X)}\delta(e)
       =2\rho N,\qquad
 2\rho N-Q(x)\ge0.
 \tag{525.7}
\]

复制仅作分析，无需排序算法实际构造这些副本。费用/余量
始终源于同一x，未将各rank独立极大值加起来。525.7把全输入
slack接到显式非负队列乘积；数值上可直接用2rhoN-Q求值。

反向取z=r e0，固定r-1个单位在queue0，仅让剩余一个依次绕
q个queue一圈。每条edge都有u集中单一queue，delta0；q步
后同一normalized状态，physical rankcolors各恰增加一次。
这是完整真tightcycle，均价rho。524的真实cycle lift遂给
K>=2rho，与上界合起来证明525.1，不依小参数数表。

还给显式ordinary来源：令C=(r-1)(q-1)/2（互素保证为整数），
y_i=i-(r-1)((i*r^{-1})modq)+C，再作finite全数组rank正规化x。
raw residues模q形成permutation，故distinct；q-step增q，r-step
增1或1+q(r-1)，所以确实同时持q/r。设B=q+C，中央区域
i in[2B,N-2B)恰有rank(y_i)=y_i：按q个raw AP数小于y_i的
元素，balanced sum_s y_s=q(q-1)/2保证没有整体rank平移。
每完整q-period的平方位移之和=qK。因此

\[
 (N-4B-2q)_+\,K(\langle q,r\rangle)
       \le Q(x)\le N K(\langle q,r\rangle),\qquad
 \sup_{x\in\operatorname{Fix}(q,r)\cap S_N}Q(x)
       =NK(\langle q,r\rangle)+O(qrK(\langle q,r\rangle)).
 \tag{525.8}
\]

误差可直接用(4B+2q)K，特别qr=o(N)时上下leading匹配，q与r
均可增长。此为能量matching，未偷换成已付完整Shellsort运行费。

### 6. 全部额外保留orders的共同非负occupation接口

若真实entry class为S⊇<q,r>，仍用旧q和相同显式H。其完整
rank图只是原pair图上保留全部共同constraints的induced图，
525.6逐边照样成立。任意cycle的moment均价= rho-其delta均价。
记eta_S为这个**完整共同图**的minimum delta cycle mean，则

\[
 \boxed{K(S)=\frac{(q^2-1)(r-1)^2}{12}-2\eta_S,\qquad
 \eta_S:=\min_{\text{real }S\text{-rank cycles }C}
                      \frac1{|C|}\sum_{e\in C}\delta(e)\ge0.}
 \tag{525.9}
\]

这是exact joint occupation，不是分别给每个generator一笔
独立credit。min cycle仍可昂贵；本节未给一般多生成元eta的
matching增长估计。新程序用2(r-2)将delta缩成整数，对负delta
求maximum cycle价，all-edge dual+tightcycle独立认证其最小值。
只有提供完整S图才可声称ALL-entry，sample subgraph不够。

### 7. 不枚举图的额外孔洞order共享改进

525.6的系数最小值在s=q-1，等于(q-1)(r-q)。u为整数且sum
u=r-1>=2，故delta非零时至少
delta_min=(q-1)(r-q)/[2(r-2)]；delta0恰当u全在一个queue。

零余量subgraph可以完整分类：每个cluster hub h带一个traveller
沿q-cycle走，图由q个互不相交的q-cycles组成，每个均经过
cluster状态z=r e_h。移走background单位会使至少两个u_h正，
因而不可能再是零余量edge。cluster states恰为同一个maximal
pair-core的q种leading-LOW相位：在hub0有b_(jr)=jr，LOW
canonical beta-set就是<q,r>的全部正孔洞；添加0..q-1个LOW
prefix恰遍历其余hubs。

若另一个真实held gap g不在<q,r>中，canonical孔洞core包含
site g却不含0，所以不持g-order，其所有相位均被排除。因此
每条零余量q-cycle至少删cluster一点，真实S子图的连续零余量
路径至多q-2条edge。任何真实closed walk的非零edge比例至少
1/(q-1)。于是有全参数共享改进

\[
 g\notin\langle q,r\rangle,\quad S\supset\langle q,r,g\rangle
 \quad\Longrightarrow\quad
 \eta_S\ge\frac{r-q}{2(r-2)},\qquad
 \boxed{K(S)\le\frac{(q^2-1)(r-1)^2}{12}-\frac{r-q}{r-2}.}
 \tag{525.10}
\]

hole membership只需j=(g*r^{-1})modq，g<rj。若g已经是原pair
半群成员则此共享credit0。多个额外g都在删除同一批cluster/
零余量cycles，**不能将525.10的credit逐g独立相加**；更强界
需要525.9完整共同occupation。g的order必须真实取得，或在
目标长度上确为vacuous，未被免费添加到实际prefix。

例如<4,5,7>：pair K20，共同最小delta均价6，真K8；
<4,6,9>可用已held pair<4,9>，pair K80，eta30，真K20。
这些finite exact例子核对same-class公式，不替代一般eta估计。

### 8. 接回actual-orbit、comparisons与原最终目标

任意已付prefix P取得S⊇<q,r>，其真实输出的Q现在有O(1)算术
闭式pair bound；若另取得孔洞order，可用525.10，或真正证明
525.9的共同eta下界。沿同一fixed schedule，令beta_t为当前
所有有效这类upper的running minimum，R_t=N beta_t-Q_t>=0；
R_t并不被假设单调。525.1给price不必枚举完整graph，但原始
q/r orders的取得及各pass key comparisons/scans仍真实付款。
524.7适用于这些非增且对全部真实入口有效的energy envelopes：

\[
 W_w=\frac N2\sum_{t<T}a_t(\beta_t-\beta_{t+1})
      +\frac{a_{T-1}}2R_T-\frac{a_0}2R_0
      -\frac12\sum_{t=1}^{T-1}(a_t-a_{t-1})R_t
      -J-\sum_tH_{g_t,1}(x_t),\qquad
 T_{Pw}\le T_P+2W_w+2\sum_t(N-g_t)_+.
 \tag{525.11}
\]

a_t=prefixmax(1/g_t)，J为524非单调price退款；未完排序的terminal
项必须保留。公式说明如何应用，并未声称结构购买减退款对
某个最终word族已有matching阶。只含pair约束不足以处理所有
divisor/rank×residue多层拥塞；本节正向扩大的是可解析的势与
共同余量接口，不将主问题缩成两生成元或三趟排序。

### 9. 实现、独立核验及证明边界

纯模块：scalar price O(1)整数/有理数算术，不分配rank图；
state势O(q)，非负edge乘积O(q²)，tightcycle q个compact states
可O(q²)构造。大整数bit费用另计。source须实付O(NlogN)rank
正规化以作验证，不将它用作Shellsort的隐藏排序子程序。
general多生成元eta仍用完整bounded oracle，资源耗尽UNKNOWN，
不输出partial price/source。新增未Lean、未主张priority。

16个独立完整小pair图、17321个queue composition states，
70039条exact非负cubic edges、68条literal tightcycle edges；
185个额外孔洞的零路径长度界，69723条正defect floor。
500个100bit queue高度/500commonLOW平移、500连续convexity
exact checks；18373 ordinary inputs、593物理rank coarea，
45真实已付prefix/suffix，110364额外held-order共享upper。
132个ordinary affine sources、68827 bulk displacement核对；
4个scalar参数测试到q=2^10000，不分配任何state graph。

6个多生成元的negative-defect mincycle与独立energy cycle价
一致，所有eta真正为正；4真UNKNOWN、4非法pair/entry拒绝。
首次小图检查遇8568 states超6000预算，后按明确12000预算
完成；无UNKNOWN值被当作upper或0。最终verifier exit0。
旧冻结verifiers/audits未重跑或改写。全尺寸证明来自525.2–6
的cubic/convex代数及真实cycle，不靠有限样本外推。

初步针对Shellsort平方位移/core-cycle的检索未找到可直接归用
的同式来源，这不构成新颖性证明；自足推导在本节完整保留。
主ALL合法schedules的worst moves/comparisons matching未完成，
次519项目内原始INPUT平均结论保持，goal ACTIVE。

| verifier/source | SHA-256 |
|---|---|
| scratch_root_coprime_pair_cubic_energy.py | b57b95dd5fb2dab17b420c3b6e90bae82d950811177e04963b846433bf5339e9 |
| verify_root_coprime_pair_cubic_energy.py | 6e193f9386c8b0cf3132f74d5be31bab718e72615d9c8106154ce432e5cc442c |
| scratch-root-coprime-pair-cubic-energy-audit.json | f4ff48d1a3165baa25c4126a9922d3009cb7dfd9db85b93228d005fe19883103 |
