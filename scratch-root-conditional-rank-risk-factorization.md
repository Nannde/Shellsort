# 条件rank-risk的系数级分解：首趟partial-record多项式与同源后缀count paths

2026-10-11。Root 独立接 §§270、271、306–308。§271 已证明首趟/gcd-barrier上
成本与输出risk分布独立；§308的首趟source极值可加性是其特例，应明确这样归属。
§308新增的是任意已揭示rank mask I的conditional压缩。本节把该条件结果从最大值
提升为完整joint moves/comparisons coefficient law，并将它接回§270的指数风险接口。

新增未Lean验证，无首创声明。没有证明任意nondivisor pass后的output risk density
恒定，没有建立足够小的uniform moment bound，也没有解决最终all-word复杂度。

## 1. 条件对象：原始rank路径的剩余费用

固定任意完整word (h,Q)。初始位置low-set I已赋比所有其它tokens小的ranks。
现在枚举全部剩余tokens的rank completion，只有这些尚未揭示ranks在§306
marked edges上的费用被计入。它们在所有actual passes中仍是真实插入token的
moves与key comparisons；只是按初始rank把收费分到“已揭示/尚未揭示”。

这不是物理执行的stopping time，也不声称已执行prefix的全部费用都剩余。
I内部的rank顺序可以任意固定；remaining edge费用只依赖I而不依赖其内部顺序。

设完整conditional risk polynomial为

    Z_I(X,Y)=sum_(remaining rank completions) X^(W_remaining) Y^(C_remaining).

每个completion等权1，若剩余M个tokens，则Z_I(1,1)=M!。
I=empty时即原始全部普通permutations的完整word费用生成多项式。

## 2. 一条首趟chain的partial-record law

沿用§308：该chain长度n、已选a、剩余m=n-a，最早已选下标ell，
无已选时ell=n=m。必有0<=ell<=m；前ell个物理位置都未选。
按物理顺序只读未选tokens的相对ranks，得到pi in S_m。

首趟尚未收费的moves恰Inv(pi)。comparisons为该数加remaining失败比较数。
最早已选之前的未知前缀长度ell，其prefix-minimum records包含链root（ell>0时），
记为R_ell(pi)。在这个前缀内每个非record有一次失败比较；最早已选之后的
m-ell个未选tokens均有一次失败比较。因此精确为

    W_remaining_h=Inv(pi),
    C_remaining_h=Inv(pi)+m-R_ell(pi).                 (RR1)

ell=0时R_0=0，剩余每个token都有已选较小earlier token；ell=m时是通常完整
insertion law。不同physical未知holes的形状不进入RR1，只有m和ell需要保留。

令z=XY，并定义[m]_z=1+z+...+z^(m-1)、[m]_z!=prod_(j=1)^m[j]_z，
Gaussian binomial [m choose ell]_z。则该chain系数多项式有closed form

    A_(m,ell)(X,Y)
      =Y^(m-ell) [m choose ell]_z [m-ell]_z!
          prod_(j=1)^ell (z^(j-1)+Y[j-1]_z).          (RR2)

约定[0]_z=0、空积1；A_(0,0)=1。RR2的每个系数均非负整数，不使用负幂。

证明分两部分。先给first ell个物理未知tokens选择rank set：其与后面的cross
inversions分布是Gaussian binomial；余下m-ell个token内部排列给[m-ell]_z!。
这两项与first ell内部record pattern无关，因为records只看相对rank order。

前缀ell排列的joint Inv/records多项式为

    sum_(sigma in S_ell) z^Inv(sigma) u^R(sigma)
      =prod_(j=1)^ell (u z^(j-1)+[j-1]_z).            (RR3)

递推插入新的最大rank：插在最左贡献j-1个inversions并新增一个record；
插在其它j-1个位置不改变原records，Inv增量恰0,...,j-2。其它positions原record
不受更大元素插入影响。所以每一步乘上RR3所列因子。取u=Y^(-1)再乘Y^m，
将Y^ell分配进积，即RR2。

RR2是一个明确的partial-record q-law；本节不声称这个标准Mahonian/record
乘积在文献上首次出现，登记的是其具体conditional Shellsort计费使用及全word分解。

## 3. 同一个suffix count-path保留整个后缀risk

首趟h-chain容量为n_r，I在其中的已选数a_r，m_r=n_r-a_r，最早已选ell_r。
后缀Q的一个count path从a到n，每步选一个未满颜色r。按§306/308，
该颜色edge在所有后缀passes的moves/comparisons费用只由(a,r)决定，
与首趟未知tokens在该chain里的相对rank顺序无关。

令gW(a,r)、gC(a,r)为这个真实whole-suffix marked edge费用，定义

    F_Q(n;X,Y)=1,
    F_Q(a;X,Y)=sum_(r:a_r<n_r) X^gW(a,r) Y^gC(a,r) F_Q(a+e_r;X,Y). (RR4)

这个sum-product count graph保持同一完整rank allocation path，不分别最大化passes。
于是系数级精确恒等式是

    Z_I(X,Y)= [prod_r A_(m_r,ell_r)(X,Y)] F_Q(a(I);X,Y). (RR5)

证明：任一remaining completion可唯一分成跨chain颜色shuffle path和每个chain
未知tokens的内部rank permutation。反之任何这样的组合唯一给一个completion。
颜色path确定首趟后的全部rank allocation和后缀marked费用，内部permutations确定
首趟RR1费用。两者的数值相加、生成monomials相乘；遍历所有组合即RR5。
计数方面F_Q(a;1,1)=M!/prod_r m_r!，各local A在1,1等于m_r!，吻合M!。

各pass单独使用变量X_j,Y_j时同样成立：local factors只用首趟变量，count edge
monomial乘所有后缀pass的精确credit。因而它保留完整pass费用vector，非仅总和。

## 4. 真正的条件独立性和§270 risk接口

将M!个completions均匀随机化，则颜色path在全部multiset shuffles上均匀，
每个chain内部permutation独立均匀，并与颜色path独立。首趟remaining cost vector
与后缀remaining cost vector精确独立，且首趟各chain的remaining cost vectors也独立。
注意这里不同suffix passes彼此仍可能强相关，没有从RR5推出stagewise independence。

对X=e^(theta_W)、Y=e^(theta_C)，除以M!可得具体moment factorization

    E exp(theta_W W_remaining+theta_C C_remaining)
       =prod_r [A_(m_r,ell_r)(e^theta_W,e^theta_C)/m_r!]
          *F_Q(a;e^theta_W,e^theta_C)/(M!/prod_r m_r!). (RR6)

该moment无需把每个rank-completion作单独state来表达；first-pass自由度被完全解析消除。
在I=empty时，RR6的首趟独立性由§271已涵盖；新增条件接口允许§270在共同rank
状态上保留exact conditional risk修正。Q可任意nondivisor/乱序/重复，RR5没有要求
后缀每个中间output的fiber risk均匀，也不反驳§271的nonuniform例子。

取RR5的支持函数（最大非负线性加权degree），回收§308的条件max公式：
各local factor同一个descending内部permutation同时达到Wmax=binom(m,2)、
Cmax=binom(m,2)+m-ell，所以并非只在某个theta渐近猜测其极值。
取在X=Y=1的导数，也给精确E W=binom(m,2)/2、
E C=binom(m,2)/2+m-H_ell，H_0=0；record概率为1/j。

两种极限服务不同目标。theta>0的真正uniform risk upper仍需控制F_Q；
把RR4当作已解决的小partition值是不成立的。固定h时其图为poly，h大仍维数高。
RR5不会自动改进Pratt/Poonen界，也不会自动选择一个对所有inputs共同的好word。

## 5. 不能扔掉comparison的ell状态

N5、word(2,3,1)，取I={0}或I={2}，两者count vector都为(1,0)。
甚至moves的整个条件分布相同；但首趟even chain的ell分别0、1，
RR2给first factor恰差一个Y，所以comparisons的risk不同。
实际直接枚举remaining completions在X1,Y2给46080与23040。
这说明ell是精确comparison压缩的实质信息，不是只影响粗上界的装饰。

## 6. 独立核查与剩余目标

`verify_root_conditional_rank_risk_factorization.py` 不导入旧 verifier。
m<=8的45个(m,ell) laws、409113个local permutations逐系数核RR2。
N2至7的144条任意word（含乱序/重复/超长gap）上，遍历6048个全部conditional
mask states、385656个真实remaining rank completions，逐系数比较实际rank费用与RR5，
并核M!及multinomial normalization，全部一致。另核927个首趟输出fiber作§271接口复验。

现在的analytic问题很具体：对候选大h word，控制RR4的同源suffix risk或提取其
compact max-plus supersolution，使首趟explicit risk连同suffix在有用theta下共同
满足§270的uniform预算。仅给coefficient DP/重复命名partition仍不足以解决最终问题。
