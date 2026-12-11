# §§518–519 独立重推式证明边界审计

2026-10-16。Root按关键不等式重新推导，不以verifier通过替代证明。
没有外部审阅或Lean验证，不作优先权声明。结论限定本项目允许
nonmonotone/repeated固定gap words的标准完整insertion模型。

1. **入口对象。** binary偏差f是同一LOWmask减其sorted prefix。
   负半轴系数-1、正半轴系数+1、总和0，particle count m给M>=m²。
   这一步不能推广为任意小实数幅度信号，后面的density bound用到
   每个整数site至多一单位质量。稀疏远距离signals仍合法。

2. **modulation恒等式。** g-sort后LOW moment只由g-residue counts
   决定；展开和packed prefix的差，quadratic恰为half Fourier能量，
   linear系数绝对值<=g/2，故|linear|<=gm。primitive frequencies
   的重复次数是w_h(d)，非独立worst选择。程序用Parseval/Möbius
   和Ramanujan两种整数法核对，未靠浮点相位。

3. **Fejér大筛。** 对1/L-separated circle frequencies，triangular
   time weight在length N interval上>=1/2。A=max(2N,L)时Fejér
   diagonal A，每侧第j点距离>=j/L；行和<=A+L²/A<=2A。
   dual bound再去weight给8(N+L)，常数不含input跨度。

4. **restricted sieve的关键跨度替换。** core |i|<=L一次估计；
   dyadic shells R<|i|<=2R以s=ceil sqrt M分三类。near用density
   a_R<=2R，其norm和<=40sqrt M；middle只log L个，用Cauchy；
   far用总moment和frequency count<=L。Minkowski后得到
   128Lm+4608JM，被16384[log2(2L)M+Lm]覆盖。没有log(array span)。

5. **高分母求和。** primitive denominators在[R,2R)时1/(4R²)
   separated；w_h(d)<=5/d。R的dyadic和分别给
   40960(4b+10)/2^b*M 和655360*h*m。各shell使用同一f，未重置。

6. **低分母转移。** D2^64、T D²，h>=T时w_h(d)<=(1+10/D)w_T(d)
   对所有odd d<=D成立；T全部gaps也合法，因为n>=2h>=2T。
   原始同一binary输入在T的mean由517.9付费，t_T129/delta1/393。
   不能换成另一个更有利input，也没有假设新image law均匀。

7. **常数吸收无重买。** high hm系数655360，当前linear2，low
   linear至多4，总计655366<2^20；low noise<=128h²。
   epsilon+a<=delta/4，Young再用delta/4，最终delta/2>=1/1024；
   noise128+393*2^40<2^50。h<T独立用517，t_h<=129，noise<2048h²。
   两分支没有growing basecase空缺。D/T只在证明内，不被算法枚举。

8. **numeric coarea。** LOW0/HIGH1采用b_tau=1_(x>=tau)。
   Q=2sum actual M_tau，投影与完整chain sort交换；同一g作用
   所有threshold，线性期望给noise2^51*n*h²。没有误把LOW编码成1。

9. **整词费用。** deterministic temperatures、independent pre-INPUT
   odd-gap choices；hnext=ceil8191h/8192。A2^64满足exact invariant。
   每pass actual moves由chain footrule<=2sqrt(nQ)/g支付，C<=W+B；
   末gap1以最后真实能量支付，不删failed comparisons/scans。
   STOP2^14避免ceil停滞，small N直接Pratt，所有N都确定排序。

10. **固定化和模型。** finite support全words都排序ALL inputs。
    lexfirst original N! mean minimizer只依N，有限Fubini给其mean
    O(NlogN)。mandatory scans给matching lower。精确synthesis
    可能很慢，不计入fixed-schedule执行成本；直接随机算法生成
    仅polylog bit工作。严格递减schedule尚未证明，不能把g重新排序。

11. **主目标不完成。** sup_x E_WORD fee为O(NlogN)，不等于存在
    fixedword使sup_x fee同阶。canonical仅选择uniform INPUT均值，
    不选择worst cost。主ALL-schedule worst matching gap仍未闭合；
    不调用goal complete。次方向在上述fixedword模型内有项目内
    正向证明，外部独立审阅与Lean验证状态仍为未进行。
