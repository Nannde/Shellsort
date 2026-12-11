# 共同word最坏值的Mahonian体积修正：全局rank-Lipschitz风险转移

2026-10-11。Root 独立接§270的共同word指数风险框架、§307首次同链公式、
§309费用生成函数接口。这里不引入新的local gap常数，而直接收紧任意整条word
从risk partition到worst input的转移。标准Lipschitz-ball计数和Mahonian体积不是
新概率定理；本文登记它们在standard Shellsort实际moves/comparisons上的精确适用，
共同word量词、sharpness及其不改变当前渐近gap的边界。

新增未Lean验证，无首创声明。没有为候选word证明小moment，也没有完成最终目标。

## 1. 任意固定word的费用是数值相邻秩的1-Lipschitz函数

S_N的图边定义为：交换任意物理位置上的两个相邻**数值ranks** t,t+1。
记该Cayley图距离为d_rank(x,y)。图并非相邻物理位置的swap trace；它是在原始
输入空间上比较不同排列的rank-label修改。

对任何固定有限gap word Q，§307证明这两个输入在两ranks首次进入同一当前
gap-chain之前每趟费用相同，首次同chain后完整输出合流。那一趟moves差为±1，
comparison差为0或±1；从未同chain时费用差0。故整个实际费用函数满足

    |W_Q(x)-W_Q(y)|<=1,
    |C_Q(x)-C_Q(y)|<=1                                (MR1)

对每个图edge成立。任意order/repeats/passcount、gap>=N都覆盖，不必最后排序。
proxy W_Q+B_Q也1-Lipschitz，因为B_Q=sum(N-q)_+是该word固定常数。
非负weighted目标alpha W+beta C则L=alpha+beta-Lipschitz，per-pass不同weights
可用max_j(alpha_j+beta_j)。L0时函数常值，以下单独按L>0表述。

相邻数值rank transpositions生成S_N，距任一固定center的distance generating
polynomial与Mahonian相同：

    sum_(x in S_N) s^d_rank(x,x*)
       =M_N(s):=prod_(j=1)^N(1+s+...+s^(j-1)).         (MR2)

证明：以排列为positions->ranks的双射，distance是y x^(-1)的Coxeter length，
等于其ordinary inversions。固定x*后，y x*^(-1)遍历所有S_N。
经典Lehmer code将inv写成独立选取0,...,j-1之和，得MR2。

## 2. 精确体积修正的partition-to-worst bound

设F是任意上述L-Lipschitz费用，theta>0，定义

    Z_Q(theta)=sum_x exp(theta F_Q(x)), M_Q=max_x F_Q(x).

取一个真正最大点x*。Lipschitz给F(x)>=M_Q-L d_rank(x,x*)，因此

    Z_Q(theta)>=exp(theta M_Q) M_N(exp(-theta L)),
    M_Q<=[log Z_Q(theta)-log M_N(exp(-theta L))]/theta. (MR3)

这是§270粗转移M_Q<=logZ/theta的严格收紧；theta有限且N>=2时被扣项为正。
不需要最大点附近的实际inputs具有相同轨道，只用已证明的whole-word费用变化界。

Uniform input normalized版是

    M_Q <= theta^(-1) log E_x exp(theta F_Q(x))
             +H_(N,L)(theta)/theta,
    H_(N,L)=log N! -log M_N(exp(-theta L)).            (MR4)

这不是任意非均匀input prior上的同样修正：改变prior后，最大点附近的加权ball
体积会依赖center，不能无证据地仍用MR2。§270原始riskmass是对全部inputs等权求和，
因此其接口可以直接使用MR3。

## 3. 同一个random/offline word的改进存在性与尾界

令Omega是在一棵共同word-history tree上抽出的完整word，next-gap kernel只依赖
已选word history，不能依赖待分析input当前数组。假设§270 RSC或ensemble gate
已经真正证明

    E_Omega sum_x exp(theta F_Omega(x)) <= exp(theta B) Z0.

各个fixed word的whole-cost都L-Lipschitz，于是MR3逐word成立，取共同word期望得

    E_Omega exp(theta max_x F_Omega(x))
         <= exp(theta B) Z0 / M_N(exp(-theta L)).      (MR5)

因此存在同一个word，使所有inputs同时满足

    max_x F_Omega(x)
      <=B+[log Z0-log M_N(exp(-theta L))]/theta,       (MR6)

且对u>=0有

    Pr_Omega{max_x F_Omega(x)
       >= B+[log Z0-log M_N(exp(-theta L))+u]/theta} <=exp(-u). (MR7)

存在性来自某word的partition不大于期望；尾界是MR5的Markov。没有把“每input有
一个好gap/好word”交换成“同一个word对所有inputs好”。若word允许依赖input，
固定随机种子后并非同一fixed gap word，MR1和此量词接口都不能默认成立。

若§270初始势Phi_empty<=A，则Z0<=N!exp(theta A)，得到

    max_x F_Omega(x) <=A+B+H_(N,L)(theta)/theta.        (MR8)

这改进风险转移的熵项，但不提供RSC/ensemble gate本身；后者仍需实际history-sensitive
费用/势预算。§309、§310的精确moment分解只能作为这种预算的输入，不能替代证明。

## 4. 修正在此信息层面sharp，且可由真实Shellsort达到

一般L-Lipschitz class中，F(x)=M-L d_rank(x,x*)使MR3恰等。
更强的是L1、standard Shellsort单wordQ=(1)的moves也恰等：

    F(x)=Inv(x), M=N(N-1)/2,
    d_rank(x,w0)=M-Inv(x), w0为reverse permutation.

所以Z_Q(theta)=M_N(exp(theta))，Mahonian互反性
M_N(s)=s^(N(N-1)/2) M_N(1/s)给MR3 equality。
这意味着若只使用“数值相邻rank费用1-Lipschitz”和Cayley ball体积，不能统一
进一步收紧其correction；突破必须用候选word额外history、rank/residue或curl信息。
不将word(1)的quadratic worst当作所有word的lower。

## 5. 量级审计：为何这还没有关闭Poonen–Pratt gap

下面取L1，令K=N(N-1)/2。对固定N，theta趋0时，

    H_(N,1)(theta)/theta -> E_(uniform pi) Inv(pi)=K/2.

因此MR4在这个极限给通用maxF<=E F+N(N-1)/4，普通insertion moves达到等号。
这个limit关于固定N，不能将高阶Taylor误差无条件用于theta*N很大的渐近区间。

对任意theta>0，显式product给

    log M_N(e^-theta)= -N log(1-e^-theta)
                          +sum_(j=1)^N log(1-e^(-theta*j)).

用positive decreasing f(u)=-log(1-e^-u)，sum_j f(theta*j)<=theta^(-1)
integral_0^infinity f(u)du=pi^2/(6theta)，得到全参数有界误差

    N log[1/(1-e^-theta)]-pi^2/(6theta)
      <=log M_N(e^-theta)<=N log[1/(1-e^-theta)].      (MR9)

对theta<=1，因而logM_N=N log(1/theta)+O(Ntheta+1/theta)。
在§270匹配Poonen规模所需theta约(loglogN)^2/logN时，被扣熵约NloglogN，
原始logN!约NlogN，修正是较低阶。剩余H仍Theta(NlogN)，并未改变所需的
leading渐近moment参数或证明Pratt以下upper。

所以这是正确、sharp的全局转移改进，不能用它掩盖small-moment gate仍未证明。
下一有用方向是结合actual candidateword的更强局部体积/混合项控制，提高有效扣除
或降低Z0/B；只重复Mahonian公式不会继续推进最终目标。

## 6. 独立exact integer验证

`verify_root_mahonian_risk_transfer.py` 不导入旧verifiers。对N2至6的940条长度<=3
word及323414个原始actual inputs，核1576652个相邻数值rank edges的W/C差<=1。
取t2、3，把MR3乘以t^(L*K)清分母，7520个partition inequalities使用整数精确核，
涵盖W、actual C、W+B和L2的W+C，全部通过。单gap1 moves有10个equality检查。
336组真实Cayley center体积和24组共同word mixture/tail检查也通过。
没有浮点log拟合或实验性高概率声明。新增未Lean验证，最终goal active。
