"""Reproducible adversarial calibration, not an asymptotic certificate."""
import json
import subprocess
from pathlib import Path
from scratch_root_oct26_smooth_biased_priority import word
from scratch_root_oct24_boolean_word_search import literal

root=Path(__file__).resolve().parent
cases=[(n,u,v) for n in (32,64,128,256,512,1024)
       for u,v in ((0,1),(1,2),(2,3),(3,4),(7,8))]
out=root/'scratch-root-oct26-priority-scale-search.jsonl'
with out.open('w',encoding='utf-8') as f:
 for ci,(n,u,v) in enumerate(cases):
  assert n>0 and n&(n-1)==0
  w=word(n,u,v);iterations=1500 if n<=256 else 500
  seed=26102600+ci
  data=' '.join(map(str,(n,len(w),iterations,seed,*w)))+'\n'
  r=subprocess.run([str(root/'scratch_root_oct26_priority_adversary.exe')],
                   input=data,text=True,capture_output=True,check=True)
  result=json.loads(r.stdout)
  y,actual,c,b=literal(result['witness'],w)
  assert sorted(result['witness'])==list(range(n))
  assert y==list(range(n)) and actual==result['found_lower']
  result.update(gamma=[u,v],word=w,actual_comparisons=c,scans=b,
                status='LOWER_WITNESS_ONLY',literal_replay=True)
  f.write(json.dumps(result)+'\n');f.flush()
  print(json.dumps({k:result[k] for k in ('n','gamma','passes','found_lower','source_fees')}),flush=True)
