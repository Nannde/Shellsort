## 462. 单child真实D_m的归一化指数矩统一有界；有理条件期望构造ONE固定完整WORD，同时支付全部等差颜色D原子O(m logH)，不冻结背景/不独立重抽原子

2026-10-16，Root独立继续461。复用399的真实单child轨道、453的真实residue restriction和461的严格来源边界。归一化指数矩的归纳、union bound、conditional expectation derandomization均经典，不claim新概率方法；新接口是对明确的真实Shellsort来源族完成ALL arithmetic-color atoms的同一个有理固定word。新未Lean。不是一般numeric divisor atoms上界，也不是最终ALL-schedule最优复杂度。

### 一、实际单child轨道的归一化指数矩，允许规模变化但不改变输入

D_m=(2m−1,2m−3,..,1 |2m−2,2m−4,..,0)。按uniform FULL macro word执行，每实际有效pivot d费m−d、余下同一普通array中恰一个D_J子轨道，J=max(m−2d−1,2d−m,0)<m；非child背景真ordered且以后永久inert。399已证明d映J恰0..m−1各一次，conditional child-relative word uniform。令W_m是真实总moves，W_0=0，G_m(t)=E exp(tW_m/m)，G_0(t)=1。

对所有0<=t<=1/2强归纳。First fee<=m，child J均匀且<J_parent，所以不需要把fee/J假装独立。由凸弦e^(4tx)<=1+x(e^(4t)−1)、mean J/m<1/2，有

\[
 G_m(t)\le e^t\frac1m\sum_{j=0}^{m-1}G_j(tj/m)
 \le\frac{e^t(1+e^{4t})}{2}\le e^{4t},\qquad
 \mathbb E e^{W_m/(2m)}\le e^2<8,\qquad
 \Pr\{W_m\ge2m(2+u)\}\le e^{-u}\ (u\ge0).
\tag{462.1}
\]

最后不等式等价e^t+e^(−3t)<=2。该函数凸，在0等于2，在1/2严格小于2：e^(1/2)<5/3、e^(−3/2)<1/4。可用有理series余项核：e^(1/2)<=33/20<5/3，e^(3/2)>=67/16>4；e<=87/32且(87/32)^2<8。归纳对整个t区间成立，因此child参数tj/m也在已证域。这里moment scale是1/m；不与386/399的**固定正lambda raw moves指数矩可quadratic**矛盾，也不提供一般输入的指数矩。

### 二、全部等差颜色来源的真实几何：包括非零平移start

父宏带半宽H，颜色0..H−1。取任意a>=0,q>=1,m>=1、a+q(m−1)<H，颜色集A={a,a+q,..,a+q(m−1)}。将D_m左u放physical p+qu、右v放H+p+a+qv，p>=0且全部在两半内，数值shift到H−m..H+m−1，余left低dummy/right高dummy。全部参与位置不同，ordinary permutation真实可构。

当a>=q，父available relation还可能含u>v，但这些额外participant gates**初始有序且永久有序**：D_m有L_u<R_v for u>v，父left只降/right只升。其余dummy gates也真inert，不存在冻结可动背景。真实active gate恰u<=v，color a+q(v−u)，所以ANY parent word（包括遗漏/重复）的实际轨道精确等于该D_m在A上的restriction，所有物理平移p共享同一cost函数。a>0时初始还真持有H-order：同一个physical pair若含两个participants，其u−v=a/q为正整数，故有序；不整数则落在dummy。a0不免费给H-order。

不同单点A只保规范q1。完整atom family大小为

\[
 M_H=H+\sum_{q=1}^{H-1}\sum_{\ell=1}^{\lfloor(H-1)/q\rfloor}(H-q\ell)
 \le H+H(H-1)h_{H-1}\le H^2(1+\ln H).
\tag{462.2}
\]

H1同样成立，h0=0。数目与physical平移p无关，因为同一A的所有实际嵌入共享完全相同的numeric source trajectory。Uniform parent word对每个A的restriction均真uniform，原子之间通常相关，下面不假设独立。

462.1加union bound已给：一个随机parent word以至少1−e^(−u)概率，对所有A同时有W_A<=2m[2+ln M_H+u]（用严格超阈值表述也可）。这只是有限特殊来源族；下面进一步给精确有理、无需抽样重试的固定word。

### 三、有理风险质量和共同颜色选择，全部费用沿同一history

每个原子最初宽m，取有理z_m=1+1/(2m)。令P_(m,K)=E z_m^W_K，0<=K<=m；P_(m,0)=1，399真实单child给有理三角表。对当前所有原子同时维护actual paid fee C_A、余下AP start s_A/width K_A，stride q不变。子colors全尚未执行，processed或不在child中的颜色真inert。定义

\[
 P_{m,K}=\frac1K\sum_{d=0}^{K-1}z_m^{K-d}P_{m,J_K(d)},\quad
 R_h=\sum_A z_m^{C_A(h)}P_{m,K_A(h)},\qquad
 R_\varnothing=\sum_A P_{m,m}\le e^2M_H<8M_H.
\tag{462.3}
\]

后一个bound由z_m<=e^(1/(2m))和462.1在t=K/(2m)取得，不需float exp。当前R个未选父颜色中，原子有K个active颜色，余R−K都留其state不变。P的Bellman恒等式给**ONE共同next-color平均**：

\[
 \frac1R\sum_{c\text{ remaining}}R_{hc}=R_h.
 \quad\text{取 }c_h\in\arg\min_c R_{hc}\text{，则 }R_{hc_h}\le R_h;
 \quad R_{\rm final}=\sum_Az_m^{W_A}\le R_\varnothing<8M_H.
\tag{462.4}
\]

每步从同一history中给全部hypothetical sources更新，选取的颜色只依H/这份完整family/已选word，不依实际待排序输入。因此这是一个**离线构造的、与输入无关的固定完整gap word**，不是针对当前array online选gap，也不是每原子重抽word。程序把m-specific风险全部放在同一有理总和，逐步精确核平均delta总和0、所选delta<=0；hex numerator/denominator只为无损保存大有理证书，无浮点比较。

利用ln(1+x)>=x/(1+x)，每一个原子都得到

\[
 W_A\le(2m+1)\ln R_\varnothing
 \le3m\ln(8M_H)
 =O(m\log(H+1)),\qquad
 \text{ONE word simultaneously for ALL }a,q,m,p\text{ in the stated family}.
\tag{462.5}
\]

这个定理对任意H，不靠有限表外推。表P和powers可用O(H³)有理运算预计算；维护每个原子累计z-power，遍历当前child colors计算每candidate risk delta，完整H步至多O(M_H H²+H³)有理运算，memory O(M_H+H²)。各atom分母整除m!(2m)^(m(m+1)/2)，整个风险可用所有m分母的乘积作共同分母，bit长O(H³logH)，故给多项式bit-complexity的离线构造。此生成代价不声称是快速sorting算法；实现有显式atom/update/wall bounds，触发UNKNOWN不回partial word/risk/cost。

### 四、真实共同组件、较长链与不可省略的扫描

若ONE实际宏入口的初始inverse graph分成互不交互的上述D-type组件，每个组件都是真实AP嵌入，组件外所有available gates初始ordered，则它们以后永久ordered（left下降/right上升），实际numeric cost在同一个word下可相加。参与sites不重复给sum m_A<=H。因此同一个构造word还真实支付

\[
 W_{\rm actual}=\sum_AW_A\le3\ln(8M_H)\sum_A m_A
 \le3H\ln(8M_H).
\tag{462.6}
\]

不假设不同组件的relativewords独立，不把分别attain的worstcase相加；必须有这一个入口的真实组件分解。父N>=2H可接任意高值ascendingtail，所有inversions真span<2H、任意older g>=2H逐passfixed，比较(N−g)+实付。长链的tail从未shift，带内成功仍只在core前两个chain slots发生，所以每pass实际C=N−g，完整word精确C=HN−H(3H−1)/2。

完整word含全部H颜色，扫描没有优化。此来源族也不能凭省掉颜色逃避universal band closure：每个c的真D1only-c输入在所有其他颜色下fixed，若略c则无法清除它。该必要性复用453/420的fixedpoint思路，不是最终arbitrary schedule lower；最优完整Shellsort不必逐带做这种closure。追加gap1的实际sorting费用亦未由本节支付。

### 五、来源域严格：不能把本节叫作“全部numeric atoms解决”

399给每个D_m组件uniform WORD mean恰m。若任意ordinary H-sorted入口都能分成上述disjoint D-components，其uniform FULL WORD均值将是sum m<=H。但461的真实H16输入已认证mu>16。因此该输入**不可能**有这种有效分解，哪怕允许所有a/q/p。这是直接的领域反例，不能靠增加atom几何平移补掉；还需要支付非D rank交通、组件耦合或更一般actual occupation。462.6不适用于该反例，不构成矛盾。

本节推进的是“一个固定word同时控制全部arithmetic D-type原子”的证明环节，一般numeric divisor atoms、generalfullmacroO(H)、deterministic ALLinput界、低扫描获取与主ALL合法schedule matching仍OPEN。次uniform ORIGINAL INPUT expected TOTAL也保持OPEN；本节概率全是WORD，aux风险m-specific，不是uniformINPUT平均时间。

### 六、独立复现范围

新puremodule给family、真实a>=q及p平移输入、actual一child费用、exact有理controller。独立verifier用普通array标准insertion，不使用controller的bit更新；完整source distributions递推32级、ALL5913小源词逐一对照；560 exact PGF值、4有理exp端点。H1..16及H24共17个完整word，全部2598原子：42488真实chosen-prefix检查，51153全部候选numeric risk边、160共同greedy choice证书、最终每atom rational cap。另80translated长链histories、3600真实older0passes付99360比较、24共享组件prefix；136略singleton真实fixedpoints；461 strict-domain反例、400familycount界及4UNKNOWN无word/risk/input全部通过。全尺寸证明是462.1–6与实际嵌入/条件期望，不把有限验证当渐近证据。

旧注册源/driver未改、未运行旧mutating验证；新未Lean。GoalACTIVE，原始主/次目标不变。
