"""Exhaustive finite 4-sorted nondivisor merger scan."""
from pathlib import Path
from itertools import permutations
import hashlib,json
ROOT=Path(__file__).resolve().parent
STABLE=['scratch-agent-two-sorted-merge-reduction-61.md','scratch-agent-two-sorted-merge-reduction-audit-61.json','scratch-root-two-sorted-fold-action.md','scratch-root-two-sorted-fold-action-audit.json']
def hs(xs):return {p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in xs}
def inputs(n):
 return [x for x in permutations(range(n)) if all(x[i]<x[i+4] for i in range(n-4))]
def pas(x,q):
 y=list(x);w=c=0
 for i in range(q,len(y)):
  key=y[i];j=i
  while j>=q:
   c+=1
   if y[j-q]<=key:break
   y[j]=y[j-q];j-=q;w+=1
  y[j]=key
 return tuple(y),w,c
def words(n):
 gaps=[q for q in range(1,n) if q%4]
 gaps.remove(1)
 for k in range(len(gaps)+1):
  for p in permutations(gaps,k):yield p+(1,)
def scan(n):
 xs=inputs(n);bestw=10**9;bestc=10**9;bw=bc=None;count=0
 for word in words(n):
  mw=mc=0
  for x in xs:
   y=x;w=c=0
   for q in word:y,a,b=pas(y,q);w+=a;c+=b
   assert y==tuple(range(n)),(n,word,x,y)
   mw=max(mw,w);mc=max(mc,c)
  if mw<bestw:bestw,bw=mw,word
  if mc<bestc:bestc,bc=mc,word
  count+=1
 return dict(N=n,inputs=len(xs),words=count,beta_moves=bestw,best_move_word=bw,beta_comparisons=bestc,best_comparison_word=bc)
def main():
 before=hs(STABLE);rows=[scan(n) for n in range(4,10)];assert before==hs(STABLE)
 out=dict(scope='Finite exhaustive 4-sorted scan; no asymptotic extrapolation.',rows=rows,barrier_N8_moves=13,nondivisor_N8_moves=10,all_frozen_dependencies_unchanged=True,new_note_sha256=hashlib.sha256((ROOT/'scratch-agent-four-sorted-nondivisor-merge-61.md').read_bytes()).hexdigest(),new_verifier_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),frozen_dependencies_sha256=before)
 (ROOT/'scratch-agent-four-sorted-nondivisor-audit-61.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k!='frozen_dependencies_sha256'},indent=2))
if __name__=='__main__':main()
