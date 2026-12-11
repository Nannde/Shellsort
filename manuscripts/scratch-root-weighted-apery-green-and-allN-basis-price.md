## 463. 联合Apéry窗口的几何权重接入真实Green预算：ANY-N递增basis比较价在必需扫描U的1至4倍；general retained类有weighted归一化风险，不限D来源

2026-10-16，Root独立接462，未Lean。复用420 exact primitive support、387实际span-barrier matching、455/456真实联合reflection/far-Phi预算与Report01/30保序和比较转移。有限窗口packing/非负additive functional指数伸缩是经典方法，不claim新一般工具。新接口以primitive距离权重计费，连接joint retained semigroup、实际多cell交通、全N比较价及uniform conditional风险。原ALL合法schedule最终matching仍OPEN；本节入口约束获取费另付。

### 一、固定的真实入口与联合窗口权重

N>=2H，入口普通数组真持有正加法semigroup S全部gap orders，q=minS<=H，且所有inversion spans<2H（等价真持有全部oldg>=2H）。可由实际prefix获取，但不把取得费用省掉、不重置成uniform image。记

\[
 B=[H,H+q)\setminus S,\quad
 T=\sum_{e\in B}(2H-e),\quad D=\max_{e\in B}(2H-e)\ (D=0\text{ if }B=\varnothing),
 \quad L=\lceil N/H\rceil,\quad
 U=\sum_{e\in B}(N-e),\quad \tau=(2L-3)T.
\tag{463.1}
\]

420给B是macro-only universal band closure的必要且充分support；S内的多个retained orders共享同一B，不能独立累加各divisor义务。T保留每个primitive距2H的实际位置，不能只以H|B|替代。B空则所有带内orders已持，below所有W/basis C为0，不据此宣称整数组完全排序。

### 二、far窗口的新anchor packing，不用抽象graph重选秩

按456把数组补高值ascending dummy到M=LH（新增键实际永不移动，比较仍按原N付），分H-cells。每个带内成功连相邻cell或隔一cell；387保证长插入链的完整pass成功恰入口inverse matching，物理全局SOURCE只降/SINK只升，span barrier真保持。

固定两个相距2cell的窗口，左local index u、右v，则cross gap是2H+v−u，至少H+1。假设当前全部带内g<e已持（e∈[H,2H)），令delta=2H−e。任何cross inverse都只能满足1<=u−v<=delta：g>=2H由barrier排除，g<e由已持orders排除。

若有cross inverses，取右端点中numeric最小键位置v_*。每个在此窗口有inverse的左端点都大于该键，因此其physical u落在v_*+1..v_*+delta；有inverse的左端点最多delta个。对numeric最大左端点同理，活跃右端点最多delta个。这依赖**同一数组numeric全序**，不是任意colored graph。所有inactive左/右端点在complete-Phi排序中只是末端零贡献，删掉不改变活跃索引。395的Phi<activeP+activeQ遂给Phi<=2delta；任意一次actual matching在这个far窗口成功至多delta。

对相邻cell，指定gap e的全部可能gates恰2H−e=delta个。所以在较小orders真实持有的此checkpoint，整个完整pass费用满足

\[
 W_e\le (L-1)\delta+(L-2)\delta=(2L-3)(2H-e),
 \quad \#\mathrm{activeLeft}_{\rm far},\#\mathrm{activeRight}_{\rm far}\le\delta,
 \quad \Phi_{\rm far}\le2\delta.
\tag{463.2}
\]

这里计的是原数组全部successful shifts，不截断长链、不独立优化不同窗口。高值padding不贡献任何W，cell计数只作上界。

### 三、递增primitive basis给ANY-N比较matching（仅此入口/带内closure问题）

按数值递增执行B，每个e轮到时，所有H<=g<e都已持：它们位于[H,H+q)，原S成员已持，较小primitive已在同一真实prefix完成。Report01保序与barrier保留，故463.2可逐pass相加，得到W_basis<=tau。

所有macro-only universally closing words必须含B，每个required e至少付N−e比较，故C>=U。递增basis以Report30付C<=U+tau；L2即N2H时每chain<=2使C恰U。对L>=3，N>(L−1)H且2H−e<=H，所以N−e>D_e+(L−3)H>=(L−2)D_e，而2L−3<=3(L−2)。逐项得到tau<=3U（L2有tau=U）。于是

\[
 W_{\rm ASC\ B}\le\tau\le3U,\qquad
 U\le\min_{\text{universal band words }w}\max_{x\in\mathrm{Fix}(S),\ \mathrm{span}<2H}C_w(x)
 \le U+\tau\le4U,
 \qquad N=2H:\ \min_w\max_xC_w(x)=U.
\tag{463.3}
\]

这是**所有N**的该conditional comparison问题的matching order Theta(U)，word可任意顺序/重复作为lower的比较对象，但upper用递增B。没有把band-only验收当所有Shellsort words必须逐带实现的行为。真实prefix P后接该basis，合法总上界为C_P+U+tau、W_P+tau；实际prefix costs完整保留，未用prefix worst与不相容suffix worst硬拼。

### 四、uniform FULL带的Green价也按同一权重计费

使用456原来的真实Psi=sum adjacent sorted-residue reflection+far covered-Phi；所有实际outside updates、far matching rebates、terminal reserve和ONE GLOBAL remaining-color分母均保留，原证明W+Psi+累计耗散是martingale。

一个相邻窗口的455 residue block，其first own gap必是e=H+((b−a) modq)∈[H,H+q)。若e∈S，则所有own gaps e+kq∈S，block无available inverse，F0。只有e∈B的blocks能收费。固定e，所有这些blocks的宽度和精确为2H−e（正是diagonal0的全部physical pairs）；每block F<=2s，故单窗口总F<=2T，L−1窗总价<=2(L−1)T。

所有未持带内gap均不小于min B=2H−D，far anchor packing给每far窗Phi<=2D。456另有全far endpoints总量N_far<=N的原界。由同一actual potential而非独立max之和，得

\[
 \mathbb E_{\rm FULL\ WORD}W
 \le\Psi(x)
 \le2(L-1)T+\min\{N_{\rm far},\,2(L-2)D\}
 \le2(2L-3)T=2\tau.
\tag{463.4}
\]

更精确adjacent envelope可直接保sum E_s而非2s。此界适用于ALL真实S-sorted/barrier普通输入，不限D来源。它可以比455/456用q的粗价小很多，但S=<H>时T=H(H−1)/2，仍是quadratic量级；没有解决general FULL macro linear gate。Joint shared-WORD root+innovation budget由449/451仍等2EW<=4tau，不把恒等式当新上界来源。

### 五、从真实closed入口类的uniform mean推出weighted指数风险

固定S/H/N，该类在全部完整band pass下封闭，任何实际prefix后仍满足同一约束。已执行或当前zero-move颜色已排序，后续永久inert；条件剩余uniform word的费用分布等于从当前array重新抽uniform FULL带时的费用分布。因此463.4给每个条件未来mean统一<=b=2tau；463.2在e=minB给每pass fee<=a=min(floorN/2,(2L−3)D)<=tau。不会仅用初始mean冒充所有条件未来mean。

一般有限非负过程若每条件未来mean<=b、每jump<=a，令M=sup_state E exp(lambda W)，有限性由有限词长与有界W保证。路径上suffix telescope
exp(lambda W)=1+sum_t(exp(lambda w_t)−1)exp(lambda future_after_t)。条件期望与exp(lambda w)−1<=lambda exp(lambda a)w给M<=1+M lambda exp(lambda a)b。取lambda=1/(6tau)，系数<=e^(1/6)/3<1/2，所以

\[
 \tau>0:\quad \sup_x\mathbb E e^{W/(6\tau)}\le2,\qquad
 \Pr\{W\ge6\tau(\ln2+u)\}\le e^{-u},\qquad
 \mathbb E e^{(C-\mathrm{Scan}_{\rm full})/(6\tau)}\le2,
 \quad \mathrm{Scan}_{\rm full}=HN-\frac{H(3H-1)}2.
\tag{463.5}
\]

这是经典finite additive-functional伸缩在实际closed retained类上的应用，moment scale由已证weighted mean/jump取得，不是额外假设general线性。tau0时W0。风险不能删除Scan，也没有自动选出一个对全部输入同样好的确定性full word；比较上界463.3已由另一条明确basis word实现。后续跨带若S改变，必须重付实际获取/连接费。

### 六、thin-window全尺寸来源校准；递增顺序的必要边界

取H>=2、S_H=<H,H+1,..,2H−2>，则B={2H−1},T=D1。令M0=H+3，z0=0,z1=2M0+1，z_r=M0+2+r for2<=r<H，raw value at kH+r为M0*k+z_r，再按全数组数值rank规范化。不同residue模M0不同，键distinct。Nonwrap/wrap分别比较说明全部g∈[H,2H−2]以及g>=2H真持；带内恰有逆序

\[
 (kH+1,(k+2)H),\quad (k+2)H<N,
 \qquad W_{\rm any\ FULL\ band}=L-2,\quad \Psi_{\rm entry}=L-2,\quad \tau=2L-3.
\tag{463.6}
\]

每个这样的逆序只相差一numeric rank，端点不重复；所有其他带gap真noop，唯一gap2H−1一次交换它们。N可任意长、chains任意长；实际retained+old prefix在该源上逐pass0moves且扫描照付。N>=3H时示例给weighted moves Theta(N/H)，tau也Theta(N/H)，旧q-envelope却O(NH)。这不是所有schedules lower。该入口类band-only最优moves亦Theta(N/H)：basis upper2L−3，thin源lowerL−2；L2可用420遗漏primitive的ordinary witness给至少1。

不能把463.2的自有weight用于尚未完成较小义务的gap：取N3H、x_(kH+r)=3r+k（k0,1,2），此源持有H与所有old>=2H，但较小带内义务仍active。若先执行gap2H−1，真实W=H−1；其自有weight1乘(2L−3)=3，H>=5即被超过。当前最大deficit仍大，原bound无矛盾。Verifier核12个此反例。故递增history条件不可略，不能在实际颜色间免费重置retained class或重新定价。

### 七、独立验证与最终目标边界

新pure模块只读复用456模型，加入jointS窗口权重、actual reflected zero-block和far anchor核；thin源显式构造。独立verifier用原N普通array标准insertion：4051 ALLtiny合法入口，合计4132 retained entries；91304完整带word/363865真实pass，4084 exact全词mean与有理moment、4074 finite-jump有理界；9455实际ascending basis packing steps/4132完成history；1070far anchorchecks、100 ONE-global conditionalGreenchecks。

另45实际random acquisition-prefix+同输入basis transfers（576pass/5950C）、36 allsize thin sources/144整词，798真fixedprefix pass付18529比较；2376 scalar ALL-N不等式、12乱序价反例、3UNKNOWN无cost/input、1真实retained前提拒绝。新未Lean，旧frozen mutatingdriver未运行/修改。Allsize结论来自上述几何packing+保序+primitive支持证明，不靠有限测试。

主门槛仍是如何在所有合法完整schedules上高效取得/更新有利的S与barrier，并支付跨scale秩交通，而非只把此conditional最优当最终最优。463只完成该真实入口下的全N weighted接口；ALL input-independent schedules matching、一般atoms/Green线性gate、全N最终算法与次uniform ORIGINAL INPUT expected TOTAL仍OPEN/ACTIVE。
