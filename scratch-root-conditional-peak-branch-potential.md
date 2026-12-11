# 共同整条后缀的条件最大分支势：强制通路与最大费用边占用

2026-10-11。Root 独立续推 §§306、308、320。§273 已给 two-sorted 完整输入
worst moves 的一参数公式；本节将它提升成每个 rank ideal 的显式条件势，并接回
支付首趟的任意原始 mask。证明保留同一 initial rank path 与整个 fixed word，
不分别最大化每趟、每中心或最终输出 fiber。新增未 Lean 验证，无首创声明。
这是具体 positive 势表达，而非把 general suffix DP 重新命名；仍没有最终 small-entry bound。

## 1. 先修正收费端点：条件值不能混用两种全局相同的 coarea

N个keys互异，two-sorted输入每个 numerical rank 对应 initial parity color。
已揭示最低 ranks 的 even/odd 数量是 (a,b)，剩余 tokens 各 list 内仍递增。
若下一 rank 属于 even，initial height h=a-b 的 slope 为+1，否则为-1。

§273 的 directed g_A/g_B 按新揭示 rank 作为较大 endpoint 收费；§306 则按
实际 insertion rank 即较小 endpoint 收费。完整 W 相同，但 conditional future
value 不同，因为 cross-selected/unselected inversion 由不同 rank edge 先后支付。
本节必须使用 §306 的真正较小 endpoint action，不能把旧 g 直接搬入条件势。

对 odd q=2r+1，lower ranks physical prefixes长度 a,b，下一个 even token 位于2a。
它左侧同qchain的较大tokens在 odd slots，共 ceil((a-b-r)/q)_+ 个。
下一个 odd token位于2b+1，则 earlier even larger count为ceil((b-a+1-r)/q)_+。
因此 smaller-endpoint gross fees为

    gbar_q(h,+)=max(0,ceil((h-r)/q)),
    gbar_q(h,-)=max(0,ceil((1-h-r)/q)).                (CP1)

own parity earlier tokens 全是 lower，不产生这些 successful shifts。这个数就是
实际 insertion步骤成功移动，不含稍后把该token推回右侧的移动。
q even 在 whole two-sorted history 下 moves恒0，可删除或保留零费identity。

对任意 finite word Q（任意order/repetitions，q>=N、没有最终1均可），给每pass
非负 moveweight alpha_j。用旧 exact vertexfold F_q，从 original h,slope sigma
更新当前两endpoint heights，保每次 slope±1。定义

    L_Q(h,sigma)=sum_j alpha_j gbar_(q_j)(h_(j-1),sigma_(j-1)),
    h_j=F_(q_j)(h_(j-1)),
    sigma_j=F_(q_j)(h_(j-1)+sigma_(j-1))-h_j.

对 even gaps 上述update为identity。L就是该同一个numericalrank整word的weighted
实际较小endpoint moves。它不依赖absolute rankclock，只依initial h,sigma。
额外outputhistoryconstraints若删去某些paths，下面只能upper；exact式入口是全部Fix2。

## 2. 配对edge费用与有向基线路费

给 unit height edge e=(e,e+1)，定义

    A_Q(e)=L_Q(e,+)+L_Q(e+1,-).                       (CP2)

它等于 §273 paired action的weighted版本：centered quotient d=(e+r)//q 的
fee为alpha|d|，residualedge E_q(e)=(-1)^d(e-qd)。较小/较大endpoint directed
splits虽不同，两方向之和一致。所有 A>=0、A even、A(0)=0。

令两初始 lists 容量 n0=ceilN/2、n1=floorN/2，当前计数(a,b)，设

    s=a-b, t=n0-n1, u=n0-a, v=n1-b,
    P=min(u,v), lo=min(s,t), hi=max(s,t).

后续合法 rank words 恰是所有长度 u+v、从 s 到 t 的 unit walks，有 u up/v down。
有限list capacities自动满足：任何prefix up数量不会超过最终u，down同理。
在每个 edge 上，向上/下遍历数的差由 endpoints 决定。强制净通路是 s 到 t 的
单调 path，方向按 s<t 或 s>t。令它的 exact directed baseline为

    B_Q(s,t)=sum_(h=s)^(t-1)L_Q(h,+)             if s<=t,
             sum_(h=t+1)^s L_Q(h,-)             if s>t.

每条额外 up/down pair 收费 A_Q(e)。任意后续walk的 weighted费用exact写成

    B_Q(s,t)+sum_e n_e A_Q(e),
    n_e>=0 integer, sum_e n_e=P.                      (CP3)

这一次性分解固定了全部stage action；没有相邻threshold求和的rank-span重复倍率。

## 3. 显式 peak branches：每个 conditional node 的 exact value

可访问 edge 集合为

    E={lo-P,...,hi+P-1}.

当P=0且s=t时E为空；下面允许 baseline branch。
定义为了让同一walk访问 edge e 而强制支出的 paired-edge距离与费用：

    d_e=0, F_e=0                             if lo<=e<hi;
    d_e=lo-e, F_e=sum_(z=e)^(lo-1)A_Q(z)      if e<lo;
    d_e=e+1-hi, F_e=sum_(z=hi)^e A_Q(z)       if e>=hi.

每个可达edge d_e<=P。exact conditional remaining value是

    U_Q(a,b)=B_Q(s,t)+max({0} union
                    {F_e+(P-d_e)A_Q(e): e in E}).     (CP4)

这是给定word的明确 finite formula；edgefees仅由 explicit fold arithmetic 求出，
无remaining-value oracle。A的prefixsums计算全部F_e，单node O(N)branches；
先给整个 feasibleheight interval预计算 L/A需 O(N|Q|) arithmetic。
与count-gridDP的O(N²)states不同，本式单点只扫描一维actualedge profile。
若要全部conditionalnodes，保守算术O(N³+N|Q|)，未声称最佳实现。

上界证明：对任意真实未来walk，选它访问的 A最大edge e。若此edge在forcedbaseline
之外，走到它并回向terminal必须经过上面d_e个pairededges，各至少一次。
移除这些强制pairs，其余P-d_e个pairs费用至多 A(e)；到baseline内的edge则没有
额外forcedpairs。故全walk不超过相应CP4 branch。若所有A=0，费用恰baseline。

反向每个branch都同源可达：先从s沿单调路径到e的一个endpoint，插入P-d_e次
来回该edge的oscillations，再沿单调路径到t。baseline外的excursion恰用d_e pairs，
baseline内无需excursion；总up/down counts仍u/v。该rankcolorword构造actual输入
completion，并且对所有passes走同一foldorbit，actualweightedmoves等于branch。
因此CP4是equality，而非branchupper拼接。

## 4. 不只是 whole-input maximum：rank-edge势严格下降

终点(a,b)=(n0,n1)时U=0。任意合法 nextcolor给 exact Bellman identity

    U(a,b)=max{L_Q(a-b,+)+U(a+1,b) if a<n0,
               L_Q(a-b,-)+U(a,b+1) if b<n1}.          (CP5)

这不是拿Bellmanoracle定义U：CP4已经给无recursion的表达和size-independent证明，
CP5从实际completion的分解推出。故对每条可行 rankedge均有

    U(a,b)-U(next)>=L_Q(a-b,slope).                    (CP6)

沿任何initialrankpath telescoping支付整条Q的moves，不只单pass。
它是辅助rank-revelation势，不声称同一个U沿实际物理swap时间逐次下降。
任何 chosen branch maximizer都可重建合法 rankcompletion，有至少一个tightfirstedge。

当s=t=0、u=v=m，negative/positive e的paired symmetry使CP4正好降为旧273
max_(1<=j<=m)[sum_(z=1)^jA(z)+(m-j)A(j)]，不是重复宣称旧initial公式为新定理。
新增是任意(a,b)、unequal remaininglengths、真正较小endpointrankfees、
arbitraryweightedwholeword与first-masklift。非零baseline不能丢。

固定s,t时，每个已可达branch对剩余paircapacityP为affine函数，斜率A(e)，整个值
取这些branch的maximum。分支只在可达门槛P>=d_e后生效，不能把尚不可达最高feeedge免费加入。
CP4明确展示“先付到达的forcededge费用，才能重复占用最高费edge”的共同费用预算。

## 5. 回接 arbitrary original mask：完整word(2,Q)的显式势

设首gap2的moveweight alpha0>=0，原始已揭示rankmask I，a/b为其中even/odd数量。
§308 firstpass remainingmax可同时与任意剩余颜色word实现，因此完整conditional值为

    V_(2,Q)(I)=alpha0[binom(n0-a,2)+binom(n1-b,2)]+U_Q(a,b).  (CP7)

这里A/L对Q已有各passweights。重建时每个新color选初始对应chain中最右的未知
token，保证首趟unknownpairs全反序，并实现CP4同一后缀maximizingcolorword。
所以V完全count-lumpable，原始mask有任意holes也不需额外状态。

更一般首pass同时weight alpha0 moves、beta0 comparisons，则已证明§308的
显式修正可原封不动加入（不声称suffixcomparison也有CP4）：

    V(I)=(alpha0+beta0)sum_r binom(n_r-a_r,2)
          +beta0 sum_r(n_r-a_r-ell_r)+U_Q(a,b),        (CP8)

ell_r是首chain最早已揭示tokenlocalindex，emptychain取n_r。
CP8目标为firstweightedW/C + suffixweightedMOVES。它不是fullcomparisonformula。

作为CP7的辅助rank势，对原始edge I->I+v，actualremaining两endpoint收费
严格满足 V(I)-V(I+v)>=omega_(2,Q)(I,v)，且终点0，与§306接口一致。
特别firstpass从empty的值首费U2=Theta(N²)，所以这个显式positive公式本身
尚不能生成最终nearlinearupper。h随N增长的multi-chainhistory仍需新压缩与统一预算。

## 6. Comparisons 可以安全支付，不能伪造clockfreeexactlaw

suffix actualfailedcomparisons需要绝对rankclock和earlier-chainrecord条件，通常
不能仅用h/slope描述，故本节CP4只对weightedmovesexact。一个安全auxiliary势是

    V_cmp_bound(a,b)=U_Q(a,b)+(n0+n1-a-b)sum_j beta_j,

其中U使用moveweight alpha_j+beta_j；每rank/pass至多一次failedcomparison，
即支付sum beta。初始fixedwordupper因此仍含 Nsum beta的实际scanbudget。
也可用§273已有clock-heightDP求exactC，未在此新宣称comparisonoracle。
不能把moves分支当comparisons的同一个attainer或同一个exact value。

## 7. 核验、边界与下一步

verify_root_conditional_peak_branch_potential.py 独立实现CP1foldaction，
generic conditionalwalkDP，physical insertion逐numericalrank成功移动credits，
以及CP4closedbranches。3801个conditionalstates、5684条有效rankedge不等式、
6940wholewordactualruns、52136个较小endpointactualcredits、3801全physical
conditionalmaxima、1800largerweightedarbitrarywordstates、1008任意firstmask
完整value与CP7相等核均通过。包括emptyQ、even/increasing/repeatedgaps、gap>N、
没有最终1与非均匀passweights。无限证明来自paired-traversal与explicitpathattainers。

与§320的outputfiber门不同，本势定义在共享initialrankideal上，不要求conditional
outputrisk局部平滑。它给实际wholeword费用一个明确的maxbranch/occupation结构，
但尚未给smallentry，不能把O(N²)首费或两链限制当作任意全输入免费条件。
下一globalgate是这种“forcedreach+peakoccupation”机制的多链/非整除共同历史预算，
或利用已支付prefix排除昂贵branches；最终matching问题继续active。
