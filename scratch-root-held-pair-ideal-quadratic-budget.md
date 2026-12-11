## 459. 真实先付gap H后，LOW域缩为二元链ideals仍排固定二次势的linear预算；同图重选rank另会放宽真实轨道

2026-10-16，Root独立接455–458，未Lean。主方向仍为ALL合法固定gap schedules的worst moves/comparisons matching，次方向为uniform ORIGINAL INPUT expected TOTAL；本节只认证一种证明接口的边界。复用393/394/445的合法harmonic来源、392的真实marked-rank费与Report01保序。混合随机linear extensions、非负affine函数的顶点估价是经典工具，不claim首创。新内容是把quadratic obstruction严格搬到**已经完成真实H-pass**的可达理想域，不能从445的full cube直接断言。

取N=2H，L_i=i/R_i=H+i。实际H-sorted类由L_i<R_i组成；任意这样的普通输入都是实际H-pass的fixed point，获得该类的H-pass比较H次且moves0，所以本类不是免费假设成一个更小的像。一般入口先做H-pass最多H moves/C=H。后续完整宏带为H+d，0<=d<H，均匀随机GLOBAL word；d0已inert。每pass链长至多2，C=H−d固定，完整宏带C=H(H+1)/2，全部扫描照付。

按普通输入的数值秩揭示LOW集合I，每个物理pair状态仅(0,0),(1,0),(1,1)。I必须是H条独立链L_i<R_i的ideal；marker z必须是其合法下一点。反过来每条理想边都可延成一个真实H-sorted输入。其真实marked larger-endpoint未来费f_H(I,z)>=0可用392保背景ternary process定义，LOW/HIGH内的相对秩不影响这个marked费；对每个ONE输入沿ONE秩路径合法求和为其FULL-WORD mean。

考察ONE固定signed quadratic初始LOW势，允许所有系数依H变化、任意signed、所有位置不均匀，常数price c也任意实数。仅在真实合法ideal边上要求dominate，不要求在不可能的cube边上非负：

\[
 \Phi(I)=K+\sum_z a_z b_z+\sum_{u<v}b_{uv}b_u b_v,\qquad
 q_z(I)=c+\Phi(I+z)-\Phi(I)\ge f_H(I,z)\ge0,
 \quad I\text{ ideal},\ z\text{ eligible};\qquad
 L=2Hc+\Phi(V)-\Phi(\varnothing).
\tag{459.1}
\]

不得删端点L。固定z后，自己的partner bit由eligibility固定，其余H−1个pair独立取三态；q_z是这些三态贡献之和加常数。构造一个真实完整rank-path分布：概率1/2把每条pair作为L_i,R_i连续block、均匀随机block顺序；概率1/2先所有L再所有R、两层各自独立均匀排序。到L_i插入前，任意其他pair的三态概率为(1/2,1/4,1/4)；到R_i前为(1/4,1/4,1/2)。这些概率只用于affine期望，**没有**声称不同pair状态独立。

写q_z=m_z+sum_j[g_j(t_j)−min g_j]，m_z是完整product三态域的minimum，非负由459.1保证。每个g_j的最大顶点概率至少1/4，所以E q_z>=m_z+(max q_z−m_z)/4>=max q_z/4。每条混合rank path又完整望远镜为L。因此得到不依赖H的预算比较：

\[
 M_z=\max_{I\text{ ideal},\ z\text{ eligible}}f_H(I,z),\qquad
 \sum_z\max_{I\text{ ideal},\ z\text{ eligible}}q_z(I)
 \le4\sum_z\mathbb E_{\rm mixed\ rankpath}q_z(I)=4L,
 \qquad L\ge\tfrac14\sum_zM_z.
\tag{459.2}
\]

混合rank path是**分析证书的辅助分布**，不是uniform original input，也不是算法random word；它可以合法地在同一二次势上平均，但不允许把实际不同输入的极大费相加后叫作一个输入的cost。

393/394/445的translated unique-difference K_m,m来源，H>=m²+1、0<=k<=H−1−m²，左active在k..k+m−1，右active offset在k+m,k+2m,..,k+m²，colors精确1..m²各独色。检查**所有物理pair**：active left的paired right是high dummy；active right的paired left是low dummy；k前的right dummy仍高于对应left dummy，其余也有序。因此它们实际持有H-order，reflection也保H-order。prefix H真0 moves/C=H，完整后续word的uniform active-color restriction仍是393的random EDGE law，background真inert。左marker k的费(1+h_m)/2，反射右marker的费(h_m−1)/2。每side有H−m²个不同位置，得

\[
 \sum_z M_z\ge(H-m^2)h_m,\qquad
 L\ge\frac{H-m^2}{4}h_m,
 \qquad c_{\rm endpoint\ normalized}=\frac{L}{2H}
 \ge\frac{H-m^2}{8H}h_m.
\tag{459.3}
\]

取m=floor sqrt(H/lnH)，足够大H即满足合法条件，floor误差吸收在O(H)：

\[
 L\ge\frac H8(\ln H-\ln\ln H)-O(H),\qquad
 c_{\rm endpoint\ normalized}\ge\frac1{16}(\ln H-\ln\ln H)-O(1).
\tag{459.4}
\]

这排除的是**只由当前初始LOW ideal的ONE固定二次函数、常数price、全endpoint**组成的linear证书。允许在真实二元链域之外任意负值也逃不掉，不能以“先做H，所以445不适用”为由恢复这个候选。但不排真实binary-sort后再quadratic的非线性pullback、rank-dependent/history-dependent预算、实际联合occupation或多步Green transport。本节不给真实输入Omega(HlogH) moves；每个harmonic来源的真实完整mean仍是2m−h_m，线性，独立极大值没有同一输入相容性。

另独立校准**只留逆序图、每步重选相同图的numeric ranks**的放宽：图G只记录全部available i<=j上的L_i>R_j；在每次真正active GLOBAL color之前，允许选择任意实际H-sorted普通输入实现同图，再执行随机下一active color。每次同图重选保所有已处理band orders，图只删边，所以它给真实模型的上包络；但这不是一个固定普通输入。提供12-node exact Fraction策略证书，每node真普通输入、每color真完整numeric pass、children精确核验。H6根

\[
 x=(10,8,4,5,2,0\mid11,9,6,7,3,1),\qquad
 \mathbb E_{\rm actual\ FULL\ WORD}W(x)=49/10,
 \qquad V_{\rm supplied\ samegraph\ relabel\ policy}=121/24>H-1=5.
\tag{459.5}
\]

相差17/120来自允许更换同图内的秩信息。证书仅claim该策略值，不claim全图模型最优值，不claim真实H6全输入最大值；实际同输入49/10用独立ALL720 full words核验。前期double discovery扫描H2..5看似max H−1，H6打破的是放宽模型猜测，不是固定输入定理。ALL-H-sorted实际mean是否<=H−1/是否O(H)仍OPEN，不能把有限H<=4的真实max H−1外推。

独立验证：270 signed quadratic ideal fields/180450合法边、1950完整混合rank paths/60期望恒等；ALL2617个H<=4普通H-sorted输入/61033完整words、20726 rank-completion检查、284个完整ideal fee cells；520 translated/reflected真实held-H来源/150 active words/24全尺寸公式参数；12node/72完整numeric transitions/720同根真实full words，2资源限制返回UNKNOWN。总247885 literal held-H passes。旧冻结driver未运行/旧注册文件未修改，新未Lean。

研究出口：需保留当前真实rank相容性及actual transport，再给非线性occupation/多步预算；不能靠一次H-sort或把状态压成同逆序图解决它。ALL schedules最终matching、全部divisor atoms、growing q获得费用、ALL N拼接、deterministic ALLinput word与比较扫描转移继续未闭。已有comparison lower/Poonen与Pratt upper不变；次uniform ORIGINAL INPUT TOTAL与此WORD law继续分离。
