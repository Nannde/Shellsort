# §544 5/11粗格的完整全N固定word：worst比较首项的无条件改进

2026-10-16。并行研究在用户放宽自主范围后取得的整体正向构造，root接入。
对所有原始输入、任意N给一个明确完整Shellsort，并支付整个取得历史、moves、
comparisons与scans。固定宏块证书完整覆盖1365states/5005edges，计算辅助证明
的规模不随N增长。完整细节与独立源见`scratch-route-coarse-tile-sorter.md`。
未改善Nlog²N阶或解决最终matching，不声称文献最佳常数，未Lean/外部审阅。

### 1. 可直接执行的原始算法

N1取空word。对任意N≥2，取所有H=5^a11^b<N，按H数值严格降序；各H执行
4H,H，只删除4H≥N的vacuous pass。因此

\[
 \mathcal H_N=\{5^a11^b<N:a,b\ge0\},\qquad
 Q_N=\mathop{\rm concat}_{H\in\mathcal H_N\text{ 降序}}
          (4H,H)\big|_{\text{gaps}<N}.
 \tag{544.1}
\]

这是输入无关的固定word，可非单调。N64的实际word为
(55,25,44,11,20,5,4,1)。support里H奇数、4H的2-valuation为2，故两部分不交，
每个H的指数表示唯一，无隐藏dedup省费或重排。所有实际gap属于[1,N)。

在任一H-cell之前，5H及11H已真正持有：若父scale<N，对应更大的coarse cell
已经执行其最后gap；否则父gap在原始array上vacuous。所有passes保留已取得
orders。每条实际H-chain因而是普通Fix(5,11)入口，运行局部宏块(4,1)。最后
H1的gap1完成全部排序。父入口取得费已经包含在同一个原始Q_N，无免费prefix。

### 2. 一个固定宏块的所有长度共同上界

关键固定定理为

\[
 \forall n\ge1\quad\forall x\in\operatorname{Fix}_n(5,11),\qquad
 W_{(4,1)}(x)\le\frac{31}{11}n.
 \tag{544.2}
\]

下面的固定1365state证书与真实副本论证证明它，不按n进行数值外推。不等长
物理H-chains逐条用544.2，长度总和恰N，故cell moves≤31N/11。
局部gap≥链长时真为no-op，证书依然覆盖，不需实际padding。

令K(N)=|H_N|，原始执行scan数B(N)=Σ_(H<N)[N−H+(N−4H)_+]。全部输入均有

\[
 W_{Q_N}\le\frac{31}{11}NK(N),\qquad
 C_{Q_N}\le\frac{31}{11}NK(N)+B(N),\qquad
 \mathrm{TOTAL}_{Q_N}=W+C+B\le\frac{62}{11}NK(N)+2B(N).
 \tag{544.3}
\]

C转移用真实0≤C−W≤B；不假定comparison在rank-separated blocks上相加。
这些为合法同源upper，没有把不同cell的独立最坏输入相加成lower或tightness。

### 3. 覆盖全部N的渐近付款

自然log下，以每个指数格点为左下角的单位方格夹住两个三角区域，得

\[
 \frac{\ln^2N}{2\ln5\ln11}\le K(N)
 \le\frac{(\ln N+\ln5+\ln11)^2}{2\ln5\ln11},\qquad
 K(N)=\frac{\ln^2N}{2\ln5\ln11}+O(\ln N),\quad
 B(N)=2NK(N)+O(N\ln N).
 \tag{544.4}
\]

后一式因Σ_H H=O(NlnN)：固定a，沿11的几何和<11N/10，再累加O(lnN)行。
被删4H≥N的cells只在固定乘法宽度topband，至多O(lnN)个，少计scans也只
影响O(NlnN)。常数全部固定，不把依赖growing parameters的误差藏起来。
代入544.3得无未知growing前提的全原始输入结论

\[
 W_{Q_N}\le\frac{31}{22\ln5\ln11}N\ln^2N+O(N\ln N),\qquad
 C_{Q_N}\le\frac{53}{22\ln5\ln11}N\ln^2N+O(N\ln N),\qquad
 \mathrm{TOTAL}_{Q_N}\le\frac{53}{11\ln5\ln11}N\ln^2N+O(N\ln N).
 \tag{544.5}
\]

比较首项系数0.624235911938436...，相对§492已证明binary pure5家族的
1/(ln2 ln5)=0.896396828820221...低约30.3617%。这是所列**最坏比较上界首项**
的改进，不是任意finiteN实际运行比较数固定下降30%，也不是文献全局最佳。
TOTAL口径W+C+B的系数1.248471823876872...；不混用W+C与TOTAL。

### 4. 完整固定证书，而非采样状态图

5-sorted入口按numeric rank揭示LOW keys，a_r为5-chain计数减共同最小值，
min a=0。11-order等价于z0=3+a4−a0≥0和z_j=2+a_(j−1)−a_j≥0(j1..4)。
sum z=11，反向从a0=0、a_j=2j−Σ_(i1..j)z_i再减最小值恢复唯一a。
故全部states恰为5份非负composition sum11，共binom(15,4)=1365。
合法numeric rank插入residue r当且仅当z_r≥1，转移z_r−−、z_(r+1)++，
共5binom(14,4)=5005edges。没有截断height或仅搜索可见sample states。

每edge的LOW集合B={r+5j:j<a_r}及marker p=r+5a_r，沿同一实际(4,1)完整pass
更新；命名key小端点moves为floor(p/g)−#(B中位于p之前且同g-residue的keys)。
完整pass后LOW各chain压成前缀，marker在同chain全部LOW之后。共同增加5 LOW
前缀时moves不变，复用430/539的实际gauge证明，4无需整除5。

固定JSON列出所有a、edges及一个整数势h∈[0,95]，每一条边都满足

\[
 \boxed{\quad11w(u,v)\le31+h(v)-h(u)\quad\forall5005\text{ edges}.\quad}
 \qquad |\gamma|=55,\quad\sum_{e\in\gamma}w(e)=155
       \quad(\gamma\text{ 真正tight closedcycle}).
 \tag{544.6}
\]

取任意finite retained x的5个真实rank-separated copies，整个macro moves=5W(x)，
它们仍持5/11-order；最后各residue恰n个keys，normalized rank path真正闭合。
沿544.6求和势消去，11·5W≤31·5n，证明544.2，没有endpoint振幅或n趋∞步骤。
tightcycle连接固定进入/退出桥后反复运行，得到ordinary来源，intrinsic macro
价格确为31/11。但不声称不同coarsecells同时达到macro最坏，global上界无需此项。

### 5. 独立实现与scope

新独立verifier不导入旧graph builder、Karp、539marker代码：用physical ideal
不等式独立枚举全部1365states；为全部5005edges构造64-key ordinary completion，
saved-key insertion核命名key实际macro费用及逐边整数dual。新完整验证terminal0，
root已重跑一次后登记；后续不要重跑会覆写冻结audit。

另穷举至N8的46233全部原始排列，120较大原始inputs；93391实际cells、140359
actualpasses，逐cell核父orders已持、原始scans与final排序。4个付费tightcycle
来源N80/135/575/5525，moves195/350/1590/15540，与31N/11之差固定335/11。
14个标量word检查至2^100，并有UNKNOWN资源测试，无partialword伪上界。

N10^6这个word有33cells、60passes，有限保守界W≤93000000，scan52051065，
C≤145051065，TOTAL≤290102130。它们是proved all-input bounds，不是测得worst。
构造/有限费用模块返回整个合法word与有限分式界，便于原始N直接复现。

此节是一项真正的全word正向结论；主目标仍是匹配的渐近**阶**，不能靠继续
优化固定tile常数取代它。后续研究growing结构或跨cell共同预算必须证明统一
constants/取得费/scan密度；原Poonen comparison lower和全schedule范围保持。

| 文件 | SHA-256 |
|---|---|
| scratch-route-coarse-tile-sorter.md | 491a1b42e44e0a67c0108a693c2879bb741ac4b88892d5ba3a27b7380b8b8059 |
| scratch-route-coarse-tile-sorter.py | 9ca8d214fb5ce2e858a752ef487554308330caaa19d7af535232789f4d5340c3 |
| scratch-route-coarse-tile-certificate.json | d6489975c59b053707e8b3cb71e5ef82718cb5dbbbaa2596e225048d65ef3557 |
| scratch-route-coarse-tile-verify.py | 5140e0ebe408fa835e325ab2baf93a8e855a9b834f952edfb563df886847c24e |
| scratch-route-coarse-tile-audit.json | a3af800b4b32949cce5fad10385fe62e1f489e73bd0e51de22b8808fb754dc0a |
