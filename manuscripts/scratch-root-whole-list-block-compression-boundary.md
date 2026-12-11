# 整条后缀不能只保留整链成块输入：3/2渐近损失及指数风险漏算

2026-10-11。Root 独立检查§308–309 count-path风险能否进一步只优化old lists的
block次序。本节排除这个**整条word**压缩，明确与尚未解决的single-next-pass猜想分开。
复用§273 two-sorted exact fold/attainer和已登记pure-three record-envelope渐近式；
不把这些旧结果当作本节重新证明的新机制。新增是block-restricted exact值、其3/2
渐近损失，以及在§270有用moment参数下实际risk截断的量级。

新增未Lean验证，无首创声明。没有新的unrestricted最优渐近upper/lower。

## 1. 被检验的压缩与两种不同问题

在h-sorted入口上，各physical modulo-h链都递增。所谓whole-list block rank inputs，
要求每条old chain的全部tokens在全局rank order中为一个连续block，blocks任选次序。
每个block内部按旧链顺序排列。§138证明对单个ordinary全局inversion最大值，
无额外cross-list constraints时这种形式可以达到最大值。

若下一gap q不整除h，只计same-q-chain的weighted inversion pairs，§138普通全pair
run-merging证明不能原封不动套用。有限探索对N<=18、h<=6及其它较大sample仍见
single-pass source的block最大值相等，但没有一般证明。本文不宣称这个single-pass
猜想成立，也不以整条后缀反例自动否定它。

真正与§308–309 global oracle有关的是**一整条suffix Q**的total cost是否能只看
这些block inputs；对此已有明确否定答案，甚至入口h2、只有两个blocks。

## 2. 最短清楚的实际完整后缀反例

取N6、h2入口，Q=(3,1)，这些gaps固定且对所有输入最终排序。
两种block inputs为

    all A before B: (0,3,1,4,2,5), W_Q=3;
    all B before A: (3,0,4,1,5,2), W_Q=4.

实际2-sorted输入

    x=(2,0,4,1,5,3)

在gap3有2moves，随后gap1有3moves，总5，比两block最大值4大。
其按rank读取的parity colors为B B A B A A，是两个blocks之间真正交错的分配。
§273 exact gross-edge formula或20个入口排列的actual穷举均给真实最大值恰5。
所以whole-word max count path不能无条件只保留oldchain的h! block排列。

## 3. Weighted single-pass run-merging的关键步骤也会失败

这个独立边界针对一种证明方法，而非否定single-pass source block猜想。
N9、h3、targetq2。用tokens的初始physical positions表示rank递增order：

    (2,5,0, 3, 1,8, 6, 4,7).

三个old lists分别为(0,3,6)、(1,4,7)、(2,5,8)，所有内部order正确，所以是合法h3入口。
old list A=(0,3,6)有相邻两个A-runs X=(3)、Y=(6)，中间wordW=(1,8)。
普通§138 run-merging尝试X W Y->W X Y，或X W Y->X Y W，分别得

    (2,5,0, 1,8,3,6, 4,7),
    (2,5,0, 3,6,1,8, 4,7).

两种都合法、合并A-runs，却使actualq2 inversion/moves从7降成6。
第一种翻转physical positions3,1的同奇链pair，丢1；另一受影响pair3,8不在同q-chain，
不能提供补偿。第二种丢positions8,6的同偶链pair，positions1,6不相容也不补偿。
这就是ordinary全pair平均符号论证在residue限制下失效的位置。

完整三输入的普通rank arrays为

    (2,4,0,3,7,1,6,8,5),
    (2,3,0,5,7,1,6,8,4),
    (2,5,0,3,7,1,4,8,6).

actual q2-pass逐一核7/6/6。它只说明“总有一个局部run merge不减费”的引理不成立，
没有证明全局最大值不能经更复杂修改最终达到某个block source。

## 4. 任意two-sorted fixed word的block-restricted exact费用

令N=2m+epsilon，epsilon0或1。复用§273的signed edge action A_Q(e)：
每个初始rankheight edge沿同一Q实际fold演化，累加successful gross action。
A_Q(-e)=A_Q(e)、A_Q(0)=0。只含odd gaps即可；even passes对two-sorted入口moves inert。
Q含最终1，因此排序全部入口。其真实worst为既有

    K_Q(m)=max_(1<=j<=m)[sum_(e=1)^j A_Q(e)+(m-j)A_Q(j)]. (BC1)

attainer B^j(AB)^(m-j)A^(j+epsilon)。这里是同一个actualrankpath，而非逐趟换源。

两种block colorwords只有A^(m+epsilon)B^m、B^m A^(m+epsilon)。
后者走到高度−m再返回，每个negative edge1..m恰paired收费一次，总sum_1^m A。
前者在evenN时是sum_0^(m-1) A；oddN时多出的unmatched edge0费用0，pair费用仍
sum_1^m A。因此两block的最佳总moves精确为

    T_Q(m)=sum_(e=1)^m A_Q(e).                         (BC2)

BC2正是BC1只取j=m的端点，而最优j一般较小。按blocks或height最大值本身替代
rankpath的gross费用会遗漏高fee edge上的额外occupation次数。

## 5. Pure-three词的asymptotic block loss

取Q_m为所有3的幂<N的descending word，末趟1。§273及已登记pure-three分析给
A_Q(e)=H(e)，H为balanced ternary非零digit数；真实worst已有

    K_3(m)=m[log_3 m-log_3(log m)]+O(m).              (BC3)

这是指定family的sharp渐近式，不是所有odd words的最优定理。

本节BC2给block最佳T_3(m)=sum_(e=1)^m H(e)。对第j个balanceddigit，其是否非零是
周期3^(j+1)的0/1函数，每period恰2*3^j个非零。1..m中该digit的非零次数为
(2/3)m+O(3^(j+1))。最高可能digit index为floor(log_3(2m))，对这些j求和，
误差geometric和O(m)，得

    T_3(m)=(2/3)m log_3 m+O(m),
    K_3(m)/T_3(m)->3/2,
    K_3(m)-T_3(m)=(1/3)m log_3 m-m log_3(log m)+O(m). (BC4)

所以same fixed legal suffix的block限制漏算Theta(N log N)实际moves，不只是N6偶然差1。
达到真实worst的peak j在m/logm量级，colorpath大部分是交替AB，这与整链block方向
正相反。这个结构来自已有record envelope，未额外声称证明新的optimal merger。

精确balanced-window子序列m=(3^k-1)/2有T_3(m)=k3^(k-1)，因为完整k-digit窗口
[-m,m]覆盖全部balanced ternary words一次，各digit2/3非零，对半求和即得。
因此BC4还可在任意大的整数参数上直接核exact值，无浮点rate拟合。

## 6. 在有用theta下，截成block风险会造成更严重的漏算

uniform全部two-sorted入口数S=binom(N,m)，只保留两个block inputs得到一个不同
分布。令

    L_full(theta)=log E_(uniform all入口) exp(theta W_Q),
    L_block(theta)=log[(exp(theta W_Ablock)+exp(theta W_Bblock))/2].

由真正max K与blockmax T，对任意theta>0有

    theta(K-T)-logS <= L_full-L_block
                         <=theta(K-T)+log2.          (BC5)

左界只用真正worstinput在uniform中至少质量1/S，右界用block最坏输入至少质量1/2。
finite小N或小theta时该差可为负，不能声称所有theta下full平均风险都更高。

对pure-three family、N=2m+epsilon，取§270有用量级

    theta_N=(ln ln N)^2/ln N.

由于logS=O(N)、BC4的missing fee为N lnN/(6 ln3)+较低阶，得到解析渐近式

    L_full(theta_N)-L_block(theta_N)
       = [N/(6 ln3)](ln ln N)^2+O(N).               (BC6)

因此在这个parameter下，normalized actualmoment的比例是
exp((N/(6 ln3))(lnlnN)^2+O(N))。只计算两个block sources的moment会在真正需要
风险界的区间严重低估；不能用§315的sharp block **distance-volume centers**来
断言candidateword的cost最大点或风险主导inputs也都是blocks。

这正连接§270/309/315：quotient几何和known-listcounts本身正确，但必须保留
同一rankpath的occupation/activation。BC6没有给unrestrictedcomparisons新的lower，
也没有排一切small-moment方案；它只排把F_Q截成oldwholelistblock samples的提议。

## 7. 独立verification与转向

`verify_root_whole_list_block_compression_boundary.py` 不导入冻结verifiers。
884条actual block费用与BC2一致，128个purethree actualworst模板与既有record公式一致，
N<=10枚举524个全部合法2-sorted输入核K；4096个m核balanceddigit prefix periodic计数，
300个大integer balancedwindows核T exact与recordK；26个全input/block normalizedrisk
不等式用integer指数清分母核。另实际核weighted runmerge失败的7/6/6。
所有通过，渐近结论来自BC3引用和periodicdigit解析，不由有限实验外推。

继续正向的gate仍是：允许rankpath交错的可压缩branch/occupation势，或same-history
风险messages预算。single-next-pass block猜想尚待证明/反例，但它即使为真也不能
自动压缩整个suffix。最终matching界仍未解决。
