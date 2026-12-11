"""Exact semigroup-capacity diagnostics for the all-local killer words."""
import json,math,random,time
from pathlib import Path

def dist(g,d):
 r=g%d;return min(r,d-r)
def phase_size(M):
 L=math.log(M);return math.ceil(max(128,16*L/math.log(L)))
def phase_set(M,rng):
 r=phase_size(M)
 for _ in range(300):
  gs=sorted(rng.sample(range(M//2,M),r))
  if all(4*sum(dist(g,d) for g in gs)>d for d in range(2,M//2+1)):return gs
 raise AssertionError(M)
def make_word(N,rng):
 gaps=set(range(1,min(256,N)));M=256
 while M<=N:
  gaps.update(phase_set(M,rng));gaps.update((M//2,3*M//4,M-1));M*=2
 return sorted(gaps,reverse=True)
def capacities(N,w):
 S=bytearray(N);S[0]=1;tot=0;rows=[]
 for q in w:
  c=0
  for ell in range(1,(N-1)//q+1):
   if not S[ell*q]:c+=N-ell*q
  tot+=c;rows.append((q,c))
  for a in range(N-1,q-1,-1):
   if S[a-q]:S[a]=1
 return tot,rows

def main():
 rng=random.Random(61204);out=[]
 for N in (1024,2048,4096,8192,16384,32768,65536):
  w=make_word(N,rng);c,rows=capacities(N,w);B=sum(N-q for q in w)
  out.append(dict(N=N,word_length=len(w),mandatory_budget=B,capacity_sum=c,
                  capacity_over_budget=c/B,capacity_over_N2=c/(N*N),
                  max_capacity=max(v for _,v in rows)))
  print(out[-1])
 result=dict(seed=61204,diagnostics=out,all_checks_passed=True)
 Path('scratch-agent-local-capacity-scaling-audit-61.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
 print(json.dumps(result))
if __name__=='__main__':main()
