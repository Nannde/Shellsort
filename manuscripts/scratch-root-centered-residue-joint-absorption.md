# §537 sharp 居中 rank×residue 误差与共同旧能量吸收：非嵌套 frame 的尺度无关线性切换价

2026-10-16，root 独立续536。主要正向结果：两层真实 local-rank
位移的共同误差可以精确居中，常数恰为此前 triangle estimate 的一半；
显式有限普通来源达到任意一端点。保留同一 key 上的两层向量，再
complete square，可把一类非嵌套分析 frame 的切换费统一压到线性 N，
并对同时放大全部物理 gaps/frame 的任意尺度保持相同单位价格。
证明适用于全部 N、不等长 residue chains、所有实际 word 的相应
checkpoint；不是只在一个无限向量模型上操作。

新未 Lean/外部独立审阅，不主张一般 discrepancy、平方配方或经典
energy-to-inversions 方法的优先权。主 ALL-schedule 渐近 matching
仍未完成，goal ACTIVE。536 的弱界继续成立；以下替代它的简略
boundary-counting 论述，给出可逐项重建的精确共同 rank-cut 证明。

### 1. 一个真实 key，两个真实抽样 cut

先在物理 h-chain 内缩放。输入真 q-sorted，旧/new frames 为 e/f，
且 gcd(q,e)=gcd(q,f)=1。每条 q-chain 在 numeric key 阈值之下恰为一个
prefix。固定当前 key 的物理 row i：其所在 q-chain 的 LOW-prefix
恰止于它之前，故这一条 chain 没有 rank-cut discrepancy。

对其余 q-chains，用 rho=1,...,q-1 表示该 chain 第一个不小于 i 的
物理位置与 i 的距离；它们恰好各出现一次。相对这个位置，完整
physical prefix 与 numeric LOW-prefix 的长度差为一个有符号整数 t。
沿 q-chain，抽样到 frame e 中当前 key residue 的 rows 满足
q*j+rho=0 mod e；f 同理。因此，对 signed interval [0,t)，记
C_e,rho(t)、C_f,rho(t) 为两种抽样的 signed counts。以同一 keys 索引，
令 u_e/u_f 为其真实两层 local row displacements，则

\[
 e u_e-f u_f=-\sum_{\rho=1}^{q-1}H_\rho(t_\rho),
 \qquad H_\rho(t)=eC_{e,\rho}(t)-fC_{f,\rho}(t).
 \tag{537.1}
\]

这是同一 numeric rank cut 上的恒等式，不是对两个独立极值输入比较。
若链在数组端点处截断，实际 t 的可选区间只缩小，不扩大下面的范围。

### 2. q 个颜色边界的精确居中，常数减半

写 g=gcd(e,f)、L=lcm(e,f)，v 是 q 在 mod L 的逆元（L1 时平凡）。
令 R(w)=(w mod f)-(w mod e)。每个 w 的两项余数同模 g，且 CRT 给
R 的精确范围 [-(e-g), f-g]。上述 signed prefix count 可直接写成

\[
 H_\rho(t)=R(t+\rho v-1)-R(\rho v-1),\qquad
 \sum_{\rho=1}^{q-1}R(\rho v-1)=\frac{(q-1)(f-e)}2.
 \tag{537.2}
\]

第一式由每个 residue 的 floor count 相减而得，对负 t 也成立。
第二式将 rho 与 q-rho 配对：二者的参数之和为 -1 mod L，因而对
每个 m=e,f，两余数之和为 m-1。若 q 偶数，中间 rho=q/2 的项自身
配对；此时 e,f 都是奇数，整除性没有例外。

把每个 H 的上下端点相加，再用537.1，得到精确 uniform 常数

\[
 |e u_e-f u_f|\le D(q;e,f):=
       \frac{(q-1)(e+f-2\gcd(e,f))}{2}.
 \tag{537.3}
\]

D 总为整数。相比按各 q-chain 独立取绝对值再相加，精确居中把
界减半；这里的各 chain 的 numeric cut 可以不同，但必须对应
同一个 key，配对的 physical baseline 已由537.2共同消除。

常数对全部有限普通输入是 sharp 的。取 key 物理位置 i=qL、
数组长度 qL+1。own q-chain 的 LOW count 取 L。对每个其它 q-residue
rho，选一个 count c_rho in [0,L) 使537.2的 R 达到同一端点；CRT
保证能选到。给所有这些 LOW prefix sites 按物理序赋最小 ranks，
给 i 赋下一个 rank，其余 sites 按物理序赋较高 ranks。所得是一个
真正 q-sorted 普通排列，在指定 key 上精确取得 +D 或 -D。

实现用非互素 CRT 的两端点，O(qL log(qL)) 展开；没有枚举所有
q-sorted inputs。这个 sharpness 是单 key discrepancy 常数的
sharpness，不声称 N 个 keys 可以同时达到它，更不把 N 个独立极值
当作一份输入的实际费用。进一步沿任意 h-chain lift，可用长度
h*q*L+1 的一份普通排列实现物理 anchor hq、frames he/hf 的相同常数；
其它 h-chains 只放递增且秩区间分离的填充，所有 anchor orders 真持有。

### 3. §536 的全输入能量传递得到严格加强

令实际 anchor a、目标 frame d，h=gcd(a,d)、q=a/h、m=d/h。应用
537.3的 e1/fm，误差 eta=(q-1)(m-1)/2。对同一输入，A=E_h(x)、
V=hN eta^2/2；Cauchy 给

\[
 E_d(x)\le\frac{(\sqrt A+\sqrt V)^2}{m},\qquad
 \eta=\frac{(q-1)(m-1)}2.
 \tag{537.4}
\]

与536相比，V降为原先的四分之一。A可用任意真正有效的 coarse cap
替换，包括533的 exact held-anchor cap、530 joint CRT、534的 global
传播；没有从 observed input 选择 actual gaps。energy 是整数，接口
用 exact rational/surd floor，不用浮点数当证书。

例如 N1000、held anchor5、frame3，使用同一个533 coarse cap：
536上界23342981，新上界22846657；它们都是 ALL-entry 上界，不是
声称实际最大值等于其中任意一个。centroid source 的下界校准可用
相反的 norm triangle 得到；自定义 coarse cap 时不输出伪 lower witness。

### 4. 同一 key 的共同向量保住旧负能量

现在取真实已持有 anchor a，旧/new frames E/F 满足
gcd(a,E)=gcd(a,F)=h。令 q=a/h、e=E/h、f=F/h，仍有 q 与 e/f 互素。
令 vectors z=e*u_E、w=f*u_F，按全部原始 keys 同时索引。则
E_E=h||z||²/(2e)、E_F=h||w||²/(2f)，且 ||w-z||²<=N D²。

给 exact positive prices alpha、beta，写 A=alpha/e、B=beta/f。
若 A>B，直接完整平方得到

\[
 \begin{aligned}
 \beta E_F-\alpha E_E
  &=\frac h2\left\{-(A-B)
       \left\|z-\frac{B}{A-B}(w-z)\right\|^2
       +\frac{AB}{A-B}\|w-z\|^2\right\}\\
  &\le\frac{hN}{2}\frac{AB}{A-B}D(q;e,f)^2.
 \end{aligned}
 \tag{537.5}
\]

负项取自同一 checkpoint 的旧向量，不是把两个 independently
attained endpoint maxima 相减。这个 upper 不用 N³ 的独立 energy cap，
也不用指数大小的 retained rank graph。frames 相同、beta<=alpha 时
整个切换非正；A<=B 的其它情形不套此结论，接口返回 NOT_APPLICABLE，
仍可使用534/536的其它合法上界。

### 5. 对 growing gaps 的 simultaneous dilation，不藏 block 端点费

固定整数 q,e,f,c,d，gcd(q,e)=gcd(q,f)=1，e|c、f|d、df>ce。任意
正整数 H、任意 N，只要实际 passes Hc/Hd 合法且当前真持 Hq-order，
取分析 frames He/Hf 和实际价格 alpha=1/(Hc)、beta=1/(Hd)，537.5成为

\[
 \frac{E_{Hf}}{Hd}-\frac{E_{He}}{Hc}
       \le N\frac{D(q;e,f)^2}{2(df-ce)}.
 \tag{537.6}
\]

单位价完全不依 H，也不要求 N 整除任何 gap。这里所有物理 h-chains
都已经包含在向量范数中，没有分别最大化每个 block 后忘记 stitching
边界。举例 q5、e2、f3、c4、d3，D6，右端恰为18N；旧未居中的
triangle estimate给72N。任意 H 同时放大仍为18N，不是18NH。

这是一条新正向、全尺寸的非嵌套切换预算。它不免除实际 Hq-order
的取得前缀，也不免除 Hc/Hd 本身的 moves 与 scans；只是允许分析
frame 切换不再重复购买一份独立的巨大 energy cap。

切换也不总非正：x=(1,3,2,0,4,5) 真持5/4-order；实际执行prefix(5,4)
付0moves、3comparisons/3scans，随后 frame2/price1/4 到 frame3/price1/3
的切换恰为1/2。故没有把线性正预算擅自改成免费或自动负项。

### 6. 整条 word 的实际计费，分析坐标不改变算法

沿532/533，任意固定合法 word g_1,...,g_T，选 e_t|g_t 分析框架，
每个实际 pass 都有 E_(e_t)(before)-E_(e_t)(after)
=g_t(W_t+X_t)，X_t>=0。任意 checkpoint 切换的已证明 upper B_t
（可取537.5、534或536任意较小合法界）给

\[
 W_{\rm word}\le
   \frac{E_{e_1}(x_0)}{g_1}+\sum_{t=1}^{T-1}B_t,\qquad
 C_{\rm word}\le W_{\rm upper}+\sum_t(N-g_t),\quad
 {\rm TOTAL}\le2W_{\rm upper}+2\sum_t(N-g_t).
 \tag{537.7}
\]

完整等式的终端 energy 与 local rank-span excess 是非负退款；这里
discard它们只是 upper，不把它们重复用于其它费用。pure helper保留
真实 prefix additive closure，DP只依 word/N/entry class 选 frames，
并保留531单趟上界、534一次未来 Inv cut 及536旧证书的最小值。
默认入口是所有普通输入；显式 entry_generators 的 conditional 调用
必须另付取得前缀，不能拿 conditional upper 冒充 original upper。

随机测试中可改善 raw frame上界，但尚未找到使最终混合 word 上界
严格低于536的示例，因此不宣称完整算法渐近或 finite最优记录提高。
537.6这个解析的尺度无关正预算成立，不依赖找到该示例。

### 7. 正确的 local-energy 到 actual moves 转移，以及草稿撤回

对同一个 d-pass entry，令 s_i 为该 key 在自身 d-chain 中的较小
inverted partners 数。其 numeric LOCAL rank spans互不相同，至少
1,...,s_i。因为 E_d/d 等于全部这些 inverted pairs 的 local-rank
span和，W=sum s_i，Cauchy给

\[
 \frac{E_d}{d}\ge\frac12\sum_i s_i(s_i+1)
       \ge\frac12(W^2/N+W),\qquad
 W\le\left\lfloor\sqrt{N^2/4+2NE_d/d}-N/2\right\rfloor.
 \tag{537.8}
\]

可以再与 universal reverse-chain inversion cap取min，并加上本趟的
全部 N-d scans 给comparison upper。没有再次除以物理 gap 的平方：
local displacement已经按chain rows计。此前未登记的537草稿误写
sqrt(8NE_d/d³)，已撤回；N600、held2、frame9的真实普通centroid输入
支付5016moves，而错误式只给2690，新正确upper11546。该错误从未
登记进535/536，冻结文件和它们的哈希不受影响。小规模通过不是公式
正确的证明；本节重新从实际 rank-span 逐项计数推出正确尺度。

### 8. 新的复现和未完成的最终义务

新文件：centered_residue_transport纯模块、joint_anchor_absorption
整word证书模块、已修正anchor_move_transfer，以及独立new537 verifier。
资源不足返回UNKNOWN，无partial input/cost；premise不满足返回
NOT_APPLICABLE或ValueError，不生成伪证书。

最终new537 verifier通过：708个primitive参数/96323个独立prefix
counts、1826个exact普通sharp sources、40个不等长physical lifts；
11345个真anchor-held小入口、316176个jointframe cases、2183980个
逐key误差、77412个energy/moves caps、238764个signed吸收；
80个varied nonmultiple入口、56条actualtransport moves历史、72个
strict energyenvelope改善；40个fixedword certificates/160条独立完整
排序历史/1896个真heldsamehistory switches；6个simultaneous dilations
含H=2^1000、1个positive实际切换校准；1个撤回草稿的真反例回归、
5个UNKNOWN/5个非法/2个premise不适用。最终terminalexit0。

本节是正向的sharp共同rank×residue接口和尺度无关切换价，不只是
排除某个势函数。但全部N的完整schedule仍需证明：初始/prefix取得费、
所有divisor atoms、跨尺度budget总和、共同actual occupation和全部
comparisons达到最终matching阶。当前没有这条全局总预算，故不得把
537.6条件上界改写成一般Shellsort的O(NlogN)构造或goal完成。

| Frozen implementation / verifier / audit | SHA256 |
| --- | --- |
| scratch_root_centered_residue_transport.py | 05f925a4c09e6ef801710fc7f45b03c5f40dc577f358bbb17037a1775b55c419 |
| scratch_root_joint_anchor_absorption.py | 2df03b593b29257fa269fdad70836d5def9e4f1496f5e37d376ae7ed08334a56 |
| scratch_root_anchor_move_transfer.py | 9adf957e0c1a45fcf2b8116f683e683b5137b34902d0a7a6035a61820df27ebb |
| verify_root_centered_residue_joint_absorption.py | 81a11d99000450fe16975a0a004aa6b0269ddc99731cfc44417df97edecd16f3 |
| scratch-root-centered-residue-joint-absorption-audit.json | 46f4912964bcbd289c164266ebb160ce8e5e0a49da2b5da2bd2089c0e98cf3d1 |
