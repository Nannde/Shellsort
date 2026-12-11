"""One common-N odd-base/depth original law under the SAME actual outer words."""
from importlib.util import spec_from_file_location,module_from_spec
from pathlib import Path
from collections import Counter
import json
from scratch_root_oct27_recursive_seed_sorter import program
s=spec_from_file_location('odd','scratch-agent-oct27-joint-geometry-odd-base-orbits.py');odd=module_from_spec(s);s.loader.exec_module(odd)

def issmooth(g,a):
 while g%2==0:g//=2
 while g%a==0:g//=a
 return g==1

def source(n,a,k):
 q=1<<k;ws=[2**j*a**(k-j) for j in range(k)];v=odd.raw_from_coeff(k,sum(ws),[-x for x in ws]);raw=[v[i%q]+q*(i//q) for i in range(n)]
 rank={x:i for i,x in enumerate(sorted(raw))};return [rank[x] for x in raw]

def run(x,word,abase):
 arr=x[:];W=C=S=rebate=roughW=0
 for g in word:
  if g>=len(arr):continue
  rough=not issmooth(g,abase)
  for root in range(g,len(arr)):
   j=root
   while j>=g:
    C+=1
    if arr[j-g]<arr[j]:break
    if rough:rebate+=arr[j-g]-arr[j]-1;roughW+=1
    arr[j-g],arr[j]=arr[j],arr[j-g];W+=1;j-=g
  S+=len(arr)-g
 assert arr==list(range(len(arr)))
 return dict(W=W,C=C,scans=S,rough_rank_excess=rebate,rough_moves=roughW)

def main():
 n=65536;ell=16;rows=[]
 smooth=sorted({2**j*3**k for j in range(ell) for k in range(ell) if 2**j*3**k<n},reverse=True)
 repair=[27,18,12,8,4,10,2,13,1]
 words={'Pratt3':smooth,'recursive_compiled':[g for g,kind,level,H in program(ell,True)],'fixed_depth3_repair':repair}
 for a,k in ((3,1),(3,2),(3,3),(5,1),(5,2),(7,1),(7,2),(9,1),(9,2),(11,1),(11,2)):
  x=source(n,a,k);lower=n*(4*k+(a-1)*k*(k+1))//16
  for label,word in words.items():
   got=run(x,word,a);baseline=run(x,[g for g in word if issmooth(g,a)],a)
   assert baseline['W']>=lower
   saving=baseline['W']-got['W'];assert saving<=2*got['rough_rank_excess']
   assert got['W']+2*got['rough_rank_excess']>=lower
   rows.append(dict(n=n,a=a,k=k,word=label,proved_baseline=lower,**got,deleted_smooth_baseline=baseline['W'],actual_total_saving=saving))
 totals={}
 for label in words:
  rr=[row for row in rows if row['word']==label];totals[label]={k:sum(r[k] for r in rr) for k in ('W','C','scans','proved_baseline','deleted_smooth_baseline','actual_total_saving','rough_rank_excess','rough_moves')}
 Path('scratch-agent-oct27-joint-geometry-odd-law-actual-words-audit.json').write_text(json.dumps(dict(n=n,law='Uniform over the fixed eleven listed (a,k) original inputs; same outer word for every sample.',rows=rows,totals=totals),indent=2),encoding='utf-8')
 print(json.dumps(totals))
if __name__=='__main__':main()
