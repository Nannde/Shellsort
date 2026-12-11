"""UNREGISTERED independent ONE numeric array Bellman DAG, exact integers.
No rank ideals, marked bits or global input maximization in this checker.
"""
from math import factorial
from functools import lru_cache
from fractions import Fraction
from pathlib import Path
from time import monotonic
import json
rows=[]
for name in ('tmp-root-held-pair-rankpath-460-output.jsonl','tmp-root-held-pair-rankpath-460-H13-output.jsonl','tmp-root-held-pair-rankpath-460-H14-output.jsonl'):
 rows+=list(map(json.loads,Path(name).read_text().splitlines()))
for row in rows:
 H=row['H']
 if H<7:continue
 scale=factorial(H);calls=[0];start=monotonic()
 @lru_cache(None)
 def exact(x):
  calls[0]+=1
  if calls[0]>500000 or monotonic()-start>40:raise RuntimeError('UNKNOWN explicit actual orbit limit')
  total=count=0
  for d in range(H):
   a=list(x);w=0;g=H+d
   for i in range(g,2*H):
    key=a[i];j=i
    while j>=g and a[j-g]>key:a[j]=a[j-g];j-=g;w+=1
    a[j]=key
   if w:total+=scale*w+exact(tuple(a));count+=1
  assert not count or total%count==0
  return total//count if count else 0
 try:
  v=Fraction(exact(tuple(row['input'])),scale)
  assert v==Fraction(row['numerator'],row['denominator'])
  print(json.dumps(dict(H=H,status='independent_numeric_attainment',mean=str(v),states=calls[0],seconds=monotonic()-start)),flush=True)
 except RuntimeError as e:print(json.dumps(dict(H=H,status='UNKNOWN',reason=str(e),states=calls[0])),flush=True)
