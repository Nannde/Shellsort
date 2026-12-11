# A fully priced hybrid bridge word and its present limitation

Date: 2026-10-27. This instantiates the global agent's OP construction;
the global agent had already tested this exact cap policy in memory.
No priority is claimed for the policy or its finite values. This note
records the valid positive word so its costs cannot be mixed incorrectly.

Use OP's B=2^t, p=B-3, ell=B+3, J=ceil(log_p H),
a=ceil(log_3 ell), true initial lifts 2^v(H+1), coefficient roots
c_j=(-p)^(-j), and envelope A_v=2^v2^ceil((h-v)/t). At each j,v descending,
first compute the cheap 3-parent minimal lift using the actual previously
completed old/current lifts:

    q3=max(1,ceil((q_next-k2)/2),
              ceil((q_old+q_far-k3)/3)),
    k3=(3r-r_old-r_far)/H.

If q3<=A_v, execute the ONE actual matching pass H q3+r. Otherwise use
OP's odd-parent lift qell and its FULL a-pass ternary matching kernel.
The old/current lifts in later formulas are the actual chosen endpoints.
Every choice is arithmetic and fixed before the original input is read.

The OP induction remains valid for each odd-parent fallback because all
already completed lifts stay below their A bounds. Cheap nodes satisfy
this bound by the explicit cap test. Thus the whole actual hybrid has
exactly the same proved positive root digit cover and uniform conductor
as OP. There is no free first table. If K is the number of fallback
nodes, its full all-input certificate is

    actual passes <= hJ+(a-1)K,
    TOTAL <=3n[hJ+(a-1)K],
    scans <=n[hJ+(a-1)K].

This is a concrete construction with a uniform output certificate,
not a claim that K is small. The independent scalar driver checks all
integer parent congruences and the A bound. It reproduces the global
agent's earlier diagnostic: for h=32,64,128,256,512,1024 and
t=floor(log_2 h), K/(hJ) is approximately
.576,.736,.822,.870,.901,.919. It therefore supplies no evidence of a
logarithmic saving and is not pursued by simply extending the table.

The greedily chosen cheap lift can approach the cap while OP's fallback
would have acquired a smaller lift. It can make later parents more
expensive. A successful sparse-bridge policy would need a shared
time-dependent potential or a root representation beyond this local cap;
the displayed arithmetic counts alone prove neither success nor an
impossibility theorem for such a policy. All helper passes remain part
of the fee. Root is separately developing shifted/nonmultiple parents;
global is studying the joint ordinary fee of the whole direct endpoint
word. Those changes are not ruled out by this policy's diagnostic.
