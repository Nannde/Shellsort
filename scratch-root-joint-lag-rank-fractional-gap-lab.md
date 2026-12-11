# §335 整数相容性放松后的最小 exact gap：初始 mixture 真实，输出 rank matching 虚假

2026-10-11。未编号 laboratory，给特定 continuous relaxation 的 exact
rational counterpoint，不声称所有 polynomial relaxations 都失败。§335
只证明整数 constraints 必要充分，从未声称其 continuous relaxation精确。
本例使下一步 lower/upper certificate 的 integrality 边界具体可审核。

## 1. 固定词与真实最坏移动数

N3、固定 word Q=(2,1)。全部6个 original permutations实际执行后，maxW2。
这是旧 retained2sorted matching机制的最小实例：第一gap2最多一次交换，
post2sorted输入只能有一个 adjacent inversion，因为两个连续倒边会违反
2-sortedness。因此最后gap1最多1 move，某个输入真实达到总2。
下面只考察 moves objective，不把分数 nonroot/record变量误当literalcomparisons。

## 2. 本实验保留的 relaxation constraints

将 §335 的 binary E、e/f 与 route integers k 改成 continuous [0,1]/real，
保每个 checkpoint 的 p=a+incomingE−outgoingE、0≤p≤2、pairorientation
bigMlinkage、所有 rank triple transitivity inequalities，以及全部e/f
pair assignments/lag linkage bigM。额外保全部physicalL capacityΣ(e+f)=N−L、
每rank每L左右partner≤1、actualroute的线性 congruence p'−p=qk、postqsorted，
并加入 §334 的所有 ordered twoleveltail monotonicity。

routek 为real时 congruence 不再限制 residue；写入线性 equation 不等于
保 integercongruence。p只是firstmoment，同一 p mean 不等于实际 slots
同时重合。下面 initial point 不是凭空造出来，而是 exact true-input mixture。

## 3. 完整 rational feasible point

Pairs按 (a,b)=(1,0),(2,0),(2,1)，L1、L2 是物理lag。
Initial mixture：reverse(2,1,0) weight1/2，(2,0,1) weight1/4，
(1,2,0) weight1/4。它给 exact marginal table

| pair | E | e_L1 | e_L2 | f_L1 | f_L2 |
|---|---:|---:|---:|---:|---:|
| (1,0) | 3/4 | 1/2 | 1/4 | 1/4 | 0 |
| (2,0) | 1 | 1/2 | 1/2 | 0 | 0 |
| (2,1) | 3/4 | 1/2 | 1/4 | 1/4 | 0 |

Initial p=(7/4,1,1/4)，与上述 true mixture position means 一致。
第一gap2之后设E每pair1/2，e_L1每pair1/2、e_L2全0，f_L1保持initial，
f_L2=(1/4,1/2,1/4)。由JC1得 postp=(1,1,1)。
每pairassigned总数1，lag1总mass2、lag2mass1；每rank每L左右incidence≤1。
所有Etriple inequalities、±bigMlinkage成立。post e_L2全0，满足gap2sorted。
Real routes=(−3/8,0,3/8) 满足p'−p=2k及自然boundedroute。

所有 tailT_L(u,v) 不增：L1 inversionmarginals完全相同，L2 inversionmarginals
全消去。properchannelfourcorners因此保持局部非负。随后gap1到trueidentity
state p=(0,1,2)、E/e全部0，f为actualidentitypairlag。所有同样linear
constraints再次成立。所以 relaxed objective

    W_relaxed = initial Σ e_L2 + post Σ(e_L1+e_L2)
              =1+3/2=5/2 > actualmax2。

这是 exact gappoint，足够排除这套 bare continuousconstraints 的精确性，
不声称5/2就是该LP optimum。也不等于 burst候选的 asymptotic failure。

## 4. 排除它的 concrete matching inequality

真实三key post2sorted state 的 lag1 inversions必须组成matching：若physical
edges(0,1)与(1,2)都反向，就有x0>x1>x2，违反x0<x2。任何ranklabels
subsetU={0,1,2} 内的该matching最多floor(|U|/2)=1pair。因此validoddset

    Σ_(a>b)e_(L1,a,b)≤1。

虚假post按rankpairs是triangle每edge1/2，degree≤1但总mass3/2，恰被oddset
matchingconstraint拒绝。即使 initial marginaltable已经来自true mixture，
仅各rank的局部度数/positionmeans与各lagtail收缩也不能保证后续输出
属于真实sortedclass的convexhull，更不能保证initial/output同一个轨道。

一般旧 retained2q/3q sorted机制使实际 q-chain inversion graph为matching，
可对所有ranksubsets加 oddset facets；这不是新matching theorem。
它是当前lag/rankrelaxation中一个明确遗漏的actualcheckpointfacet。
加这条便排掉本例，不宣称加所有matchingfacets就得到全historyexactLP。
其它chains可能长、有复杂rankroute和outsidecorners，仍需actualconstraints。

## 5. exact standalone audit

`scratch-root-joint-lag-rank-fractional-gap-lab.py` 只用 Fraction。
逐条核全部retainedconstraints、trueinitialmixturee/f、twoactualtransitions
的tailmonotonicity以及boundedrealroutes，再独立enumerate全部6actualinputs。
每个actual2sortedstate另核oddset。没有solver浮点feasibility容差，未改任何
frozenproof/verifier/audit。JSON保存完整数值和scope。

本例决定下一步方向：用§335整数相容性提取来自actualretainedsortedness的
强polynomial/finitecertificate时，应检验局部degree与oddset/routecoupling，
不能只把integer/binary符号擦掉就宣称common-inputjointbudget。原最终目标保持。
