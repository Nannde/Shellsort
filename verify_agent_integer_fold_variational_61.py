"""Exact pure-3 and finite integer-fold audit."""
from pathlib import Path
from itertools import combinations
import hashlib,json
ROOT=Path(__file__).resolve().parent
STABLE=['scratch-root-two-sorted-fold-action.md','verify_root_two_sorted_fold_action.py','scratch-root-two-sorted-fold-action-audit.json','scratch-agent-two-sorted-merge-reduction-61.md','scratch-agent-two-sorted-merge-reduction-audit-61.json']
def hs(xs): return {p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in xs}
def edge(e,q):
 r=(q-1)//2;d=(e+r)//q
 return ((-1 if d%2 else 1)*(e-q*d),abs(d))
def fees(m,w):
 out=[]
 for e in range(1,m+1):
  z=e;a=0
  for q in w:z,t=edge(z,q);a+=t
  out.append(a)
 return out
def value(m,A):
 s=best=0
 for j,a in enumerate(A,1):s+=a;best=max(best,s+(m-j)*a)
 return best
def pure_word(m):
 w=[];q=1
 while q<2*m:w.append(q);q*=3
 return tuple(reversed(w))
def H(e):
 if e==0:return 0
 q=1
 while 3*q<=2*e:q*=3
 z=0
 while q:
  d=(e+q//2)//q;z+=abs(d);e=abs(e-q*d);q//=3
 return z
def words(m):
 odds=list(range(3,2*m,2));n=len(odds)
 for mask in range(1<<n):yield tuple(odds[i] for i in range(n) if mask>>i&1)[::-1]+(1,)
def pure_checks():
 rows=[]
 for m in range(1,81):
  A=fees(m,pure_word(m));assert all(A[e-1]==H(e) for e in range(1,m+1))
  for u in range(100):
   assert H(3*u)==H(u) and H(3*u+1)==H(u)+1 and H(3*u+2)==H(u+1)+1
  for e in range(m):assert abs(H(e+1)-H(e))==1
  rec=[];k=1
  while (3**(k-1)+1)//2<=m:
   j=(3**(k-1)+1)//2;D=k*j-sum(H(e) for e in range(1,j+1));rec.append((j,k*m-D));assert value(m,A)>=k*m-D;k+=1
  rows.append(dict(m=m,pure3=value(m,A),record_candidates=rec))
 return rows
def scans():
 rows=[];total=0;counter=None
 for m in range(1,13):
  best=10**9;bw=None;n=0
  for w in words(m):
   v=value(m,fees(m,w));n+=1
   if v<best:best,bw=v,w
   if m==5 and w==(5,1):counter=dict(fee_at_5=fees(m,w)[4],pure3_fee_at_5=H(5))
  rows.append(dict(m=m,words=n,best=best,best_word=bw,pure3=value(m,fees(m,pure_word(m)))));total+=n
 return rows,total,counter
def main():
 before=hs(STABLE);rows= pure_checks();scan,total,counter=scans()
 out=dict(scope='Conditional integer-fold variation; no universal move lower claim.',pure3_rows=rows,finite_scan=scan,total_scanned_words=total,pointwise_counterexample=counter)
 assert before==hs(STABLE);out['frozen_dependencies_sha256']=before;out['all_frozen_dependencies_unchanged']=True;out['new_note_sha256']=hashlib.sha256((ROOT/'scratch-agent-integer-fold-variational-61.md').read_bytes()).hexdigest();out['new_verifier_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest();(ROOT/'scratch-agent-integer-fold-variational-audit-61.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k!='frozen_dependencies_sha256'},indent=2))
if __name__=='__main__':main()
