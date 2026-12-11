# §541 Carry-dual 的无损化简与共同 fixed-word 确定性选择

2026-10-16。并行正向研究的选词路线，主代理接入。把原始 normalized rank 图的
dual 约束压缩为 noncarry DAG 加 carry residual，完全保留§539有符号 joint fields。
再用共同 WORD 条件期望提取一个固定 word+势。详证/实现见
`scratch-route-word-selection-carry.md` 及同前缀文件。未 Lean/外部验证，主 goal ACTIVE。

### 1. 真 rank-row grading 与无损 dual

保留真正 cofinite 入口 S 和 q∈S 的原始 rank 图。状态 a 的 s(a)=Σa_i，
edge 加一个 rank 后消去的共同最小值 c_e∈{0,1}，精确给出

\[
 s(v)-s(u)=1-qc_e,\qquad
 \sum_{e\in\gamma}c_e=|\gamma|/q\quad(\gamma\text{ 闭合}).
 \tag{541.1}
\]

noncarry 子图按 s 严格上升，是 DAG。carry 只能从有唯一零坐标的状态经该
坐标插入发生，故 carry 边数 M≤|V|；不假定 M=|E|/q。

给定任意 signed 全word edge field f，任意实 baseline b，若

\[
 f(e)-b+h(u)-h(v)\le c_eD,\qquad
 \rho=b+D/q,\quad H=h-(D/q)s,
 \qquad f(e)\le\rho+H(v)-H(u)\quad\forall e.
 \tag{541.2}
\]

证明直接代入541.1；可负的 D 不需截正。反向，任何普通 dual (ρ,H) 和任意 b
取 h=H+(ρ−b)s、D=q(ρ−b)，正好恢复541.2。因此

\[
 \inf_{h:\ R(e)\le0\text{ on noncarry}}
       \left[b+\frac{\max_{e\text{ carry}}R(e)}q\right]
 =\max_{\gamma}\frac{\sum_{e\in\gamma}f(e)}{|\gamma|},
 \qquad R(e)=f(e)-b+h(u)-h(v).
 \tag{541.3}
\]

这不是 cycle relaxation 或启发式。无需先解cycle price时，也可令 h(v) 为任意
起点免费、边权 f−b 的最长 noncarry DAG 路径长度，线性图工作即支付所有
noncarry 边；其 carry 最大残差可能不最优，边界明确。

### 2. 只在 carry 约束上支付共同 WORD 熵

有限 lottery Ω 的每个固定 word w 携带预先选定的 h_w，给同一 b 在全部 noncarry
边满足 R_w≤0。h_w 可依赖完整 word，不能依赖实际 ordinary 输入或它的 rank path。
若 carry 边逐条满足 E_WORD exp(λR_w(e))≤exp(λA)，λ>0，则

\[
 \exists\text{一个固定 }w_*\text{ 和一个势 }h_*:\qquad
 \rho_{w_*}\le b+\frac Aq+\frac{\log M}{q\lambda}.
 \tag{541.4}
\]

证明 Z(w)=Σ_(carry e)exp(λR_w(e))，E Z≤M exp(λA)。对同一个完整 word 前缀
逐步选择条件 Z 不增加的子树；不同 word 长度通过 stop token 处理，同一 word
多个证书则在叶上再选一个证书。得到 Z(w*)≤E Z，每carry residual≤logZ/λ，
代回541.2。没有观察输入，没有每条edge各选一个word，也没有逐阶段换来源。
若均值≤A、R−A≤R0、E(R−A)^2≤V0，则标准单侧矩不等式给更易用的充分上界
b+[A+sqrt(2V0 logM)+(2/3)R0 logM]/q。M1由直接均值选择覆盖。

这是 WORD randomness 的离线确定性构造，不是 uniform INPUT 平均界。moment
前提目前没有为 growing optimal words 证明；声明它即可推导最终复杂度是错误的。
q不能免费放大：同一ρ对应 D=q(ρ−b)，势与 residual moments 都随表示改变。

### 3. 真实 ALL-N 上界、比较扫描与付费前缀

对真正保持 S 的任意 N 长输入，q个 rank-separated 物理副本的闭合轨道有 qN边、
恰 N个carry，整个 signed additive objective 为q倍。故541.2确实给
J_w(x)≤Nρ；不是无依据消去 endpoint 势。§539 arbitrary local frames的 joint
fields满足这种 additivity，因此可直接输入此定理。

直接 comparisons 含根边界，不冒充 additive。令 B_w(N)=Σ_(g∈w)(N−g)_+。
对于非负 α,β,γ，以

\[
 \alpha W+\beta C+\gamma B
 \le(\alpha+\beta)W+(\beta+\gamma)B,\qquad
 f_w(e)=(\alpha+\beta)W_{{\rm edge},w}(e)
                     +(\beta+\gamma)B_w(N)/N
 \tag{541.5}
\]

作为共同 graph field，选词就支付目标 N 的 TOTAL 等真实费用。要一份证书统一
全部长度，则用 |w| 替代 B_w(N)/N。full sorter 候选要包含gap1或另证完成排序。
从原始输入的实际前缀 P 获取 S 后，TOTAL_Pw(x)≤TOTAL_P(x)+Nρ_total，前缀全付。

### 4. 精确算法及界限

residual denominators 的 lcm 为 d，选择有理 base θ>1，用精确 risk Σθ^(dR)，
等效 λ=d logθ。floor(log_θ Z)/d 是安全上界，因每dR为整数；实现通过有理数
比较而非浮点 log。输出selected mass和expectation mass以及逐edge dual检查。
资源/指数预算不足 UNKNOWN，无伪选词。算法是有限 offline support 上的构造，
未证明随 growing q/图规模/word support 多项式，未将计算复杂度藏入实际 sorting。

新验证terminal0并由root重跑：944 literal wholeword marker fees，3138全部小
ordinary retained-input界，116真实闭合副本，40实付原始prefix，64无损双向转换
含负D，12 signed字段；12共同选择、3UNKNOWN和1错误dual拒绝。q2/3/4及真正
held非最小q6均覆盖。简单DAG selector在Fix(4,5)选(6,3,1)给moves≤3N/2，
不优于已有该类exact5N/4，故不把校准包装成新最优。

正向收获是共同word风险的约束和熵从输入空间转到实际carry几何；最终仍需一个
growing lottery 与解析 noncarry 势证明小 carry moments、真实prefix费和小scan
density。未满足这些前提，不能宣称填上Poonen/Pratt差距。

| 文件 | SHA-256 |
|---|---|
| scratch-route-word-selection-carry.md | ba564ec52ee467bb0746ed0127089e761583853f3c38104ee82e62bd089355cb |
| scratch-route-word-selection-carry.py | 06acad4de1b652e0c9e6552dfbd2a79a882dd02c01d78e17816fa87d638f6616 |
| scratch-route-word-selection-carry-verify.py | b286645f9798a49959abdd0a900f611112ba78f87fce9a59c8910f921a3ffade |
| scratch-route-word-selection-carry-audit.json | fe6572bad4c1d551cdd1138cd63a037b74b6ed711d99faec8b975cdcf3199d58 |
