# 已知链入口的sharp Gaussian距离体积与同源后缀风险修正

2026-10-11。Root 独立接§314的full-permutation体积修正和§308–309的条件count
压缩。这里对disjoint-chain入口给真正的quotient体积界：已知内部递增关系后，
worst-to-risk应扣Gaussian multinomial距离体积，而不是全部N!的自由度。
从任意合法center都成立，且block center达到等号，链长可以不齐、空链可以删去。

新增未Lean验证。Gaussian/Mallows和基本rank-Lipschitz机制不作首创声明；
本文给size-independent chain-sort证明、明确Shellsort same-source接口和边界。
IMPORTANT：Gaussian是**距离体积**，不是§271的interleaved physical inversion-cost
polynomial E；后者一般不同，本文没有重新犯Gaussian shuffle代替cost law的错误。

## 1. 合法秩路径与距离

有w条互不交的已知递增token lists，长度m_r，总M=sum m_r。其线性扩张集合E_m
等价于所有具有这些颜色计数的rank words，数量S_m=M!/prod m_r!。
每个颜色第k次出现固定代表该list的第k个token，不把同颜色tokens任意重新匹配。

两个合法rank words之间，只交换相邻rank位置上不同颜色的tokens；其最短距离
d_E(x,y)就是将同颜色occurrences稳定匹配后的Kendall inversions数。
所有within-list相对order在两边一致，所以bubble排序只需交换incomparable tokens，
仍留在合法集合；这证明该intrinsic graph距离与full rank-token距离相同。

设Mahonian M_n(s)=prod_(j=1)^n[j]_s，[j]_s=1+...+s^(j-1)，定义

    G_m(s)=M_M(s)/prod_r M_(m_r)(s).                  (QV1)

这是标准Gaussian multinomial，其degree为
K_cross=(M²-sum m_r²)/2，G_m(1)=S_m，且G_m(s)=s^Kcross G_m(1/s)。
下面证明对任意合法center x*、0<s<=1，

    sum_(y in E_m) s^d_E(x*,y) >= G_m(s).             (QV2)

并给sharp equality centers。不依赖圆整chain lengths或任何Shellsort gap整除。

## 2. Chain-sort降逆序的直接证明

把全部token位置按center x*的递增ranks重排为标准坐标0,...,M-1。每个old list
在这个坐标中仍是递增子序列，因为x*是合法extension。
现在对任意full M-rank assignment z，不要求它满足old list order，在每个list
内部执行完整insertion sort，得到合法assignment y。记local成功交换数
k_internal(z)=sum_r Inv(z restricted list r)。

每个实际list内部概念交换发生在center坐标u<v，交换a>b。ordinary逆序下降
1+2#{u<k<v:b<z_k<a}>=1，故

    d_rank(x*,z) >= d_E(x*,y)+k_internal(z).          (QV3)

因此0<s<=1时s^d_rank(x*,z)<=s^d_E(x*,y) s^k_internal(z)。
对全部M!个z求和，左边因Cayley center无关恰M_M(s)。右边先按output y分组。
每个y的fiber独立permute各old list的固定rankset，localInv生成函数为prod M_(m_r)(s)，
与y无关，所以

    M_M(s) <= [sum_y s^d_E(x*,y)] prod_r M_(m_r)(s),

除去正因子即QV2。这是纯finite秩/真实链内排序论证，没有假定quotient中心球
本来就相同；实际上center可以产生不同volume。

若x*把每条old list作为一个连续rank block，list内相邻insertion交换在center坐标
也物理相邻，每次ordinaryInv下降恰1，没有中间token。因此QV3逐z恰等，QV2恰等。
任何链block排列都是sharp center，故不可能仅用disjoint-chain结构给更大的统一
distance-volume lower。一般interleaved center的volume可严格更大。

例如长度(2,2)、s变量，block center距离law是Gaussian1+s+2s²+s³+s⁴；
alternating center的law是1+3s+s²+s³。后者在0<s<1更大，但physical inversion
cost polynomial若按固定alternating physicalword计fee，不能直接换成前者。

## 3. 合法入口的风险到worst改进

任意fixed suffix word Q、合法入口x in E_m，实际total W_Q/C_Q对合法图edge
仍1-Lipschitz：edge只是交换相邻数值ranks，§307首次同chain公式原样适用。
非负weighted目标L-Lipschitz同§314。设

    F_Q(theta)=sum_(x in E_m) exp(theta cost_Q(x)),
    K_Q=max_(x in E_m) cost_Q(x).

取一个真实最大extension x*，cost_Q(y)>=K_Q-L d_E(x*,y)，QV2给

    F_Q(theta)>=exp(theta K_Q) G_m(exp(-theta L)),
    K_Q <=[log F_Q(theta)-log G_m(exp(-theta L))]/theta. (QV4)

对uniform合法输入，normalized版entropy penalty是

    H_m(theta)=log S_m-log G_m(exp(-theta L))
             =H_(M,L)(theta)-sum_r H_(m_r,L)(theta),  (QV5)

其中H_(n,L)=log n!−log M_n(e^(-theta L))来自§314。
没有对已知链内部排列自由度重复付熵。单chain时S=G=1，合法入口只有一个，
QV4直接精确等于该input的费用，正确给零熵。

共同random/offline word版本也保量词：若E_Q F_Q(theta)<=K0，则存在同一个Q使
maxcost<=(logK0−logG_m(e^(-theta L)))/theta，并有对应Markov tail。
不能input-dependent选择word；不同old constraints的入口类也不能任意共享同一个G_m。

## 4. §309条件remaining risk的直接连接

在word(h,Q)原始rank路径的已揭示mask I上，未知tokens在首趟输出中每chain的
remaining列表长度为m_r=n_r-a_r。某个count path对应这些有序剩余列表的一个
extension；所有已揭示低rank顺序可固定，尚未计费suffix费用就是其§306 marked
edge总和。交换两个相邻remainingranks，不影响所有已揭示ranks的threshold轨道
及费用，因此remaining suffix费用仍1-Lipschitz，QV4适用。

对单独moves或comparisons目标，记§308首趟显式remaining最大为H_h(I)，
§309 suffix count partition为F_Q(a;X,Y)。取moves X=e^theta,Y1，
或comparisons X1,Y=e^theta，得到包含首趟费用的exact conditional-to-go upper

    V_(h,Q)(I)
       <= H_h(I)+[log F_Q(a;theta)-log G_m(e^-theta)]/theta. (QV6)

此处firstpass最坏项与同一个suffix最坏count path确实可同时达到，由§308的
各chain右向左未知token选择构造保证；没有无证据相加两个不相容极值。
若使用全conditional risk Z_I=prod localA*F_Q，也可把local显式polynomials代入，
但QV6让firstmax与quotiententropy分开更清楚。

例：h近N/2时链长多为2，source的fullperm correction为M_N(s)，quotient
correction为M_N(s)/(1+s)^h。这是N量级的log差，不默认足以改变leading渐近界。
若每条链很长，已知order消除的log factorial可以大得多，但建立这些orders的真实
prefix费用必须计入。固定小h首趟Theta(N²/h)正是§308已指出的障碍。

## 5. 精确边界

QV2假设入口仅为disjoint lists的全部extensions。若有额外cross-list order arcs，
合法集合进一步缩小，chain-sort output不一定满足这些arcs，QV3分组的右边不能
直接只留更小集合。因此本节没有对任意semigroup/history poset默认Gaussian
volume lower。极端total order只有一个extension，需要重新用其实际chainpartition
或joint constraints；简单把任意r-chain counts抄入QV2可能错。

本节仍未证明candidate suffix F_Q(theta)够小，也不把Gaussian closed form本身
当作一个small-entry勢。它收紧whole-word风险接口并精确支付已知内部order的熵，
真正剩余仍是same-path风险/transport gate及有用theta下的预算。
§314的full-Cayley sharpness与§310/311的output风险非均匀性都仍成立。

## 6. 独立核查

`verify_root_chain_quotient_risk_volume.py` 不导入旧verifiers。14组含不齐/空chain
lengths的748个全部合法centers、107388个距离pairs核QV2；28个blockcenter
equality用整数清分母核。2400个真实suffix风险bounds覆盖乱序/重复/超长gap。
另80544个“任意center extension+full input”直接执行list排序并核QV3的ordinary
inversion decrease，全部通过。新增未Lean验证，最终goal仍开放。
