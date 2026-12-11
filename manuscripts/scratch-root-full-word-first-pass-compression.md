# 任意整条word的首趟精确支付与条件rank-state压缩

2026-10-11。Root 独立续推 §§306–307。这里不是免费假设small-width入口：首趟从任意输入的费用被精确支付。任意整条word (h,Q)的rank-to-go oracle可将完整位置mask压缩成每个初始h-chain的low数量，加上一个显式的首趟comparison修正。

新增未Lean验证，无首创声明。该定理给全word精确source lift及条件值函数压缩；当h随N增长时维数仍可很大，未给最终最优渐近复杂度。

## 1. 首趟的完整source lift

N个位置，首gap h>=1，chain r的长度n_r，r=0,...,min(h,N)-1。令

    A_h=sum_r binom(n_r,2).

每个chain的insertion成功交换不超过binom(n_r,2)，key comparisons也不超过该数，
因为第k个非根插入最多k次key比较。对任意h-sorted输出y，把它在每个h-chain内
完全反转得到x。执行h-pass恰恢复y，且该首趟W_h(x)=C_h(x)=A_h。
这对任意输出的跨chain秩分配都成立：改变的是链内排列，而非各链拥有的rank sets。

所以对任意固定后缀Q、任意各pass非负权重alpha_j,beta_j有

    max_x sum_(j>=0)[alpha_j W_j+beta_j C_j]
      =(alpha_0+beta_0) A_h
         +max_(y h-sorted) sum_(j>=1)[alpha_j W_j+beta_j C_j]. (FP1)

上界对每个真实x成立；下界由同一个最大后缀输入y的链内反转x实现。
这里可以相加两个最大值，有明确共同source构造，未依靠默认相容性。
固定后缀含任意乱序/重复gap、gap>N均可，最终gap1不是证明前提。

这与一般“在已执行多个prefix后分别最大化prefix与suffix”不同。这里只有首趟
且无入口历史限制，任意h-sorted y都有达到同一首趟费用的合法反向source。
已有额外order约束时，这个source可能违反约束，FP1不作无条件扩展。

## 2. 条件rank状态的首趟remaining费用也有闭式

使用§306的辅助rank-revelation路径。已揭示的初始位置集合为I，所有这些tokens
的ranks都比未揭示tokens小。它们内部先后次序可任意，今后费用的edge oracle只用I。
在初始h-chain r中，记

    a_r=|I intersect chain r|, M_r=n_r-a_r,
    ell_r=最早已揭示token的链内下标；若该链尚未揭示则ell_r=n_r.

ell_r之前所有位置都未揭示，故0<=ell_r<=M_r。对首趟尚未计费的成功交换，
只剩两个endpoints都未揭示的inversions，最多binom(M_r,2)。

对首趟尚未计费的失败comparisons：最早已揭示位置之后的未揭示tokens共M_r-ell_r个，
每个必有较小earlier token，失败comparison恒为1。之前的ell_r个未知tokens则没有
已揭示的较小前驱；若其中某个token产生失败comparison，必须有一个较小的未知
earlier token。因此每次新增失败可注入到一对未揭示tokens的noninversion，
按物理较晚endpoint区分便不会重复。令D为未揭示pairs的noninversion总数，则

    W_remaining_h <= binom(M_r,2),
    C_remaining_h <= binom(M_r,2)-D+(M_r-ell_r)+D
                  =binom(M_r,2)+M_r-ell_r.

将所有未揭示tokens在各链内按物理位置从右向左揭示，恰让未知pair全为逆序，
ell_r之前没有新增失败、之后每个失败一次，同时达到以上两界。
这些链内揭示顺序可以按任意指定的颜色/chain arrival序列交错；两种界都不依赖
这个跨chain到达序列。因此对首趟非负weights的精确最大remaining费用为

    H_h(I)=sum_r[(alpha_0+beta_0)binom(M_r,2)
                         +beta_0(M_r-ell_r)].           (FP2)

这个conditional term不可省略：I非canonical时beta_0(M_r-ell_r)可能正。
I=empty时ell_r=M_r=n_r，所以首趟source公式FP1没有额外失败修正。

## 3. 后缀所有remaining rank费用只依赖count vector

首趟h-sort把I送到每个chain的最左a_r个位置，记这个binary mask为B(a)。
下一未揭示token若来自chain r，其首趟后marked位置必为r+h a_r。
它在全部后缀Q中的§306 marked费用记为g_Q(a,r)，包含所有给定pass weights。
g_Q与原token在该chain的具体初始位置无关，也与I的具体holes无关。

令U_Q(a)为从count vector a到满容量vector n、每步将一个未满坐标加1、
以g_Q为edge weight的最长path值。这里只把后缀放在h维count grid上；
它的每个完整path与剩余秩在首趟输出中的真实分配一一对应。

定义完整mask上、整个word尚未收费的rank-to-go exact value为V_(h,Q)(I)。则

    V_(h,Q)(I)=H_h(I)+U_Q(a(I)).                        (FP3)

证明上界由FP2及后缀count投影。反向：取U_Q的任意最大count path，
按此颜色路径依次选每个初始chain最右的剩余位置。这样实现相同后缀count path，
同时在所有chains达到FP2的remaining W/C，所以一个共同未来rank completion达到FP3。
这证明的是精确条件值，不只是source upper；不需列举完整2^N masks。

对于moves-only首趟权重，H_h仅依赖a，整个exact remaining value完全count-lumpable。
comparisons还需要ell_r，然而只有显式FP2修正依赖它，不进入U_Q的状态维数。
重建source最大输入时各初始chains依次从右到左选取，FP1的reverse source自动出现。

## 4. 多项式固定首gap oracle，以及真正未解决的维数

count graph节点数prod_r(n_r+1)，每点至多min(h,N)条edge。
一次g_Q可用§306的一条binary轨道与marker在O(|Q|N)常规数组操作内求出。
因此可在

    O(|Q|N min(h,N) prod_r(n_r+1))                      (FP4)

时间求任意首gap h的完整word精确加权worst，并重建同源actual输入。
这是包括首趟费用的任意输入定理，比仅给h-sorted入口的suffix oracle更明确。
但不是polynomial all-input Shellsort optimization：h固定才是固定维度，
而固定h的首趟本身已有A_h=Theta(N^2/h)最坏费用。
目标近线性polylog费用要求h较大，prod(n_r+1)仍可能指数增长。
所以FP3保留了真正困难，没有把“需要small width”的费用问题悄悄删掉。

一般Q的U_Q仍需count-grid longest path；FP3只解析消除了首趟的mask排列自由度。
它不提供U_Q的uniform small-entry表达，也不自动消除后续非整除pass的混合项。
下一节的两趟例子给一个完全闭式的positive test，而不冒充最终schedule。

## 5. 完整word (2,1)有精确两分支二次势

令n_0=ceil(N/2)、n_1=floor(N/2)，a,b分别是I的even/odd数量，
M_0=n_0-a、M_1=n_1-b。这里只计moves。
首趟remaining费用是binom(M_0,2)+binom(M_1,2)。

首趟后的两条已知列表交替出现；沿剩余rank path，选择even的final gap1 reward为
(a-b)_+，选择odd的reward为(b+1-a)_+。沿用§138已证明的两列表max-branch公式，
后缀exact remaining maximum为max(Q_A,Q_B)，其中

    Q_A=(n_0-a)(n_0+a-2b-1)/2,
    Q_B=(n_1-b)(n_1+b-2a+1)/2.

因此完整任意输入的条件exact potential为

    V(I)=binom(M_0,2)+binom(M_1,2)+max(Q_A,Q_B).        (FP5)

这只是两个二次多项式的最大值。某个branch在inactive region可负，max仍是正确值。
每条原mask rank edge的第一趟reward为较早未知同parity位置数，最多M_r-1；
首项binom(M_r,2)减去对应边后的值恰M_r-1。§138后缀max支付该颜色的最终reward。
故FP5支付所有whole-word edges。选该颜色最右未知token，又在后缀exact Bellman
中选一个取等edge，可让整体取等，直接核实其条件exactness。

这既没有枚举2^N节点定义V，也没有把多项式近似误认为精确：FP5是显式closed form。
首趟W已经计入，不是前缀固定class的免费terminal bound。

N=2m时完整worst moves为(3m^2-m)/2；N=2m+1时为(3m^2+m)/2。
这些两趟quadratic规模不构成最终optimal complexity进展，只用于证明新全word接口
确实能有小分支的exact势，而不是形式上永远指数。

若要核comparisons，此时首趟两种费用共同最大。最终2-sorted输入的非根records
只有一个可能：odd链首元素是否小于even链首元素。even N时先揭示odd全列表的
endpoint同时最大化moves与comparisons，最终record数1；odd N时先even列表同时
最大两者，record数0。因此完整max comparisons分别为maxW+N-2（even）和
maxW+N-1（odd）。这可由§138在首次even/odd arrival后的条件公式直接验证：
N=2m时first-even条件maxW1=m(m-1)/2，first-odd条件maxW1=m(m+1)/2；
N=2m+1时两种first-color条件均为m(m+1)/2，record较少的even-first胜出。

## 6. 独立审计与意义

`verify_root_full_word_first_pass_compression.py` 不导入旧 verifiers。
2520个任意h-sorted输出各构造首趟reverse source并实跑；N<=6各种有限后缀
1776个W/C/W+C完整worst objective checks与FP1精确一致。
224组任意非负per-pass weights和乱序/重复/超长gap后缀，对全部16256个mask states
将FP3与未压缩完整rank Bellman逐点比较，全部一致。

FP5对N2至16全部131068个mask states与完整DP相等，983040条edge inequalities
全过；N<=8所有排列的完整(2,1) moves/comparisons source公式也通过。
另一个同audit中的degree检查在伴随说明文中解释，不混淆这两个结论。

这里得到的是一个真正支付首趟、保留同源整个word的精确压缩定理，并展示whole-word
supersolution可以由少量分支构成。最终所需的是将类似压缩推广到有用的大h schedules，
或在共同rank/actual交通中建立更强的uniform预算；尚未给出这样的推广。
