## 465. complementary residue源共同支付两种small gaps：通用带闭合比较最优仍Theta(N sqrtH)；局部gcd-essential atom给任意完整WORD的实际move门槛

2026-10-16，Root独立继续464，未Lean。复用432真实rank-block直和/保留所有local record边界、420 joint primitive必要支持、464已付upper与Report01保序。周期residue固定点、互补优先级和inversion pair计数是经典方法；coarse gcd来源也有旧61/局部审计先例，不claim新gcd排序原理。新组合是一个全word相容的互补双来源恒等式，直接支付两small-gap获取与其**联合**窗口义务；不是独立相加464的两个lower。

### 一、一对初始p-sorted普通输入，对整个WORD保持同源

固定N>=2H>=4，1<=q<H，1<=p<=H且p不整除q。连续physical rankblocks长度H（末块r不足H）；每块内位置i按(p-residue优先级, floor(i/p))赋值再ranknormalize。X+优先级为0,1,..,p−1，X−反向；每块数值范围按物理block顺序递增。两者都是真普通排列，真持有p与EVERYg>=H，包含初始H/span入口。

同q-chain的一对positions i<j，若p|(j−i)，两来源都保持这对递增；否则p-residue优先级逆转使其中恰一来源在这对逆序。不同rank blocks从不产生跨block逆序。令I(ell,g)=sum_(k>=1)(ell−kg)+为长度ell倒序块的g-inversion数量，N=tH+r，得到精确式

\[
 W_q(X^+)+W_q(X^-)
 =t\,[I(H,q)-I(H,\operatorname{lcm}(p,q))]
   +I(r,q)-I(r,\operatorname{lcm}(p,q)).
\tag{465.1}
\]

这里W_q就是该ONE真实q-insertion pass的全部successful shifts。globalq-chain穿越rankblocks时较早块的键都更小，moves只在各块内发生，所以不需要H整除p/q/N；comparison不套用错误的local根修正，下面只用真实C_q>=W_q及scanlower。

若完整word的其他small gaps都是p的倍数、其余g>=H，则它们在X±上全fixed。无论q在何处第一次出现、其他g如何穿插/重复，first q之前数组未变；q之后p及全部large orders保留，q也已持。因而**整个word只有第一次q能移动**，选X+或X−一次后不再更换输入。若q出现n_q>=1次，有

\[
 W_w(X^\pm)=W_q(X^\pm),\qquad
 C_w(X^\pm)=C_q(X^\pm)+(n_q-1)(N-q)
                 +\sum_{g_j\ne q}(N-g_j).
\tag{465.2}
\]

这是actual records全保留的比较式，C_q不被替成W_q+scan。该来源在其他pass上本来有序，是合法初始输入，不是中途重新挑一个p-sorted image。每对来源由全gap set决定、与pass顺序无关；改变gap set时来源可能改变，所以不据此声称任意随机gap-set混合也有同一个worst输入。

### 二、即使p与q互补，较小q的实际获取仍可昂贵

p不整除q意味着lcm(p,q)>=2q；I(ell,g)随g单调，且odd q-lag的pair数量至少even q-lag数量。因此I(ell,q)−I(ell,lcm)>=I(ell,q)/2。465.1中至少一个全局来源的W_q>=tI(H,q)/4。

q<=H/2时I(H,q)>=(H²/q−H)/2>=H²/(4q)，tH>=N−H>=N/2，所以选定来源W_q>=NH/(32q)。q>H/2时，first q的scan N−q>=N/2本身给相同comparison量级。综上，两来源之一在整段word中满足C_q>=NH/(32q)。同一来源还逐趟支付universal closure必需的大gap扫描；这两个费用属于不同passes，可在同源账本中直接相加。

### 三、两种small gaps的联合primitive余数不能独立计数

现取最多两种不同gap<H的universal band-closing words，其他合法g>=H任意穿插/重复，初始仍是C_(N,H)=Fix(H,allold>=2H)。零/一种small gap由464已处理；两种写q<p<H（实现中p=H可表示仅一种smallgap）。取联合S=<H,q,p>、B=[H,H+q)\S、b=|B|、U=sum_(e∈B)(N−e)。每个bprimitive仍必须在word某处literal执行：若缺它，一个large g>=H与它的正差小于q，不能再加任意positive小generator和；两个large已>=2H。ordinary fixed-point witness可同时持有q,p,H、所有其他large/old但反转missing primitive。

Window内S成员除H外只能是aq+kp；因为多一个H与任何positive量已>=H+q。固定k时q倍数只能给至多一个window值，k<=floor((H+q−1)/p)。所以

\[
 q-b\le2+\left\lfloor\frac{H+q-1}{p}\right\rfloor
 < H/q+3.
 \qquad b\ge q/2\Longrightarrow
 U\ge b(N-H-q)+\frac{b(b+1)}2\ge\frac{Nq}{16}.
\tag{465.3}
\]

后一式把holes放到window最末端以最小化scan，且N−H−q>=0；利用b>=q/2,q<=H<=N/2得到Nq/16。没有把q-only与p-only的saving相加，complementarity直接由联合S承担。

取465.1中W_q较大的来源，U在该同一输入上也是large-pass真实扫描，故更精确的coherent lower是U+max{N−q,半个465.1右端,NH/(32q)}。若q<=4sqrtH，仅获取费就至少NsqrtH/128；若q>4sqrtH，则H>16,q>16，465.3给b>3q/4，故U>=Nq/16，已更大。

允许至多两种small gaps的比较minimax记OPT_2，upper直接复用464的一种gap整数根构造（此类允许少用一种）。因此

\[
 \frac{N\sqrt H}{128}\le\operatorname{OPT}_2(N,H)
 \le7N\sqrt H,\qquad
 \operatorname{OPT}_2(N,H)=\Theta(N\sqrt H)
 \quad(N\ge2H\ge4).
\tag{465.4}
\]

所有gap选择可任意依N/H，允许primeH、任意gcd和非整除N、任意large-gap趟数/穿插/重复。upper是worst-input valid已付schedule，不是假定p取得便宜。lower选择ONE输入支付整个word，最坏comparison的pair可依gap set选定，未声称每一输入都昂贵。总阶数与464相同，说明**两种不同small gaps的语义互补还不能越过这条generic closure架构瓶颈**。

在topH=floor(N/2)真实首H获取后，所有old跨度约束自动成立，首Himage恰全部合法入口。由此“至多两small-gap段先universal close top band、再任意sorting suffix”的最优完整比较阶数仍Theta(N^(3/2))；lower不能被后续suffix删除，upper由464显式Pratt completion取得。不是所有Shellsort words lower，也不是该类move-only matching theorem。

### 四、一个适用于任意固定WORD的局部gcd-essential move门槛

对ANY合法固定word，取任意N>=2H>=4，A是word中全部不同small gaps<H。选g∈A，令d=gcd(A\{g})，空集时用d=H。若d不整除g，则d>=2，其他small gaps都是d的倍数。用前述X±但令p=d,q=g，它们真持有所有other small gaps及ALLg>=H。任意word顺序都只有first target g正moves。

\[
 \max_{\sigma\in\{+,-\}}W_w(X^\sigma)
 \ge\frac12\left[t\{I(H,g)-I(H,\operatorname{lcm}(d,g))\}
 +I(r,g)-I(r,\operatorname{lcm}(d,g))\right],
 \qquad g\le H/2\Longrightarrow\max_xW_w(x)\ge\frac{NH}{32g}.
\tag{465.5}
\]

该式不要求universal band closure、不限制word有多少different small gaps，只要求选定g是这个局部support的gcd-essential atom。它可用于完整sorting word的actual moves检查，而非仅比较scan。所有其他pass真的fixed、scan仍支付；不是把gcd误当完整sorting的充分条件（05早已否定）。

特别地，完整sorter必含gap1。令d_H是所有2<=g<H的support gcd，空集用H。若d_H>1，即使非1的**全局**support因large gaps而gcd1，local atom仍给

\[
 d_H>1\Longrightarrow\max_x W_w(x)\ge NH/32.
 \quad
 \max_xW_w(x)\le K N(\ln N)^a
 \Longrightarrow d_H=1\text{ whenever }H>32K(\ln N)^a,\ 2H\le N.
\tag{465.6}
\]

例如加入coprime large gaps并不能修复其下方的powers-of-two residue atom。Verifier给非1全supportgcd1但localgcd2、最终确实排序的完整word，真实moves仍达到门槛。此必要条件本身不难、不是新的通用polylog lower；Pratt的小2/3 support与其他局部gcd-robust families能逃过它。

### 五、三种或更多small gaps的边界仍须真实联动证明

若其他small gaps的gcd已整除target，则本方法返回NO_GCD_CERTIFICATE，绝不据此返回0费用。{1,2,3}对每个target都有other gcd1，{2,3,5}也如此；它们说明至少三种gap时可以同时没有这种single-target固定点。这里没有证明三种足够高效，也没有把两gapbarrier对各pair累加。那样会在不同pair之间换初始来源，失去ONE历史相容性。下一需要保multi-target实际交通、数值半群holes与跨scale预算，而不是只增加pairwise gcd检查。

### 六、独立复现与主目标

新puremodule生成互补普通来源、exact465.1两pass总和与chosen source、联合window支持价，以及任意gcd-essential target来源。独立verifier用标准完整insertion：4092 literal互补passes、2046 SAME初始input任意穿插隔离/21357实际passes；21320 allpair/allN联合scan-charge、358遗漏joint primitive真实fixedpoints、330实际联合closure word。

另32072 ALLtiny两connector closure histories/28完整word worstlower、78继承已付upper；15多gap essential target全word、5非1全supportgcd1但localgcd2的完整sort move lower；2 gcd-robust三gap方法边界、3UNKNOWN无source/cost。Allsize证明是465.1–6，不用有限fit外推。未运行/改写旧frozen mutatingdriver，新未Lean。

Main ALL合法input-independent schedules worst moves/comparisons matching与secondaryuniform ORIGINAL INPUT expected TOTAL仍OPEN/ACTIVE。新结果约束了两connector generic acquisition及明确的局部divisor atoms，未消除所有gcd-robust multi-gap schedules，也未完成全N最终最优构造。
