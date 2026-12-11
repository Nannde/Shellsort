# 两趟word的curl已有最大Boolean次数，但完整精确势只需两个二次分支

2026-10-11。Root 独立续推 §§307–308接口。此结论专门澄清表达形式：原始mask变量
上的bounded-degree精确curl模型会失败，不代表需要不可压缩或高次的势函数。
明确的max-branch/count坐标能在同一个完整word上精确处理这些高阶混合项。
新增未Lean验证，不作首创声明，未给最终渐近界。

## 1. 原始位置变量上的精确first-collision curl

取N=2k+2，k>=1，Q=(2,1)。两个相邻rank markers初始放在u=0、v=1；
low-set I可任意取自其它2k个位置，每个位置各有一个Boolean变量。
其它位置里even、odd各k个，令a,b分别为其中low元素数。

首趟gap2中markers在不同chains，后方low数量决定完整pass后的marker位置：

    z_u=2a, z_v=1+2b.

它们在最终gap1首次同chain。先u后v的rank-square curl按§307为-s，故

    curl_W(I;0,1)=2*1{a>b}-1.                          (BD1)

所有I都是空入口偏序的合法rank节点，也都由普通初始排列实现。没有构造抽象不合法状态。

## 2. 最高Boolean monomial系数恰为非零central binomial

Boolean cube上的任意函数都有唯一multilinear polynomial表示。最高monomial
（全部2k个位置变量的乘积）的系数为其完整交替差分。对BD1，该系数是

    c_top=sum_(a,b=0)^k (-1)^(2k-a-b)binom(k,a)binom(k,b)
                                  [2*1{a>b}-1]
         =-binom(2k,k).                               (BD2)

证明：常数项的完整交替和为0。a>b和a<b区域在交换a,b时权重相同；
对角区域的交替号恒为+1，和为sum_a binom(k,a)^2=binom(2k,k)。
全区域交替和0，所以a>b区域之和为对角负值的一半。乘2得到BD2。

c_top非零，故这个exact curl的Boolean degree恰为2k=N-2。
若任何普通polynomial在所有Boolean输入上精确等于BD1，将其multilinearize后
次数不增，仍需至少N-2次。因此不存在与N无关固定总次数的原始mask多项式
精确表示全部这些first-collision混合项，甚至word仅有两趟。

这里限制的是**精确表示**的curl，不是单侧upper/supersolution。若多项式edge
field在I的membership变量和所有marker选择上固定次数地精确表示§306的moves
费用，其rank-square差分也会固定次数，故同样被BD2排除。但本文未排除
state-dependent coefficients、分段函数、max/min分支或改变坐标。

## 3. 同一个word恰有两个二次分支的完整精确势

伴随的首趟压缩定理给Q=(2,1)任意原始mask I上的closed form：

    V(I)=binom(n_0-a,2)+binom(n_1-b,2)
       +max{(n_0-a)(n_0+a-2b-1)/2,
             (n_1-b)(n_1+b-2a+1)/2}.                (BD3)

n_0=ceil(N/2)、n_1=floor(N/2)，a,b是整个I在even/odd位置的数量。
该V是整条(2,1)剩余rank费用的exact最大值，首趟成本包含在内，
且支付所有原始mask edges。它直接只需要两个二次分支，算术规模与N无关。
two-list后缀的max-branch部分来自已证明§138；新全word首趟压缩保证可把首趟精确合入。

BD2与BD3相容：exact edge field有非零curl，node potential只是其supersolution，
在某些edges有slack，不能把两者等同；max的激活区域也不是一个固定多项式。
因此“curl有最高Boolean次数”不能用来推出“最终答案必为高次或不可压缩表达”。
同时，显式分支count公式的存在也不证明任意高效schedule都有固定数目分支。

## 4. 验证和研究选择

共享独立verifier在k1至80用exact integers核BD2，在k<=7逐一实跑全部21844个
low/markers/high四颜色轨道，first-collision方向与BD1相同，完整Boolean差分与BD2相同。
BD3还对N<=16的全部mask states精确等于未压缩DP，详见伴随证明及audit。

这个例子把可行表达方向收紧到“必须允许真正的activation/混合耦合”，而非笼统
要求非多项式。后续应尝试以可控制的max-branch、rank-clock或轨道条件结构表达
§306整条word的势，关键仍是分支复杂度和entry预算，而不是再猜一个固定低阶全局多项式。
最终all-word最优复杂度未解决。
