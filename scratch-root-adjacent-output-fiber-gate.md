# 相邻输出秩交换能放大条件前缀费用：精确 gate/occupation 风险律

2026-10-11。Root 独立接 §307 whole-input rank-Lipschitz 与 §§309–311 output fibers。
研究能否用相邻 output rank 的局部平滑性控制非整除前缀的 conditional max/risk。
答案是否定的，而且只需固定两趟 (2,3)，无需随 N 增长的增量。
本文同时给一个完整可计算的 output-family 风险律，保留 rank occupation。
未 Lean 验证，无首创声明，最终 all-word 最优复杂度仍开放。

## 1. 真实输出族和所考察的条件值

取 N=2m，m>=1。对 S subset {0,...,m-1}，定义普通 permutation

    y_S=(每个 j 的 physical pair (2j,2j+1)，若 j in S 则互换这两个 keys).

所以其按 numerical rank 递增读取的 parity colors 是：j notin S 时 AB，j in S 时 BA。
所有 y_S 同时 2/3-sorted，ordinary inversions 恰 |S|；gap1 移动数为 |S|。
它们都属于实际 prefix (2,3) 的 image，至少以 y_S 自身为原始输入。
S 的变化不是 token initial-position labels 的任意修改，而是具体互异数值秩排列。

令

    G_S(X)=sum_{z in Fix(2), F_3 z=y_S} X^W_3(z),
    H_P(y)=max_{x:F_(2,3)x=y} W_(2,3)(x),
    R_P(y;X)=sum_{x:F_(2,3)x=y} X^W_(2,3)(x).

这是同一个 output fiber 上实际费用的 max 与完整生成函数，不是只数 raw preimages。

## 2. 反像恰为二态 band occupation，spikes 是换 band 的 gate

复用 §273 精确 fold F_3(h)=-1+min(v,6-v)、v=(h+1) mod6。
一个 z in Fix2 由同一条 rankheight path h_0=0,h_(2m)=0、unit steps±1 给出。
其 q3 output 是逐 cut F_3(h_tau)。y_S 的 even cuts 高度0，odd cuts 在
j notin S 时为1、j in S 时为-1，从来没有高度2。

从 h0=0 出发，若 h 到达2或-4，输出就出现2；unit path 不能跳过这些点。
所以所有 preimage heights 必在 [-3,1]。这个范围中：

    F3(h)=0 iff h=0 or -2,
    F3(h)=1 iff h=1 or -3,
    F3(h)=-1 iff h=-1.

定义 b_j in {0,1} by h_(2j)=-2b_j。端点 b0=bm=0。
AB block 的中间高度只能是1（band0）或-3（band1），所以 b_(j+1)=b_j。
BA block 中间高度必须-1，左右 b 可任意，所以 j in S 是唯一可换 band 的 gate。

§273 directed gross actions也可直接在这四种 heights 核：

    g_A(h)=max(0,ceil((-h-1)/3)),
    g_B(h)=max(0,ceil((h-2)/3)).

AB 在 band0/1 的费用为0/1。BA 的四种 transitions 0->0,0->1,1->0,1->1
费用依次0,0,1,1。故统一地，每个 block 的实际 W3 contribution 都恰是旧 b_j：

    W3(z)=sum_(j=0)^(m-1) b_j.                        (FG1)

不是用高度面积估算，也不是 endpoint transport；这是 actual q-chain inversion 计数。

## 3. 完整 conditional move law、最大值和首趟实际费用

将 S 排成 s1<...<st。没有至少两个 gates 时，b 全0，唯一 preimage z=y_S，费用0。
t>=2 时，每段 b_j（j=s_l+1,...,s_(l+1)）可以独立选0或1，长度为
Delta_l=s_(l+1)-s_l，其外 forced band0。于是逐系数 exact：

    G_S(X)=prod_(l=1)^(t-1)(1+X^Delta_l),
    #fiber=2^(t-1) for t>=1, else1,
    max_(z in Fix2,F3z=yS) W3(z)=diam(S)
      := maxS-minS for nonemptyS, else0.               (FG2)

这里 diameter 是所有 independent occupation segments 的长度和，不是选择不同
实际 sources 的费用相加；所有 segments 同时 band1 给一个合法 rank path attainer。

设 M_m(X)=prod_(j=1)^m(1+X+...+X^(j-1))。首趟 gap2 对任意固定 2-sorted
target z 的 inversion polynomial 都相同，为 M_m(X)^2（两条 physical chain 的
permutations，复用 §271）。每个 z 沿 even/odd chains 反序，可同源支付
U2=m(m-1) moves，并恢复该指定 z。故

    R_P(yS;X)=M_m(X)^2 G_S(X),
    H_P(yS)=m(m-1)+diam(S).                           (FG3)

对任何 fixed suffix 的实际输出费用 D_tau(yS)，限制此输出族的完整 max 也 exact：

    max_(x:F_Px in {yS}) [W_P(x)+D_tau(F_Px)]
      =m(m-1)+max_S [diam(S)+D_tau(yS)].               (FG4)

任意目标 yS 的最大 fiber 输入分别存在，因此上述 max 量词与 source 构造相容。
未把整个 Fix2 output class 替换成这个薄子族；FG4 仅在明写的 restriction 内成立。

## 4. 一次 output adjacent numerical-rank swap 造成线性费用/risk跳跃

取 m>=3、S+={0,m-1}、S-={0}。两个输出仅在最后 physical pair 上不同：
交换 numerical ranks 2m-2 与2m-1，即 y+ -> y-，是合法 rank Cayley graph 的一条边。
FG2/FG3 给

    H_P(y+)-H_P(y-)=m-1=N/2-1,
    R_P(y+;X)/R_P(y-;X)=1+X^(m-1).                   (FG5)

因此即便 fixed word 只有 (2,3)，conditional-max 函数的 rank-Lipschitz 常数至少
N/2-1。不能把 §307 的 whole-original-input 常数1转移到 output fiber maximum。

在 X=e^theta>1 时 log risk difference=ln(1+e^(theta(m-1)))，增长 Theta(theta N)
（thetaN大时）。按各 fiber 真实原始输入数归一化，first M_m 归一化后消掉，得到

    ln E_(fiber y+) e^(theta W_P)
      -ln E_(fiber y-) e^(theta W_P)
       =ln[(1+e^(theta(m-1)))/2].                     (FG6)

所以这不只是 raw fiber cardinality 不同；raw ratio 仅2，费用 weighting 会指数放大。
即使 theta=(lnlnN)^2/lnN，局部 log risk slope 仍线性阶 thetaN。

§307 同时给一个实际 lift 边界：取 y+ 的 prefix-maximizing 原始 x+，任何映到 y-
的原始 x- 都有 W_P(x-)<=m(m-1)，而 W_P(x+)=m(m-1)+m-1。
Whole-input W_P 的 rank-Lipschitz 常数1迫使

    distance_rank(x+,x-)>=m-1.                       (FG7)

所以邻接输出不能保证 conditional-max input 能以常数次初始 rank swaps lift。
并未否定输出 map 自身的 nonexpansive/retraction 性质，也未否定 §307。

## 5. Actual comparisons 也有线性 conditional amplification

对任意 2-sorted 输入，odd q-chain 的两个 parity subsequences 都递增；chain 内
除 root 外，新的 minimum record 只可能是另一个 parity 首次出现，故每chain至多1。
对 q3，nonroot records R<=3，标准 insertion 真实计数是

    C3=W3+(2m-3)-R.

S- 单 gate 时唯一 z=y-，gap3 inert，W3=0、R=0、C3=2m-3。
S+ 存在 W3=m-1 的具体 z，因此 max C3 >=3m-7。
首趟每链的 ordinary insertion comparison maximum 是 binom(m,2)，反序对每个
target 同时达到（m1亦为0）。所以 conditional prefix comparisons satisfy

    max_(F_Px=y+) C_P(x)-max_(F_Px=y-) C_P(x)>=m-4.     (FG8)

这是 lower，不声称 exact comparison law 与 move FG2 相同。费用指标没有混淆。

## 6. Positive compression：完整 gate family 的二阶 occupation matrix

将 spike indicator j in S 的活动记为 Y，block move exponent 记 X，bands b_j,b_(j+1)
的 exact local transition matrix（row=oldband、column=newband）为

    T(X,Y)=[[1+Y,Y],[XY,X(1+Y)]].

Nonspike仅允许sameband，spike允许全部transitions，统一fee=X^oldband。
所有真正的共同 rank paths b0=bm=0 与 S choices 各出现一次，所以

    sum_S Y^|S| G_S(X)=(T(X,Y)^m)_(0,0).              (FG9)

这不是 single-center laws relaxation，不独立最大各cuts，矩阵 state 共享 actual band。
有首趟风险时乘 M_m(X)^2；若加完整 suffix gap1，因为 W1(yS)=|S|，取Y=X即

    sum_(x:F_(2,3)x in {yS}) X^W_(2,3,1)(x)
       =M_m(X)^2 (T(X,X)^m)_(0,0).                   (FG10)

restricted suffix maximum 为2m-1（m1为1），由 S全体、所有内部 band1 同源达到；
完整 restricted word maximum 再加m(m-1)。这不等于 unrestricted wholeword max。
X=Y=1 时 (T^m)00=(3^m+1)/2，给全部 inverse Fix2 输入数量；有首趟则再乘(m!)²。
Y1的 Perron eigenvalues=1+X±sqrt(1-X+X²)，故 risk asymptotic可直接计算，未被
重命名为最终复杂度解。新增结构意义是：一个 output gate 能改变长区间 occupation，
而不是每个相邻 output 边仅造成局部费用变化。

## 7. 同一 gate 可嵌入多对数预算的实际前缀

原 prefix (2,3) 自身费用 quadratic；这一点不能省略。可以精确 scaling/并行嵌入：
取任意 d>=1、N=2md，prefix P_d=(2d,3d)，其 d 个 physical modulo-d classes
各自执行长度2m的 (2,3)。每class分配一个连续 numerical-rank block，内部按以上
yS或其 maximizing preimage。class0 取 y+/y-，其它classes取 sorted local identity。
两整体outputs仅差 class0 内 numerical ranks2m-2、2m-1 的交换。
因为classes真正独立，给定最终ranksets的first/suffix fibers亦独立，故

    H_(P_d)(Y+)-H_(P_d)(Y-)=m-1,
    R_(P_d)(Y+;X)/R_(P_d)(Y-;X)=1+X^(m-1).           (FG11)

所有原始输入上的这个prefix比较数有明确安全upper（任意ranksets，非只上述源）：

    max W_(P_d)<=d[U2(2m)+U3(2m)]<=5Nm/6,
    max C_(P_d)<=5Nm/6+2N,
    max W_(P_d)>=d U2(2m)=N(m-1)/2.                  (FG12)

upper用各pass独立chain inversion ceiling，只作upper不声称同源sharp；lower first
reverse实际可达。因此prefixworst为Theta(Nm)。m(N)取任意增长的多对数 scale，
这些输出条件势依然有增长的 rank-Lipschitz 下限m-1，而 prefix 只付 O(Nm)预算。
尤其 m=Theta((lnN/lnlnN)^2) 时，prefix预算在最终Poonen matching目标阶内。
可取 N=2md subsequence；未宣称每N都有此 exactdivisibilityexample或该prefix排序全输入。
这补上了“只在quadratic prefix上失败”的疑问，仍没有证明低预算history都必然出现gate。

## 8. 核验与最终问题的边界

独立 verifier 直接枚举 Fix2 的所有 parity rank sets、执行实际 insertion并分output fibers；
另一实现从 band paths 构造普通数组，不导入 frozen fold verifier。
17576 Fix2输入、510全部spikefibers、4924explicit逆像与paid首趟sources、
526conditional/occupationpolynomials、41066原始permutations与30首趟Mahonianfactor核通过。
另 literal N20..1280 的相邻 outputs 核 actual W/C 放大与record bound。
25个scaled P_d source/adjacentoutputs实际核同源prefix与uniform ceiling。
一般精确律由 §273 fold + finite path classification + standard first-chain factor建立。

因此将非整除 mixing 后的 conditional prefix-max 或 normalized risk 当作 uniformly
rank-Lipschitz 小势，会遗漏线性 occupation；§315 距离体积只可用到已证明Lipschitz的
函数，不能自动套给 H_P。真正 whole-input 共秩路径仍是安全接口。
基础两趟 prefix 付 quadratic U2，scaled族可在 O(Nm)预算内保m级放大，仍未构造
所有输入上的候选 matching word。后续需在低成本 histories 中控制同类 gates 的真实 activation/occupation，
保实际prefix费与suffix共同预算；最终目标 active。
