# §543 同一有限随机 kernel 覆盖全部长度：conductor 时钟与共同期望场势

2026-10-16。Root自主继续整体问题。复用518的普通输入一步energy drift与519的
退火付款，新增由实际inversion-span barrier/conductor索引、**同一有限随机gap表
对全部N通用**的构造；其温度、支持、pass数都不随N增长。随后在539原始rank图
上取得一个共同的期望场dual。不是确定性最坏选词，不改善最终matching阶；
真实入口的取得费继续支付。主goal ACTIVE，未Lean/外部数学审阅。

### 1. 真实span barrier给普通rank位移上界

入口x为任意普通N-rank permutation，全部gaps≥c已真正保持，c≥1。等价地，
任何inversion物理跨度<c。一个key在位置i，左侧较大keys数与右侧较小keys数
都至多c−1，numeric rank与position之差是这两个数之差。因此

\[
 |x_i-i|\le\min(c-1,N-1),\qquad
 Q(x)=\sum_i(x_i-i)^2\le N\min(c-1,N-1)^2.
 \tag{543.1}
\]

不要求uniform INPUT或cofinite image的均匀分布。若入口保持cofinite S，取任何
真实conductor bound c，即全部整数≥c属于S，便满足假设。c1入口已经完全有序。
一般gcd>1的S本身没有此有限c；不能免费引用本节，需实际额外span条件或另证lift。

### 2. c决定的同一个有限预先随机gap表

固定H=2^14、A=2^64、α=8191/8192。c1取空word，1<c<H取单gap1。
c≥H时，从h0=c开始，凡h_t≥H就在输入出现前独立均匀取奇g_t∈[h_t,2h_t)，
并令h_(t+1)=ceil(αh_t)，最终接1。这个formal有限随机表只依c。
应用到N时删除g≥N的真正vacuous passes，其他次序原样保留。所有N的表来自
同一WORD law，不是分别按N重新证明一个不相容分布；删除操作只看N，不看input。

完整原始入口轨道满足

\[
 |w_c|\le2^{14}\operatorname{bitlength}(c)+1,\qquad
 \sup_{N\ge1}\sup_{x\text{持有全部}g\ge c}
 \frac{\mathbb E_{\rm WORD}[2W_{w_c}(x)+2N|w_c|]}N
 \le2^{51}\operatorname{bitlength}(c)\quad(c\ge2).
 \tag{543.2}
\]

物理word最后含1（N1时删去），故每条支持word确定排序全部该入口类。
实际C≤W+Bscan、Bscan≤N|w_c|，所以期望TOTAL=W+C+Bscan同由543.2支付。
这给O(Nlog(c+2))，且formalgap最大<2c、生成期望bit工作O(log²(c+2))，无N尺寸
的word生成工作。actual N数组的执行仍逐真实pass收费。未声称word最大INPUT
成本也有此上界。

### 3. 关键证明：跨越非法整band区间不借用518

若N≥2h_t，整band合法，518给条件于任意真实prefix的drift
E Qnext≤(1023/1024)Q+2^51 N h_t²。若2h_t>N，抽到的某些gap可能vacuous，
只用每个completepass的Q不增与普通rank cap Q≤N(N−1)²；不能使用整band drift。
两种情形以同一不变量接通：

\[
 \mathbb E Q_t\le A N h_t^2,\qquad
 A[\alpha^2-1023/1024]\ge2^{51},\qquad
 2h_t>N\Longrightarrow Q_{t+1}\le N(N-1)^2
                       <4Nh_t^2\le A N h_{t+1}^2.
 \tag{543.3}
\]

最后一步由4/α²≤A。起点由543.1直接满足不变量。每个非vacuous g≥h的完整
insertion pass，已有footrule界W_g≤2sqrt(NQentry)/g，故E W_g≤2^33 N；vacuous
pass为0，同样成立。仍按formalpass加2N只是松的已付款upper。
h≥H时ceil严格下降且hnext≤(1−2^-14)h，highpass数≤2^14 bitlength(c)。最后
high temperature<2H，末gap1的期望W<2^48N。与519相同有理常数付款得到543.2。
c<H时直接W1≤2N(c−1)，2W+2N<4HN，亦被统一常数覆盖。

因而这不是把519的N直接替换成c：543.3明确支付全部短N、截断bands和从2h>N
进入整band合法区间的步骤。所有N包括N≪c、N=2h及N=2h±1。

### 4. 同一个原始rank图上的共同期望场dual

cofinite入口S、任意真held q∈S，使用539的原始normalized rank图。对formal
word w定义f_w(e)=2W_edge,w(e)+2|w|；常数按每个revealed rank计费。
取同一c-kernel的有限期望bar f=E_WORD f_w。对每个普通入口的真实rank路径P_x，
Σ_P bar f=2E W(x)+2N E|w|（本构造formal长度固定）。由543.2及付费criticalcycle
桥的ordinary来源，有限max-plus对偶给

\[
 \rho(\bar f)\le2^{51}\operatorname{bitlength}(c),\qquad
 \exists H:\quad\bar f(u,v)\le\rho(\bar f)+H(v)-H(u)
                 \quad\text{在全部原图edges上}.
 \tag{543.4}
\]

证明若一个cycle平均超过该值，支付固定进入/退出桥并重复，便给真正普通入口
违反543.2；所以所有cycle平均受控，标准有限图longest-path dual提供H。
H针对**整个期望field**共同存在，不按input或cycle分别选。q不同表示也保持
同一physical期望intrinsic价格。图可以很大，存在性不等于高效计算证明。

重要量词边界：这里是ρ(E f)，不是E ρ(f)，也不是min_wρ(f)。不能仅由543.4
选择一个worst-case小价格的确定word。§541仍需word-specific noncarry势和小carry
moment；本节提供其可利用的共同均值基准，尚未证明所需fluctuation envelope。
INPUT平均固定化或对每个input单独挑word也不填上这个缺口。

### 5. 验证、可用范围与下一全局义务

新纯模块`scratch_root_conductor_random_kernel.py`给c-only plan、同一随机表的
各N实际删除、参数证书，并能对provided有限lottery精确构造bar f、返回其all-edge
dual及sharp cycle price。provided支持不冒称生产law；后者支持可能极大。
资源不足UNKNOWN，不输出部分表/部分图的上界。生成仅无偏bits承担概率证明。

新独立verifier terminal0：130479全部小ordinary barrier histories，1024205
numericrank位移界，32同randomtape跨长度formalword，51828精确large-to-legal
能量步，4条production h=2^14附近的完整真实历史，180literal mixture rankfields，
6付费expectedfield criticalcycle普通来源，3UNKNOWN。小c的测试使用真实production
fallback，不把缩小H的玩具轨道当作production定理；allsize由543.1–4证明。

此节的正向全局意义：任何paid prefix一旦真正建立有限span/conductor，就能
接一个长度只由conductor决定、统一所有N的随机kernel，并在同一rank图上得到
共同均值势。若prefix随机，条件于真实输出/已证barrier再用同一个独立预抽kernel，
prefix全部费用相加。最终仍需控制wholeword fluctuations，提取一个输入无关
的确定schedule，并把其comparisons/scans压到最终匹配阶。主目标没有缩小。

| 文件 | SHA-256 |
|---|---|
| scratch_root_conductor_random_kernel.py | 41d399e5e5ac87451a5096d96f2296c8eab530551f932c52a7aabc4ed247c144 |
| verify_root_conductor_random_kernel.py | 22ebfe43a98db46b49d5e06414f305be62852d0208404cae15f46431016ea8f8 |
| scratch-root-conductor-random-kernel-audit.json | 33c76e6850862c6f077630cf233c90f88d72e2b98c5ef89864364bf3f12df053 |
