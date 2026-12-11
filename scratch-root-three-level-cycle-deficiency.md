# 三层新链的sharp cycle缺额：任意q<h<2q、N=3q的精确共同源费用

2026-10-11。Root 独立接§310–311。这里从top两层进入每条新链恰有三个元素的
有限区域，得到所有h-sorted输入上的sharp全输入pass上界及同一个显式达到源。
通过§271首趟reverse-source，也得到包含首趟费用的完整两pass精确极值。

新增未Lean验证，不作首创声明。没有将这个finite linear-cost prefix当成完整排序词，
也没有在任意多pass中默认同一构造反复sharp。最终all-word最优仍开放。

## 1. 定理

设q<h<2q、N=3q，g=gcd(h,q)。则

    max_(x h-sorted) W_q(x)=3q-2g,
    max_(x h-sorted) C_q(x)=3q.                        (TC1)

两个最大值由同一个普通排列达到。所以任意alpha,beta>=0的混合目标精确为
alpha(3q-2g)+beta*3q，不是把不同最坏输入拼接。

令首趟从任意原始permutation执行h，再执行q，并记

    A_h=sum_(h-chains)binom(length,2)
       =3q-h+(3q-2h)_+.

首趟chain长度最多3，任意h-sorted输出都有reverse-source使首趟W=C=A_h（复用§271）。
所以完整两pass任意输入的sharp共同极值是

    max W_(h,q)=A_h+3q-2g,
    max C_(h,q)=A_h+3q,                               (TC2)

且仍由同一个原始输入同时达到。两pass未包含末趟1，不把它说成已排序全数组。

## 2. 每个gcd分块必须损失至少两个候选逆序

先设g=1。每条q-chain长度3，全部候选逆序边E共有3q个：

    r+q -> r, r+2q -> r+q, r+2q -> r, 0<=r<q.

箭头表示更小rank指向更大rank，逆序方向与物理位置相反。
旧DAG包含全部h-arcs i->i+h。某个输入的实际q-chain inversions给E中的一个子集F，
旧DAG union F必须无环。下面证明删去任意**一条**候选edge仍存在有向环，
所以任意实际F至少缺两个E-edges，Wq<=3q-2。

取P=h+q，P<3q，gcd(h,P)=1。对任意整数delta满足0<=delta<=3q-P=2q-h，
在区间[delta,delta+P)上运行mod-P rotation：局部位置t<q时走+h，否则走−q。
两分支都等价于+t+h modP，故它是一条遍历全部P个位置的simple directed cycle。
向前步都是合法oldh-arcs，向后步都是distance-q的候选reverse edges。
区间整体在[0,3q)内，所以所有finite boundary严格合法。

若被删edge是distance2q，直接取delta0的该rotation cycle就避开它。
若被删edge为u->u-q，q<=u<3q，定义

    z=u+q if u<2q, otherwise z=u,
    delta=max(0,z-P+1).

有2q<=z<3q，且

    delta<=min(2q-h,z-2q).                             (TC3)

TC3只用h>=q+1及z<=3q-1：z-P+1<=2q-h，也<=z-2q。
该translated cycle中z,z-q,z-2q必为连续三个vertices，两个steps都−q。
把它们替成单条候选long edge z->z-2q，删去中间vertex。
剩余仍是simple directed cycle；它避开被删的adjacent edge。
这样对E的每一个单edge deletion都有显式cycle certificate，完成缺额至少2的证明。

一般g>1时，旧h-arcs与全部q-chain候选edges均分在g个physical residues modg里。
缩放每一类为长度3(q/g)、gaps h/g,q/g，满足coprime前提且q/g>=2。
每个类至少缺2候选inversions，得到TC1的W上界3q-2g。
比较上界则直接来自每条长度3 chain最多3次insertion key comparisons，共3q。

这个论证使用真正多中心cycle相容性，而不是各位置最大逆序度相加。
它不声称所有cycle packing都强：这里只需要证明任何单edge deletion不足。

## 3. 模h+q的rank clock给sharp实际输入

先设coprime。令

    P=h+q, v=2q-h, c=3q-h=v+q,
    score_i=((i-v) h^(-1)) modP, 0<=i<3q.             (TC4)

对(score_i,i)作lexicographic排序并赋0,...,3q-1的互异ranks，得到普通排列x。
同score可能在物理距离P处重复，用i打破平局。h与q、2q的距离都小于P，
因此所有本定理实际比较的pairs都没有score ties，tie-break不会改变其方向。

沿+h方向score增1 modP。唯一可能发生wrap的旧source score为P-1，
其物理位置是c=3q-h；c已等于oldh-arcs的首个越界source，所以所有合法h-arcs
都严格递增。这证明整个有限排列h-sorted，不需要interior近似。

沿+q方向score减1 modP，因为q=-h modP。物理区间里score0只有位置v：
下一重复位置v+P=3q恰在数组外，前一位置负数。
并且1<=v<q。因此除了q-chain r=v之外，每条三元素chain沿物理方向严格递减，
贡献3个inversions；特殊chain的score序列为

    0, P-1, P-2,

relative rank pattern是(0,2,1)，恰1个inversion。故Wq=3q-2。

全部普通reverse3 chains的key comparisons为3，特殊(0,2,1)也为3：
先比较较大元素与root一次，再插入中间元素时一次成功与一次失败比较。
所以同一个x有Cq=3q，达到TC1的两个极值。

一般g用g个缩放coprime副本放在physical mod-g classes里，并给不同class不交rank
intervals；它们独立h/q执行，W=3q-2g、C=3q同时达到。
再将该h-sorted输入在每条h-chain内部反转，首趟恰恢复它且W=C=A_h，得到TC2。
这里first-pass最大值相加使用§271明确source机制，不是一般prefix相容性假设。

## 4. 与risk/deficiency接口的关系及边界

对§310固定输出的max-plus fiber，用unconstrained q-chain ceiling3q定义其缺额。
TC1说明所有output的缺额至少2g，而且某个真实output达到2g。
因此三层区域已经出现不可忽略的cycle最低缺额；§311二层region可以存在零缺额，
二者不能机械共用无约束最大值。

但是TC1没有展开**每个固定output**的全部缺额，也没有把matrix risk多项式化成
同样closed form。对数值或加权固定output仍可用§310矩阵；将最小缺额2g用于任意
后缀，不足以代替其与该后缀输出的joint优化。额外old gaps只会缩小输入class，
但这个sharp source未必固定它们；不将该源加入任意长prefix作无条件lower。

当q,h是Theta(N)时这些pass本来就只有O(N)扫描预算，TC1–2本身不会改变最终
渐近界。价值在于给出了一个跨到L3、由全局cycle强制、明确可达到的均匀缺额，
可用于检验后续风险/势压缩是否保留真实order compatibility。

## 5. 独立验证

`verify_root_three_level_cycle_deficiency.py` 不导入旧verifiers。
q<=80内所有coprime(h,q)的316164个single-candidate deletion逐一构造并核全部cycle
arcs及finite边界；所有3160组h/q构造真实attainers，共511920个物理位置，实际执行
q-pass与首趟reverse-source h-pass，核TC1–2的W/C共同attainment。
q<=8的28个实例再用独立h-list rank DP精确计算全class最大W，共4811994 states，
全部为3q-2g。一般结论靠size-independent cycle与modular clock证明，非DP外推。
新增未Lean验证，最终goal仍未解决。
