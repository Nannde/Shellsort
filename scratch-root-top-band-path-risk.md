# 顶层两个非整除gaps的路径risk闭式与显式同源prefix缺额

2026-10-11。Root 独立接§310。这里将其local-state矩阵进一步化成解析表达：
任意ceil(N/2)<=q<h<N，固定真实输出的全部前像风险是路径独立集多项式的乘积，
前缀moves缺额也成为O(N)可计算closed form。这可直接与任意同一输出的后缀费用耦合。

新增未Lean验证，不作首创声明。路径独立集/Fibonacci多项式及其最大独立集公式
是标准事实；本节证明的是有限Shellsort fiber的精确归约、uniform sharp density极值
和显式conditional prefix deficiency。尚未处理lower bands或many-pass整体预算。

## 1. 两层pass的局部swap variables

N个互异ranks，ceil(N/2)<=q<h<N，记

    m=N-q, b=N-h, a=h-q=m-b, 1<=a<m.

每条q-chain长度1或2，长度2的恰为(r,r+q)、0<=r<m。
固定y simultaneously h/q-sorted，令L_r=y_r、H_r=y_(r+q)，L_r<H_r。
前像z满足F_q(z)=y，当且仅当对每个r选一个swap bit e_r：

    e_r=0: z_r=L_r,z_(r+q)=H_r;
    e_r=1: z_r=H_r,z_(r+q)=L_r.

singleton chains没有变量。第二趟moves是sum e_r，comparisons恒m，与bits无关。
首趟h也只有b条长度2链，所有输入的首趟comparisons恒b。
从§271第一趟risk closure，任意h-sorted z的首趟累计风险为[Y(1+X)]^b。

## 2. 全部旧h-arcs精确化为forced zeros与path exclusions

旧h-sorted constraints只可能是i=r到r+h=q+(r+a)，r=0,...,b-1=m-a-1。
令t=r+a，则该constraint的两个variables是e_r、e_t。四种choices的合法性为

    00: L_r<H_t, 恒由y h-sorted保证；
    10: H_r<H_t；
    01: L_r<L_t；
    11: H_r<L_t.                                      (TP1)

因为L_r<H_r、L_t<H_t，合法pair集对bits逐坐标向下封闭。
所以可以完全等价地编码为：

* 若H_r>H_t，强制e_r=0；
* 若L_r>L_t，强制e_t=0；
* 若H_r>L_t，禁止e_r=e_t=1。

最后一类在某端已被强制0时自动失效。没有使用未证明的pairwise=>global假设：
这里所有原始old constraints就恰好是这些pair factors，它们的交集与原始h-sortedness
完全等价。不存在额外缺失的order cycle条件。

令Z_y为全部forced-zero variables，将它们删去；在其余variables上保留禁止11的edges，
得到graph F_y。所有edges均形如r--(r+a)。全图原本就是按mod-a分解的paths，
删点/删边后仍是path forest。记非空components的vertex lengths为ell_1,...,ell_s。
合法inverse swap sets恰是F_y的全部independent sets，forced variables固定0。

## 3. 完整fixed-output joint risk的closed form

长度ell的path独立集多项式为

    P_ell(X)=sum_(k=0)^ceil(ell/2) binom(ell+1-k,k) X^k,
    P_0=1,P_1=1+X,P_ell=P_(ell-1)+X P_(ell-2).         (TP2)

选择k个互不相邻indices的计数可将第j个位置左移j-1，变成ell+1-k个位置中选k个，
直接得TP2。cycle structure在本top regime已被finite boundary切成paths，
不是把cycle独立集错误当成path独立集。

因此第二趟weighted fiber和完整两趟prefix risk分别为

    G_y(X,Y)=Y^m prod_i P_(ell_i)(X),
    R_(h,q)(y;X,Y)=Y^(b+m)(1+X)^b prod_i P_(ell_i)(X). (TP3)

所有等式逐系数成立。输出图F_y及component lengths可O(N)构造；任意固定正X,Y
下TP3数值、对数、导数、最大degree都可按path recurrence在O(N)算术内求出。
若输出完整coefficient数组，仍需按实际polynomial运算/系数bit长度计费，
不把高次多项式乘法当O(1)。

由于固定comparisons总数B=b+m，两趟的所有conditional cost correlation都在moves中；
TP3不会凭空产生comparison record项。

## 4. 非oracle的显式prefix deficiency与任意suffix相容

每条path最多选ceil(ell/2)个swap bits，且可同时选其交替vertices达到。
首趟reverse-source对任意h-sorted z都达到b moves，所以固定输出y的完整prefix
max moves恰为

    M_y=b+sum_i ceil(ell_i/2)=B-D_y,
    D_y=|Z_y|+sum_i floor(ell_i/2).                    (TP4)

这里m=|Z_y|+sum ell_i。D_y显式只需forced sites和path lengths，不以全排列搜索
或max-prefix oracle为定义。一个最大independent set构造z，再链内反转首趟构造x，
同一个原始输入同时实现全部前缀费用并输出指定y。

设任意固定后缀tau的真实费用函数为D_tau(y)，可以取actual moves/comparisons或其
任何固定加权和。对prefix给予非负moves/comparisons权重alpha,beta，有严格同源公式

    max_x [alpha W_(h,q)(x)+beta C_(h,q)(x)+D_tau(T_(h,q)x)]
       =(alpha+beta)B
          +max_(y in Fix(h) intersect Fix(q)) [D_tau(y)-alpha D_y]. (TP5)

上界对每个y由TP4及Cprefix=B，反向由该y的最大swap-set及首趟reverse source实现。
这里的max over y仍可能难，本文没有声称已解决；但被减去的prefix deficiency现在
有一个解析closed form，能作为joint budget约束直接使用。
pure comparison prefix权重alpha0时缺额项消失，因为两趟C原本就constant，不能
把move deficiency机械移作comparison deficiency。

生成函数层面也精确保留整个suffix：将TP3对所有共同固定输出y乘上
X^W_tau(y)Y^C_tau(y)再相加，就是完整word(h,q,tau)的所有原始inputs risk。
这沿用Report29/§271 weighted-fiber factorization，但现在G_y不再是未展开oracle。

## 5. Uniform sharp risk-density extrema与gap差的定量影响

全变量图edges为r--(r+a)、0<=r<m-a。无old-arc incident的isolated variables
数恰为

    u=max(0,2a-m)=max(0,2h-q-N).

它们永远不受任何constraint影响。故每个真实y的合法swap sets至少包括任意
isolated subset（其它bits全0），最多包括全部m-bit subsets。逐系数得到

    (1+X)^u <= prod_i P_(ell_i)(X) <= (1+X)^m.        (TP6)

两边均有显式实际output达到：

* high：对r<m取(L_r,H_r)=(2r,2r+1)，singleton位置m<=r<q取rank m+r。
  不同variable的rank intervals按r递增，所以每个oldedge四choices全合法，
  F_y为m个isolated vertices，Z_y为空。
* low：对r<m取(L_r,H_r)=(m-1-r,N-1-r)，singleton位置取rank r。
  每个oldedge满足00，但10、01都不合法，所有incident variables被forced0；
  恰剩u个unconstrained isolated variables。

两构造均是0,...,N-1的排列，均h/q-sorted，故真正可达。对X>=0、Y>0，
所有完整prefix output risk的max/min比因此精确为

    (1+X)^(m-u)=(1+X)^min(N-q,2(N-h)).                (TP7)

这扩展§310的N4d/h3d/q2d例：不只是找到exp gap，还精确给任意top两gap的sharp
uniform distortion。最大/最小条件prefix moves为B与b+u，最大deficiency为m-u。
风险closeness是否有用取决于这些log factors在整体预算中能否支付；TP7不据此
排near-linear或任何最终schedule，只排无证据的近均匀假设。

## 6. 独立verification和下一步

`verify_root_top_band_path_risk.py` 不导入§310或其它冻结verifiers。
N3至8全部14个严格top-gap pairs、259344个原始inputs，实际执行两趟，
按23569个真实outputs收集完整joint W/C risk，与TP3逐系数一致。
共36231个path components、25184个forced sites，conditional max也逐一核对TP4。
N<=80的20540个(h,q,N)参数核两sharp极端构造；N<=16还独立枚举全部q-swap bits
验证极端risk coefficients；200个N<=4096的较大例核linear graph classification。
全部通过，解析证明对任意N成立，不依赖这些finite上限。

下一步若走此接口，应在有用的lower-band L>2或多oldanchor情况下，寻找与TP4
同样显式、可组合的prefix缺额/风险messages。§310的大grid边界仍有效：不能只把
更多约束当作互不相关paths。TP5要求同一个output与suffix耦合，未允许每个gap
各自换输入。最终Poonen–Pratt匹配与unrestricted moves最优仍未解决。
