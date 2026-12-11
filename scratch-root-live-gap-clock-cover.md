# §505 共享 exact-lag clocks 的一次进入付款与 lcm 交集退款

2026-10-16。Root 独立续 §504。将跨gap再生费用归并到同一组物理
lag clocks，排除已取得的义务、排除当前pass直接清空的公共lag，
并保留额外lcm交集退款。每个clock在第一次真实需要时按当时库存
付款，随后负载只下降并返还未用库存。任意普通INPUT/固定word，
同一actual history，无uniform reset。新增未Lean，不声明首创。

### 1. 单调的concave缺额clock

沿用 §504 normalized nondecreasing concave fee phi，phi(0)=0，
负曲率kappa_r>=0。对每个 exact physical lag ell 定义

\[
 D_\ell^\phi(x)=\phi(1)L_{\ell,0}(x)
       -\sum_{i+\ell<n,\,x_i>x_{i+\ell}}\phi(x_i-x_{i+\ell})
       =\sum_{r\ge1}\kappa_rL_{\ell,r}(x)\ge0.
 \tag{505.1}
\]

每个D_ell沿任意完整gap-sort不增加。raw fee=1时D_ell=L_(ell,1)，
harmonic fee时D_ell=sum_r L_(ell,r)/(r(r+1))。所有d-chain的再生
来源，都使用这些同一actual-input clocks，不能复制它们分别取max。

### 2. 公共倍数不能为foreign生产重复付款

对任意d,g，令m=lcm(d,g)、k=m/d。g-sort吸收其链内m-sort：
F_g F_mx=F_gx。§503给d|m时exact span耗散，后续g-pass又使
H_(d,0)不增加，因此

\[
 H_{d,0}(x)-H_{d,0}(F_gx)
   \ge kH_{m,0}(x),\qquad F_gF_mx=F_gx.
 \tag{505.2}
\]

g-pass结束后，任何ell为g倍数的lag已经有序，所以这些D_ell全为0。
在G_(d,phi)=phi(1)H_(d,0)-sum_(d|ell)D_ell中分开公共lag，得到
一个带非负退款的signed增长上界

\[
 \boxed{\quad
 G_{d,\phi}(F_gx)-G_{d,\phi}(x)
   \le\sum_{\substack{d\mid\ell\\g\nmid\ell}}
          [D_\ell(x)-D_\ell(F_gx)]-C_{d,g}(x),\quad
 C_{d,g}:=G_{m,\phi}+\phi(1)(k-1)H_{m,0}\ge0.
 \quad}
 \tag{505.3}
\]

证明公共lag的缺额和为phi(1)H_(m,0)-G_(m,phi)，代入505.2即得。
因此当前g直接清空的clock不应被用来支付foreign生产，而且仍有
剩余intersection储备C可扣。m>=n时这些量自动为0，无额外输入
或假想pass费用。F_m仅为分析factorization，实际word不插入它。

### 3. 只为pass后仍未取得的义务付再生费

固定nonnegative c_d，取P_phi=sum_d c_dG_(d,phi)，c可只支持word
中的gaps。S_t为前t个真实完整passes的positive additive closure，
截断到[1,n)。已有保序与加法传递保证其所有orders真实持有；不
把取得这些orders的prefix当免费，整个word实际费用继续计算。

若d∈S_(t+1)，则G_d(x_(t+1))=0，不会在这趟生产。若d|g_t，
§504也已证明G_d不增加。因此只保留
U_t={d:c_d>0,d∉S_(t+1),d不整除g_t}。将所有d来源按exact lag
归并，定义仅依word/c/n的deterministic load

\[
 a_t(\ell)=1_{\ell\notin S_t,\,g_t\nmid\ell}
                \sum_{\substack{d\in U_t\\d\mid\ell}}c_d,
 \quad
 R=\sum_{t,\ell}a_t(\ell)[D_\ell(x_t)-D_\ell(x_{t+1})],
 \quad C=\sum_t\sum_{d\in U_t}c_dC_{d,g_t}(x_t).
 \tag{505.4}
\]

ell已在S_t时actual clock为0，删去其未来空负载不改变R。当前
g|ell的项由505.3排除，不能只是因为clock下降就向它重复领款。
对所有components加总：自身g费用被清空，其余取得/整除义务
不会增长，尚live的foreigncomponents由505.3付款，得

\[
 \boxed{\quad
 \sum_{t<T}c_{g_t}G_{g_t,\phi}(x_t)
        \le P_\phi(x_0)-P_\phi(x_T)+R-C.
 \quad}
 \tag{505.5}
\]

R>=0、C>=0，但R-C可负，表示实际额外耗散；不应将C随意删除
再声称同样尖锐。若phi(delta)>=1且c_g>=1对每个合法actualgap，
左侧支付全部W。C_key、scans按此前C_key<=W+B独立实付。

### 4. 一个physical-lag clock只在第一次live load时进入预算

对每个ell令tau_ell=min{t:a_t(ell)>0}，无此时刻则不购买该clock。
令lambda_t(ell)=max_(u>=t)a_u(ell)，是最小的future-load majorant，
并在tau之后nonincreasing。实际clockloss非负，所以

\[
 \begin{split}
 R\le U:=\sum_{\ell:\tau_\ell<\infty}\bigg[&
   \lambda_{\tau_\ell}(\ell)D_\ell(x_{\tau_\ell})
    -\lambda_{T-1}(\ell)D_\ell(x_T)\\
    &-\sum_{t=\tau_\ell+1}^{T-1}
         (\lambda_{t-1}(\ell)-\lambda_t(\ell))D_\ell(x_t)\bigg].
 \end{split}
 \tag{505.6}
\]

这是离散Stieltjes求和的actual identity用于majorant，不是假定
各pass的最优输入相容。第一项只在首次live时买当时剩余库存；
第二项退还terminal库存；第三项在未来最大负载下降时退还尚未
使用库存。进入后的价格无上调，所以同一clock不重复购买。
未来word已预先固定，lambda只依它，不依未来INPUT随机选择。

若U_0指从t=0就提前购买的同一suffix-envelope上界，则精确有

\[
 U=U_0-\sum_\ell\lambda_{\tau_\ell}(\ell)
                 [D_\ell(x_0)-D_\ell(x_{\tau_\ell})],\qquad
 R\le U\le\sum_\ell\lambda_{\tau_\ell}(\ell)
               [D_\ell(x_{\tau_\ell})-D_\ell(x_T)]
       \le\sum_\ell\lambda_0(\ell)[D_\ell(x_0)-D_\ell(x_T)].
 \tag{505.7}
\]

所有pre-entry credit非负。特别g|ell使clock在该pass必被清空，
但该pass的load为0，之后ell-held也令load0：其剩余库存会在清空
之前退出再生预算，而不是被当作可重复foreign收费。若ell因更
一般semigroup组合才新取得，不擅自删去它当趟的source，依505.4
和actualloss处理。

### 5. 一次完整word的可审计moves充分接口

将505.5与505.6合并，完整samehistory upper为

\[
 \boxed{\quad
 W_w\le P_\phi(x_0)-P_\phi(x_T)+U-C,
 \qquad W_w+C_{\rm key,w}+B_w\le2W_w+2B_w,
 \quad B_w=\sum_{g\in w}(n-g)_+.
 \quad}
 \tag{505.8}
\]

第一式采用phi>=1、word支持上的c>=1。若要给匹配worst阶，必须
对同一个固定word的全部inputs界定真实entry purchases、release
与intersectioncredits；若给mean界，须在原始INPUT law上传输
这些真实prefix量。不能把每个clock分别取max后说同一输入达到。
本节将跨d复用明确化为a_t(ell)，去掉了重复时间收费；尚未证明
该complete预算对一个最终schedule家族已经足够小。

### 6. 初始shared clocks的exact INPUT mean与明确边界

原始X~Unif(S_n)，n>=2，每个fixed ell的actual ordered rank pair
marginal给

\[
 \mathbb E D_\ell^\phi(X)
   =\frac{n-\ell}{n(n-1)}\sum_{\delta=1}^{n-1}
        (n-\delta)[\phi(1)\delta-\phi(\delta)].
 \tag{505.9}
\]

因此505.7最后的deterministic-load initial upper可以在同一原始
law下exact求期望；不同ell无须独立。真正的entry值D_ell(x_tau)
不能用该初始uniform mean代替，除非另证实际prefix pushforward。
discard pre-entry/refund/credit后所得粗initial upper不自动是
matching预算，本节不以它宣称新复杂度阶。

### 7. 独立核验与非空正向改进

verifier核1720条同源完整clock histories、10788个actualheld
passes、360条distinct合法gaps/唯一末gap1的fullwords，以及360
个保留未来义务的未完成prefix terminal账，其中350个terminal
potential和75个terminalclock退款非零。20160个独立actual
lcm absorption、span lower bound与signed common-lag退款逐项
核对；4480个retained closure与独立coin-reachability一致。

另外有190条没有通用空趟的properfullword记录，4条有严格新clock/
intersection改善；61条positiveintersectioncredit，361条positive
pre-entry credit。独立明确fixture reverse8配word(4,3,2,1)没有
通用noops且有严格延迟进入退款。15个枚举全部原始INPUT的shared
clock均值全过。有限检查不代替505.1–9的all-size证明。

一个非冗余实际例：n8、x=(7,0,2,4,1,3,6,5)、word(3,2,1)，
harmonicphi、c=1。旧liveforeign预算为103/30，新的共享source仍
为103/30，但真实lcm credit=3，净预算为13/30。不是靠先gap1
排序或删除冗余pass产生的改善；它也不代表渐近阶已改变。

本节的正向结果是**lcm intersection退款、完整exactlag共享与
首次实际entry的一次购买/持续release机制**。下一步需对具体
fixedschedule的entry clocks和load profiles证明匹配尺度；
当前主worst matching与次uniform-original TOTAL NlogN继续
OPEN/ACTIVE，§496平均TOTAL Nlog^(3/2)N保持，新增未Lean。

| verifier/source | SHA-256 |
|---|---|
| scratch_root_live_gap_clock_cover.py | 80d59c5ab3ff326515c944a04f92ef37e16a8cd937db91fd5b48783ff15ebb04 |
| verify_root_live_gap_clock_cover.py | b89f46e8c95b8cce3eeba8b6f69a598aa74fe0eb0f96a26016c1f680ddef00c4 |
| scratch-root-live-gap-clock-cover-audit.json | 33670d5d1b5889ea27dcf9b073dd56697a955f76847b19649009a7e688686194 |
