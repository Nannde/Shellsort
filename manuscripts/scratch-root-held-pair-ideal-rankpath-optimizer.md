## 460. 保真实H-order的current ternary态仅2H·3^(H−1)：非线性ideal rankpath精确优化；H7真实272/45排除H−1猜想，first-H宏带587/45排除2H−1精确界

2026-10-16，Root独立继续459，未Lean。复用392真实marked rank费用/401共享CURRENT态递推、Report01真实gap保序；Bellman/poset最长路是经典工具。新接口是将整个current orbit而非仅initial mask严格限制到实际held-H ideals，既不逐位置独立最坏化，也不在颜色后重选数值秩。复杂度降低仍是指数有限评估，不能当ALL-H渐近上界。主/次目标继续ACTIVE/OPEN。

N2H，先真实H-pass后每物理pair满足x_i<x_(H+i)，后续FULL GLOBAL random宏带offsets0..H−1，d0永久inert。设LOWsetI及marker z构成一条合法pair-ideal边：每pair状态0/1/2分别是(00)/(10)/(11)；z只能是某个0态pair的left或1态pair的right。所有真实后续宏带pass继续保持H-order，故CURRENT I与I+z也都是ideals，不是仅入口满足。所有marked状态精确计数

\[
 |\mathcal E_H|=2H\,3^{H-1},\qquad
 \operatorname{code}(I)=\sum_{i=0}^{H-1}(\mathbf1_{i\in I}+\mathbf1_{H+i\in I})3^i.
\tag{460.1}
\]

固定marker所属pair的ternary digit由left/right身份决定，将该digit从code移除即可无冲突存成2H行、3^(H−1)列。无不合法cube态、无graph-fiber reset。mask I的真实binary低阈值排序与I+z的高阈值排序在同一matching上耦合，两新mask唯一差点是newmarker；lower swap但upper不swap贡献1次marked larger-endpoint费，其余贡献0。每个完整宏带pass的实际BACKGROUND同时更新。

令A(I,z)为至少一个阈值发生binary成功的全局颜色，α_d为本pass真实marked费，T_d(I,z)为新CURRENT边。inactive颜色永久inert，故下一active全局颜色均匀；之前完成的颜色不可能再次active。完整H!词顺序的实际marked均值f_H由

\[
 f_H(I,z)=\begin{cases}
 0,&A(I,z)=\varnothing,\\
 |A(I,z)|^{-1}\sum_{d\in A(I,z)}[\alpha_d+f_H(T_d(I,z))],&\text{otherwise},
 \end{cases}
 \qquad F_H(I,z)=H!\,f_H(I,z)\in\mathbb Z_{\ge0}.
\tag{460.2}
\]

LOW与LOW+marker的物理位置和之和每次active事件严格下降，保证递推无环。保序可由真实H-sorted numeric completion再阈值化证明，也可直接binary核；不是把相邻链内背景冻结。H! scaling给整数，除active数的整除在每一current cell assert核验。C++使用精确uint64，H<=15的数值范围另保；内存与wall bound触发UNKNOWN不回objective/input。

初始rank ideal上的后缀最长路

\[
 J_H(I)=\max_{z\text{ eligible}}[f_H(I,z)+J_H(I+z)],\quad J_H(V)=0,
 \qquad J_H(\varnothing)=\max_{x\ H\text{-sorted}}\mathbb E_{\rm FULL\ WORD}W(x).
\tag{460.3}
\]

每条完整ideal rankpath恰对应一个普通H-sorted原始输入，**先对同一WORD law求费，再在ONE共同rankpath上max**。不是sum各秩单独的max，不是E max。提供choice可回建真实普通attainer。ONE非线性势Phi(I)=−J_H(I)、c0满足Phi(I+z)−Phi(I)>=f_H(I,z)，完整endpoint恰J_H(empty)，因此是这个有限rank理想域中精确的非线性primitive；不声称有闭式或linear规模。459只排固定quadratic，不能排此精确非线性primitive。

全部current marginal cells O(H3^H)，每cell H个bitmask pass，rankpath DP再O(H3^H)，共O(H²3^H)次精确算术操作/O(H3^H)cells，H!整数bit长O(HlogH)。这改进401对一般入口的O(H²4^H)有限接口，**代价是必须真实持有H-order**；不能把general全输入实验值替换成这里的值，更不能无偿假设前缀已H-sort。

完整有限solver reports H1..14，H1..6分别0,1,2,3,4,5；H7及以后：

| H | reported global held-H max WORD mean | status of independent check |
|---|---|---|
| 7 | 272/45 | exact ONE-source actual orbit and ALL5040 words |
| 8 | 8959/1260 | exact ONE-source actual numeric orbit |
| 9 | 347/42 | same |
| 10 | 846581/90720 | same |
| 11 | 117531/11200 | same |
| 12 | 14429431/1247400 | same |
| 13 | 1218711469/95800320 | same |
| 14 | 112215157/8087040 | same |

大H的**第二独立global upper未做**；数表的global最优来自上述完整solver，独立numeric DAG只确认各实际attainer的lower值。所有大H数值都不是ALL-H证明/增长规律。H14完整44641044个合法current cells/322459930 active transitions，无permutation word枚举。H15按显式512MiB总工作预算返回UNKNOWN，不能把未知格当上界或0。

H7反例普通输入为

\[
 y=(12,10,8,4,5,2,0\mid13,11,9,6,7,3,1),\quad y_i<y_{H+i},\qquad
 \sum_{\pi\in S_7}W_\pi(y)=30464,\qquad
 \mathbb E W(y)=272/45=H-1+2/45>H-1.
\tag{460.4}
\]

这才是真实固定输入反例，完全独立于459的同图重选rank放宽。先前仅H<=6支持的ALL-H-sorted均值H−1猜想，现已FALSE；一般O(H) gate仍OPEN。先H-pass的实际获取费用不能省掉：取x为y左右半互换，所有7个pair实际交换，H-pass moves=C7、输出恰y；接uniform permutation of offsets1..6，全过程固定原始输入、先后轨道相容。

\[
 \mathbb E_{\rm first\ H,\ uniform\ rest}W(x)
 =7+272/45=587/45=2H-1+2/45>2H-1,
 \qquad C(x)=H(H+1)/2=28\ \text{every word}.
\tag{460.5}
\]

后者ALL720真实完整词独立核验，排除该word law的2H−1精确界。不是uniform FULL word on原始x，不是所有固定schedule lower；宏带本身也不是完整sort，小gap后缀另付。完整宏带比较扫描quadratic，纵有linear WORD moves也不直接给主目标或uniform INPUT TOTAL上界。

独立验证的numeric DAG只储存**整条普通数值数组**，literal standard insertion计算每个完整g-pass；不使用marked bitmask/ternary编码/rankpath优化。永久inert颜色可忽略，其active law均匀；每个current-array节点精确H!整数均值并逐pass核H-order。所有14个实际attainer均独立确认；H14实际267997 numeric states，不把该小orbit数当global rank图状态数。H<=4另literal ALL2617普通输入/61033全词得到第二globalmax；56合法marked cells经literal numeric completion/ALL词独立对照；H7全词+真实prefix反例均核。所有最终counts见audit，UNKNOWN无值/非法ideal拒绝也检查。旧冻结driver未运行，新未Lean。

下一证明门槛是从这个保真实rank相容性的非线性primitive中提取**随H一致**的occupation/Green transport预算；不能再追H−1/2H−1已false的sharp猜想，也不能仅靠继续扩大有限表。主ALL合法schedule最优worst-case matching、divisor atoms、多尺度拥塞、真正prefix获取、ALL-N stitching及比较transfer仍未闭；次uniform ORIGINAL INPUT expected TOTAL保持独立。
