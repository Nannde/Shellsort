# 任意有限长度N<=3q的sharp同源费用：两次gcd边界激活

2026-10-11。Root 独立将§312的N=3q定理闭合到所有0<=N<=3q，含不齐gcd链。
这是一个真正有限全输入上界与普通秩clock达到源，不由实验外推。
新增未Lean验证，无首创声明；仍限q<h<2q及最多三层新链，未给最终all-word渐近界。

## 1. 有限公式

设正整数q<h<2q，0<=N<=3q，g=gcd(h,q)，正部记z_+=max(z,0)。定义

    U(N,q)=(N-q)_+ +(N-2q)_+,
    D(N;h,q)=min{g,(N-h-q+g)_+}+(N-3q+g)_+,
    A(N,h)=(N-h)_+ +(N-2h)_+.

则整个h-sorted入口class的精确最坏费用为

    max_(x in Fix(h)) W_q(x)=U-D,
    max_(x in Fix(h)) C_q(x)=U.                        (FD1)

两个最大值由同一个普通排列实现，所以任意非负混合目标也可相加。
这里U是所有长度<=3的q-chain的无约束最大inversions和最大insertion comparisons，
而D是由旧h排序引起的sharp真实move缺额。

再按§271首趟reverse-source，完整任意输入两pass prefix有

    max W_(h,q)=A+U-D,
    max C_(h,q)=A+U,                                  (FD2)

仍由同一原始输入达到。没有末趟1，不声称两pass已经全局排好。
N<q、N<h时相应pass为identity，公式自动处理，不能忽略有限空链。

## 2. Coprime分块：只有三种边界状态

先设g=1，P=h+q。因为q<h<2q，有2q<P<3q。
对一个长度n<=3q的coprime数组，deficiency恰为

    d(n)=0 if n<P;
         1 if P<=n<3q;
         2 if n=3q.                                  (FD3)

上界的证明：第一段无约束ceiling U显然有效；第二段容纳§312长度P的old+h/reverse−q
rotation cycle，故全部reverse candidates不能同时出现，至少缺1；最后一段由§312
单edge deletion仍有cycle的short-cut证书，至少缺2。
comparisons上界每条长度1/2/3链分别0/1/3，合计恰U。

下面逐段构造同时达到moves上界和这个comparison ceiling的真实h-sorted输入。

## 3. 三段rank clock及边界验证

n<=q时全q-chains为singleton，取任意h-sorted排列即可，例如identity。
n>q时，设

    v=n-q       if n<P;
    v=n-2q      if P<=n<3q;
    v=2q-h      if n=3q.                              (FD4)

定义score_i=((i-v)h^(-1)) modP，对(score_i,i)按lexicographic顺序赋互异ranks。
所有+h steps使score加1 modP，+q使score减1 modP。
同score只可能在物理差P处出现，P>2q且P>h，所以实际q-chain pairs与oldh-arcs
都不发生ties，tie-break不影响计数。

第一段n<P：v=n-q，唯一old+h wrap source为c=v+q=n，已在数组外。
score0位于最后q个物理位置的首位v，所以没有从score0出发的合法+q step。
所有q-chain严格反向，W=C=U，缺额0。

第二段P<=n<3q：v=n-2q满足0<v<q，并且q-chain r=v恰长2（v+2q=n越界）。
唯一old+h wrap source为c=v+q=n-q>=n-h，已在old arcs合法source范围以外。
重复score0位置v+P=n+h-q>n，也不在数组内。故所有q-chains反向，只有r=v
这一条长度2链的scores为(0,P-1)，恰已正序。它失去1个inversion，但无论反向
还是正向，该两元素链都作1次比较。因此W=U-1、C=U同时达到。

第三段n=3q复用§312的v=2q-h：所有链reverse3，唯一特殊链relative(0,2,1)，
损失2个inversions却仍需3次comparisons。所以W=U-2、C=U。
这也说明FD4不能直接机械延长第二段取v=q：该选择虽然同样损失2个moves，
特殊relative pattern变成(1,0,2)，只需2次comparison，不能证明共同comparison极值。
最后一段的origin切换是同源W/C证明的必要细节。

## 4. 不齐gcd分块给正部闭式

将原N位置分成g个physical mod-g classes，非空class r的长度

    n_r=1+floor((N-1-r)/g).

缩放q'=q/g、h'=h/g，coprime，且各n_r<=3q'。注意q'>=2，因为q'<h'<2q'
不容纳q'=1的整数h'。每class的deficiency由FD3给一个或两个单位，合计

    D= #{r:n_r>=h'+q'} + #{r:n_r=3q'}.

第一个count是min(g,(N-h-q+g)_+)；第二个count在N<=3q下是(N-3q+g)_+。
空classes不计入，两个公式在N0时均为0。于是得到FD1的D闭式。

独立在每class用FD4构造，并给它们不交rank intervals，所有rank合成普通0..N-1排列。
q/h都为g倍数，passes不混classes，达到源费用可精确相加。
合计无约束q-chain ceiling为U=(N-q)_++(N-2q)_+，合计首趟ceiling为A；
逐h-chain反转该达到源，实际h-pass输出正是它，首趟W=C=A，证明FD2。

这消除了整除N/g、N/q与齐链长假设。Deficiency第一激活可能提前至N=h+q-g+1，
对应一个较长gcdclass先容纳完整rotation；第二激活从N=3q-g+1开始，
对应某些classes先达到完整三层长度。

## 5. 能用于什么，尚不能用于什么

FD1是整个Fix(h)上的统一上界；对任意真实prefix output若已h-sorted，即可合法使用。
sharp lower只保证在无额外old约束的整个class可达到，不能把modular clock默认成任意
更强prefix的共同source。FD2支付首趟但也仅是这两pass，若拼接后缀仍须保持同一个
actual output/费用deficiency，不能分别最大化再求和。

各q-chain长度4或更大时，旧h约束又会直接禁止某些q-chain long lags；FD3不会继续
只有0/1/2三个阶段。本文不将N>3q时第二正部继续外推，也未证明固定N/q下各层的
任意普遍模式。L<=3时C ceiling与W ceiling缺额不同，进一步提醒不能把move改进
无条件乘常数转成comparison改进。

## 6. 独立验证

`verify_root_finite_three_level_deficiency.py` 不导入旧verifiers。
q2至30所有h及所有0<=N<=3q的27405个完整达到源，包含6648个不齐gcdclasses例；
另300个q<=4096参数，共1847390个真实物理位置，实际q-pass和首趟reverse h-pass
都核同源W/C达到FD1–2。
q<=6的225个全finite参数再用独立h-list rank DP核W、C、W+C三个真正最大值，
共356874states，全部与FD1吻合。size-independent证明如上，不靠计算外推。
新增未Lean验证，最终goal仍未解决。
