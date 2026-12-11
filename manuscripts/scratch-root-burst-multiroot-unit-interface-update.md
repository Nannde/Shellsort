# §334 的候选接续：多根来源与全输入 unit-tail 接口

2026-10-11。本轮 authoritative proof 登记至 §334；candidate 仍为原 seed
的集中 burst word。没有 candidate 任意输入复杂度上界，也没有将其排除。

## 多根来源检验

`scratch-root-burst-multiroot-source-probe.py/json` 使用 prefix distance
potential 的 translated minimum envelope：

    F_a=min_b [dist(a,b)+c_b]。

每个 component 满足实际全部旧 gap 的 integer difference constraints，
min 仍满足这些 constraints；因此选多个 roots 和 offsets 不会破坏 full
prefix sortedness。Source v=dF−ΣF 仍是 normalized affine bijection。
source 从头初始化一次，actual gap word 的每个 pass 都执行，前缀 no-op
和 final v0、finite common margin 均核，没有中途重设 envelope。

H64,d512,target2^15−1；H128,d512/2048,target2^80−1；H256,d512,target2^169−1。
每组2/4/8/16 roots 各2个选择，共32个同源 complete periodic trajectories。

| H | d | 测试集合内最大 full periodic moves/scans | 对应 roots |
|---:|---:|---:|---:|
| 64 | 512 | 0.3897800 | 2 |
| 128 | 512 | 0.7807481 | 4 |
| 256 | 512 | 0.7925030 | 2 |
| 128 | 2048 | 0.8447035 | 2 |

这扩大了 single root/source classes，但不覆盖全部 integer cone，更不
覆盖所有 finite permutations。Periodic density 只有在当前 margin 下
可给 conservative finite lower，不能以这些 ratios 声称全 finite upper。

## 无权 unit-tail 接口的实际用途与缺口

§334 不再按 rank-span 积分计移动，而用 twolevel tail 的 actual pair
count。每个 fixed L 的 tail Δ非负，post从两 actual chain heights 的
hinge 重建；跨一个 proper rank node 的 unit count需要 signed fourcorners。

这个结构能保所有 rank endpoints 同源，而且每 physical L 只由首次
dividing gap 激活。然而 fixed-L 单位逆序可以从其它 L 路由进来，再
将一个长 rank interval 分成很多 unit fragments。Explicit family 有
所有 tail coordinates≤1，却使I_L1从1变Theta(N)；因此单-coordinate
容量或 separate worst-source 拼接都不是预算证明。

下一候选 upper obligation 应在 original labels 的 actual orbit 上，
同时处理 rank-node 的 external negative corners 和 lag/time activation。
若下一工作只得到单层 worst height、one threshold max 或单来源 collapse，
不能把它注册为 all-input joint budget。Current goal仍是完整最坏情况 optimum。

## 一个边界完全相容的 finite/periodic oracle（未编号）

`scratch-root-finite-window-affine-coupling-lab.md`：任意 N-key permutation
pi 的 periodN ordered rank-block tiling X_(a+kN)=pi_a+kN，cross-block
rank intervals已排序，所有 actual gap inversions仅在同 block。
所以 full periodic output与 finite complete output逐趟exact一致，per-period
W也是exact finiteW，无 boundary error。7,012 literal actual passes及100
same-original histories核过。

这说明 growing-period affine framework 本身可以表示所有 finite inputs，
但 small-period 的已证 classupper 和实验不会自动覆盖 period=N。对本轮
distance/tent raw keys（可能越过自己 period rankinterval）仍需旧 boundary
margin，不能用这个特殊 coupling 把其lower偷换为whole finiteupper。
