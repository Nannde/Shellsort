# 任意两增量的有限夹逼与固定增量的精确二次主项

2026-10-11。Root 独立续推。本文复用 §138 的普通两链 inversion 最大值，
将其用于 lcm 约束放松；下界来自实际旧链 rank blocks 的随机排序与条件期望。
这是单个 entry pass 以及支付首趟后的两 pass 定理，不能逐趟换源相加。
未 Lean 验证，无首创声明；两 pass 主项可能已有经典表达，本文登记可复用的有限接口。

## 1. 定义与所有有限参数的结论

取整数 N>=0、h,q>=1，keys 互异。Fix(h) 是所有物理 h-chains 内部递增的数组。
W_q(x) 是标准 insertion q-pass 的成功移动数，等于该 pass 前各 q-chain 的 inversion 总数。
记 Phi(N;h,q)=max_{x in Fix(h)} W_q(x)。定义

    U_t(N)=sum_{j>=1}(N-jt)_+
          =sum_{r<min(t,N)} binom(n_r(N,t),2),
    g=gcd(h,q), k=h/g, l=kq=lcm(h,q),
    V=U_q(N)-U_l(N).

每条实际 q-chain r 的长度 L_r 写成 k a_r+t_r，0<=t_r<k。令

    B=sum_{r<min(q,N)} [(a_r+1)binom(t_r,2)+a_r binom(k-t_r,2)].

那么对全部有限 N,h,q（包括 gaps>=N、k=1 与空数组）均有

    ceil(V/2) <= Phi(N;h,q) <= (V+B)/2,
    0<=B<=N(k-1)/2.                                    (GP1)

(V+B)/2 是整数。区间宽度至多 N(k-1)/4。此处 B 本身是上面的和；
verifier 内变量名 bonus_twice 表示相对于 V/2 的两倍修正，数值仍为 B。
不把 B 再乘或除一次 2。

## 2. 上界：在每条新链内放松成普通 round-robin lists

所有 h-sorted 数组都 l-sorted。在同一 q-chain 中，相隔 k 个 local slots
正好相隔 l 个物理位置，所以每个 modulo-k local list 都递增。
先删掉不同 q-chains 之间的额外旧 h-arcs，只会增大可取最大费用。
每条长度 L=ka+t 的新链于是成为 k 条自然交织的普通递增 lists：
前 t 条长度 a+1，其余长度 a，允许空 lists。

对两个 local lists s<u，物理次序自然交替。若两者等长 n，§138 two-list lemma
给最大 cross inversions n(n+1)/2；总 cross pairs n^2，其中多出的一半修正为 n/2。
若长度为 n+1,n，较长者先出现，最大值 n(n+1)/2，恰为全部 cross pairs 的一半。
这些 pair 上界在同一个 local rank assignment 中同时达到：把 local lists 按
k-1,...,0 的逆 residue 次序整链成块排列。因而该放松问题的 exact 最大值为

    sum_{s=1}^{k-1} s binom(n_s+1,2)
      =binom(a+1,2)binom(k,2)+(a+1)binom(t,2).          (GP2)

这个局部同源 attainer 不保证不同 q-chains 的 attainers 能共同满足旧 h-arcs，
因此 (GP2) 这里只作为原问题的上界，未证明 finite Phi 的 block optimality。

同一新链中、不同 local modulo-k lists 的 pair 总数正是该新链中
属于不同旧 h-chains 的 pair 数：位置差同时为 h、q 的倍数，当且仅当为 l 的倍数。
把所有新链加起来得到 V。等长 pairs 的 bonus 是
(a+1)binom(t,2)+a binom(k-t,2)，即 B 的该链贡献。
因此 (GP2) 求和等于 (V+B)/2，证明上界。

每条 local list 的长度最多被 k-1 个等长伙伴计一次，且每个伙伴 pair 被数两次。
故该链 bonus <=(k-1)L/2。对所有新链求和得 B<=N(k-1)/2。

## 3. 下界：一个真实旧链 block 输入，且可显式构造

将全部非空旧 h-chains 随机排序，每条旧链分配一个不交叠的连续 rank block，
其内部按物理位置递增。这是实际 Fix(h) 输入。任意在同一 q-chain、但不同
h-chains 的物理 pair，都以概率 1/2 成为 inversion；同旧链 pair 永远不会反序。
由期望线性性 E W_q=V/2，于是某一个实际 block 输入满足 W_q>=ceil(V/2)。
此论证不要求这些 pair 事件相互独立，也不宣称每个 pair 的首选方向同时可达。

可用条件期望给确定性 source：M[r][s] 计当旧链 r 的 rank block 低于旧链 s
时产生的合格 inversions。对尚未排序的旧链集合 R，选下一最低 block r，令

    score(r)=sum_{s in R\{r}} (M[r][s]-M[s][r]).

全部 scores 之和为 0，所以最大 score>=0。固定这个 r 后，其与其余 chains 的
贡献从半期望改为 M[r][s]，条件期望增加 score(r)/2。重复直到结束，最终实际
费用不低于初始 V/2。该构造不必是 finite optimum。

## 4. 支付首趟：两 pass 全原始输入的同源结论

对任何给定 y in Fix(h)，沿每条旧 h-chain 把 y 的 keys 反序，得到原始输入 x。
实际 h-pass 恢复 y，且该 pass 的 moves 与 key comparisons 都恰为 U_h(N)。
所以在所有原始输入上，完整 (h,q) 的 moves 最大值精确为

    max_x W_(h,q)(x)=U_h(N)+Phi(N;h,q).                (GP3)

这是 §271 first-pass fiber/max 独立性的直接特例；不是任意长历史均可免费重置。
(GP1) 加 U_h 给同一原始输入的两 pass 上下界。

对单 q-pass 的实际 key comparisons，有 W_q<=C_q<=W_q+(N-q)_+。
因此最大 comparisons 也被相同主项与至多线性扫描修正夹住。完整两 pass 的
比较数上界再加 (N-h)_++(N-q)_+，下界来自上述同源实际 source。

## 5. 精确边界与固定 gaps 的二次主项

对所有 N,t（t>N 也成立），令 r_t=N mod t，有

    U_t(N)=N^2/(2t)-N/2+R_t(N),
    R_t(N)=r_t(t-r_t)/(2t), 0<=R_t<=t/8.              (GP4)

从而 (GP1) 的权威有限表达可写为

    A+delta <= Phi <= A+delta+B/2,
    A=(h-g)N^2/(4hq), delta=(R_q-R_l)/2,
    -l/16<=delta<=q/16.                              (GP5)

下界若需要整数化，仍取 ceil(V/2)。对固定 h,q，delta 有界而 B=O_{h,q}(N)，故

    Phi(N;h,q)=(h-g)N^2/(4hq)+O_{h,q}(N),
    max_x W_(h,q)(x)
       =[1/(2h)+(h-g)/(4hq)]N^2+O_{h,q}(N).           (GP6)

单 pass 与两 pass 的最大 key comparisons 各有相同二次主项。
k=1（h divides q）时 V=B=0，新 pass moves 恒为 0，式子覆盖。
q=1 时 l=h，(GP2) 就是旧 §138 的普通 h-list round-robin exact ceiling。

当 h,q 随 N 增长，O_{h,q}(N) 不是 uniform 低阶量；B/2 可能与主项同阶甚至更大。
此时必须使用 (GP1)/(GP5)，不能借固定 gaps 渐近去证明最佳 schedule。
旧链 block 下界与 lcm-relaxation 上界也不能替代多趟共同 rank path。

## 6. 独立验证与下一接口

verify_root_arbitrary_gap_pair_sandwich.py 不导入冻结 verifiers：实际 insertion kernel、
旧链 rank-prefix DP、显式条件期望 source 与第一趟逆链 source 独立实现。
已通过 6200 个全部有限参数公式核、2869 个明确 source、180 个较大随机 source、
1518 个 exact DP 最大值（1466319 states），及固定 gaps 的大整数主项恒等核。
这些 finite 核检验接口；一般定理由上述 pair 计数与实际期望论证建立。

最终 gate 仍是共同历史预算：§316 已表明整个 suffix 的 rank occupation 不能只
保留整链 block 端点。此节可作为 retained single anchor 的安全 ceiling，但多个
retained gaps 及 whole-word risk 必须继续保留同一输入的交错与已支付 prefix 费用。
