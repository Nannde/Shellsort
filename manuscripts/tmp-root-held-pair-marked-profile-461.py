"""UNREGISTERED independent392 exact marked coupling; safe pure import."""
from scratch_root_coupled_greedy_matching_rank_credit import expected_rank_credit
from fractions import Fraction as F
from pathlib import Path
import json
H=16
x=(30,28,26,22,20,2,18,16,14,12,10,23,8,6,3,0,
   31,29,27,24,21,4,19,17,15,13,11,25,9,7,5,1)
low=0;rows=[]
for rank in range(2*H):
 z=x.index(rank);r=expected_rank_credit(H,low,z,max_states=200000,timeout_seconds=30)
 assert r['status']=='exact',r
 rows.append(r);low|=1<<z
 print(json.dumps(dict(rank=rank,fee=r['expectedLargerRankCredit'],states=r['memoStates'])),flush=True)
v=sum((F(r['expectedLargerRankCredit'])for r in rows),F(0))
assert v==F(36855022849,2286144000)>H
Path('tmp-root-held-pair-marked-profile-461-output.json').write_text(json.dumps(dict(H=H,input=x,rows=rows,mean=str(v)),indent=2),encoding='utf-8')
print('exact whole mean',v,'minus H',v-H,flush=True)
