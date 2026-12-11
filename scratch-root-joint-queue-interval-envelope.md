# §526 共同保留orders的整数差分闭包与容量余量：多项式能量证书及增长三生成元族的leading改善

2026-10-16。Root独立续525。正向进展：将全部额外orders共同
编码到同一合法相邻rank edge的整数差分约束；O(q³)求精确
队列坐标区间，再利用525余量的两层concavity精确求一个容量
松弛的最小值，给不枚举完整rank图的ALL-entry能量upper。
增长族<q,2q-1,2q+1>由此将旧Green upper首项q⁴/6压至q⁴/12。
不是最终worst复杂度matching，prefix/scans仍实付。新增未Lean、
未外部独立审阅，不作一般差分约束/凸多面体方法首创声明。

### 1. 同一窗口内的联合义务

固定互素2<=q<r，真实入口持S=<q,r,G>，G可为任意有限额外
positive gaps。525的queue z_j满足sumz=r。对额外g，取
d=(g*r^{-1})modq、m=(rd-g)/q。d0时约束自动成立；其余
g-order精确等价于每个长度d的cyclic window质量至少m。
若某rank edge的active queue为0，前后为z=u+e0、z'=u+e1，
sumu=R=r-1，则**两个实际端点共同**给

\[
 \sum_{j\in I}z_j\ge m,\qquad
 \sum_{j\in I}u_j\ge m-1_{\{0,1\}\subset I}
 \quad\text{每个cyclic长度 }d\text{ 窗口 }I.
 \tag{526.1}
\]

不同g约束作用于同一u；不能给各自另选有利状态。m<=0的
冗余约束自然不收紧。两个端点的合取尤其重要，不能只检查
pass前的ideal而允许插入新rank后丢失旧orders。

### 2. 等价整数差分模型，不用指数状态枚举

令w为S模q的Apéry向量。physical q-prefix counts a，选中的
next physical residue先重标为0。全部before/after held条件
恰为a_t-a_s<=D0_(s,t)，其中

\[
 D^0_{s,t}=\left\lfloor\frac{w_{t-s}+s-t}{q}\right\rfloor
                -1_{t=0,\ s\ne0},\qquad
 D_{s,t}:=\operatorname{shortestPath}_{D^0}(s,t),\qquad
 a_t-a_s\le D_{s,t}.
 \tag{526.2}
\]

原ideal条件给第一项；a+e0的同一条件只将dest0/source非0的
边界收紧1。a0全0与a+e0只含site0始终合法，所以该系统可行，
无负cycle，D对角0。Floyd整数闭包O(q³)，Apéry先用residue
Dijkstra求，均不枚举a高度或完整V_S(q)。

所有distances为整数。固定一个root h，取a_s=D_(h,s)，其
差满足全部约束；减共同minimum使a>=0，不改变任何差。
该distance potential证明每个D_(h,t)可被单独实际取到；两个
ideal可作普通有限poset linear extension，故是真rank edge。

按r-step的physical labels l_j=jr modq，p=l_(j-1)、c=l_j，
u_j=(r+p-c)/q+a_p-a_c-1_(j0)。所以精确区间为

\[
 L_j=\frac{r+p-c}{q}-1_{j=0}-D_{p,c},\qquad
 U_j=\frac{r+p-c}{q}-1_{j=0}+D_{c,p},\qquad
 0\le L_j\le u_j\le U_j,\quad \sum_jL_j\le R\le\sum_jU_j.
 \tag{526.3}
\]

各端点均可单独取到，不声称所有max或min同时相容。active
physical residue不是0时，先平移physical residues再加共同
LOW行；gap inequalities只依residue差，故同一相对queue区间
覆盖全部合法rank edges。新验证另对所有active residues检查。

### 3. 精确求解统一容量松弛，保留空间权重

取C=min(R,max U_j)，则全部真实u均落在0<=u_j<=C、sumu=R。
此处放宽只丢约束，绝不免费补入缺失真实state。525的defect
delta在此simplex上是concave quadratic，因为rho-delta的
Hessian为525.5的非负型。将t坐标递增排列为sites0,...,q-1，
其cost kernel为c(s)=s[A-rs]，A=q(r-1)，s为site距离。因此

\[
 d_C:=\min_{\substack{0\le u_j\le C\\\sum u_j=R}}
        \frac1{2(r-2)}\sum_{i<j}u_iu_j(j-i)[A-r(j-i)],
 \qquad \delta(e)\ge d_C\ge0.
 \tag{526.4}
\]

这精确minimum针对**统一cap松弛**，不是完整S的精确occupation。
若得到的upper不及既有Green/525界，可取minimum，不能将松弛
名称当作新最优price或matching下界。

设R=fC+d、0<=d<C。concave函数在capped simplex的某个vertex
取得minimum；该vertex有f个质量C、若d>0再有一个质量d，
其余0。p=f+1_(d>0)<=q，单个partial质量不能省掉。

固定这些positive masses的先后顺序，令其support为
x0<...<x_(p-1)。cost对support各间距的slack
(x_(i+1)-x_i-1)>=0是concave quadratic，且slack总和<=q-p。
因此再取该simplex的vertex：全部support相邻，或仅一个间距
用完全部slack。translation不影响cost，于是只须检查

\[
 X_k=\{0,\ldots,k-1\}\cup\{q-p+k,\ldots,q-1\},\quad0\le k\le p,
 \qquad d_C=\min_{k,\ \text{partial mass slot on }X_k}
                       \operatorname{cost}(X_k).
 \tag{526.5}
\]

这两层concavity证明没有将真实u的不同坐标独立最大化；只是
对已声明的一个共同松弛作exact全局最小化。整数vertex本来
就在松弛中，因此同时也是整数u的exact minimum。

### 4. O(q²)算术求值，无须枚举质量或support子集

对给定X_k，记S1=sumx、S2=sumx²，x_j按递增顺序。令
D1=sum_j(2j-p+1)x_j，D2=pS2-S1²，则所有full质量C的cost
numerator为C²(A D1-r D2)。如有partial d，把某slot质量由C
降到d，减少C(C-d)次该slot kernel rowsum。该rowsum可用
前缀sum在O(1)逐slot求出。精确公式为

\[
 T_k=A D_1-r D_2,\qquad
 R_k(x_i)=A[(2i-p)x_i+S_1-2\sum_{j<i}x_j]
              -r[p x_i^2-2x_iS_1+S_2],\qquad
 d_C=\frac1{2(r-2)}\min_k
       \left\{C^2T_k-1_{d>0}C(C-d)\max_iR_k(x_i)\right\}.
 \tag{526.6}
\]

全部k共O(p²)<=O(q²)算术，内存O(q)；前置joint closure为O(q³)
和O(q²)内存。r与counts可为大整数，不枚举其高度。bit费用
另计，资源耗尽UNKNOWN且不输出partial upper。

### 5. 全入口共同能量upper与真实前缀

每条真实S-rank edge有delta>=d_C，因此525同一三次dual变成
Mnext<=(rho-d_C)+DeltaH。524真实副本closed walk给

\[
 \boxed{K(S)\le\frac{(q^2-1)(r-1)^2}{12}-2d_C=:U_C(S),\qquad
 Q(x)\le N U_C(S)\quad\text{全部 }N/\text{全部真实held入口}.}
 \tag{526.7}
\]

可与523的2G-gamma及525额外order共享credit取minimum。所有
约束只在同一已取得S里组合，取得它们的真实prefix P仍另付。
界作用于任意当前ordinary实际state，不需uniform-image reset。
它本身不要求给每一pass重新执行取得S的过程。

### 6. 增长三生成元族：旧Green首项降低一半

令q为4的正倍数、q>=4，r=2q-1，S_q=<q,2q-1,2q+1>。
因两个非q increments反向residue且和4q，额外2q+1-order直接
给z_j<=[(2q-1)+(2q+1)]/q=4；从而每个actual rank edge的
u_j<=4，无须求完整D即可用C4。R=2q-2、p=q/2、partial d2。
该族Apéry与旧Green能量upper可自足求出：正/负residue路径
只走一个方向最便宜，混合反向步可删掉一对并减少4q，所以

\[
 w_h=\min\{h(2q+1),(q-h)(2q-1)\},\quad h>0,\quad w_0=0,
 \qquad \mathcal E_q(S_q)=\frac{q(4q^3-19q+18)}{24}
                 =\frac16q^4+O(q^2).
 \tag{526.8}
\]

对一般p个full slots的endpoint support X_k，直接求和有
D1=p(p²-1)/6+(q-p)k(p-k)，
D2=p²(p²-1)/12+q(q-p)k(p-k)。因此
T_k=T0-q(q-p)k(p-k)，
T0=p(p²-1)(2A-rp)/12；全部k的minimum至少且恰为
Tmin=T0-q(q-p)p²/4（此处p偶数）。每个kernel最大值
c(s)<=A²/(4r)，所以rowsum<=(p-1)A²/(4r)。将这个统一upper
用于partial减项，得到一个O(1)算术的显式共同upper

\[
 K(S_q)\le U(q):=
 \frac{4q^6+16q^5-81q^4+168q^3-148q^2+56q-12}
             {12(2q-3)(2q-1)}
       =\frac1{12}q^4+O(q^3),\qquad
 q\ge8:\quad U(q)<\mathcal E_q(S_q),\qquad
 \frac{U(q)}{\mathcal E_q(S_q)}\longrightarrow\frac12.
 \tag{526.9}
\]

更精确的526.6通常再小一些。q4时粗U未必改善，取旧界minimum，
不强称全参数每点严格改善。q>=8差的正分母下numerator为
8q⁶-64q⁵+98q⁴-112q³+95q²-58q+24，其中
8q⁵(q-8)>=0，98q⁴-112q³>0，其余95q²-58q+24>0，故
严格性全尺寸成立。极限来自显式多项式首项，不依finite fit。

例q8，exact容量upper5617/13，显式粗U36613/65，旧upper638；
q32分别5672897/61、132007189/1281、173976。这里没有给
K(S_q)匹配lower，也没有声称三趟/完整Shellsort的新运行阶。

### 7. 接回原main的实际费用接口，保持证明边界

任意真实prefix P取得S_q，全部原始输入x的y=F_Px有Q(y)<=NU(q)。
已有实际endpoint/footrule bound W_g(y)<=2sqrt(NQ(y))/g，故
下一真实pass及比较/扫描可统一付款；沿多stage仍须用同一
actual input的Abel/slack，不能把每stage的不同worst当共同可达。

\[
 W_g(y)\le\frac{2N\sqrt{U(q)}}{g},\qquad
 T_{P(g)}(x)\le T_P(x)+\frac{4N\sqrt{U(q)}}g+2(N-g)_+.
 \tag{526.10}
\]

该式只对合法实际g适用，vacuous pass直接费用0。取得P不免费，
离线计算upper亦不算Shellsort隐蔽子程序。若将这些bounds沿
固定word更新，应取真held classes上的有效upper的running
minimum，保留525.11的initial/release/excess/reorder/terminal账。
本节尚未证明这种跨scale总付款达到主最终matching阶。

### 8. 独立核验与接续

90个cap-relaxation exact minima由78756个独立整数质量profile
穷举核对，含46个nonzero partial cases，验证endpoint压缩没有
漏掉中间support。15140条真实共同rank edges，92个区间端点
与92个独立integer-distance potential extremizers；10个完整
cycle最优价均不超过新upper，不把新upper误称exact K。

41705 ordinary held inputs、32个真实已付prefix/suffix histories；
20个增长族的joint closure/Apéry核对，1000个exact polynomial
严格改善，4个scalar参数到q=2^10000，不分配rank图。4真UNKNOWN、
2不可行cap拒绝。最终verifier exit0，旧冻结driver/audit未改写。

纯模块不写文件；本节新增未Lean/未外部审阅/不主张priority。
main仍是ALL合法输入无关words的worst moves/comparisons匹配，
不能用这里有条件的能量constant改善代替最终schedule证明。
后续应保留更多joint窗口几何而非仅uniform cap，或将这种
共同defect lower与真实prefix的跨scale交通直接相联。goal ACTIVE，
次519项目内原始INPUT平均结论保持。

| verifier/source | SHA-256 |
|---|---|
| scratch_root_joint_queue_interval_envelope.py | 68a46fb1f53bee076a9c67b16c45a03316b3b251d7340d404cc280157255f64d |
| verify_root_joint_queue_interval_envelope.py | 0ca8b9ae02dc95dfebf7743c5ac82a8b55219f741eafa0c580234d9c4252ae6e |
| scratch-root-joint-queue-interval-envelope-audit.json | 69eb3d0ce786acba75eea9867c9474245c75f3a06e8af3cd7f6cfe12b400e77a |
