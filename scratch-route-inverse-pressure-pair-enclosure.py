"""Repeated REAL numeric pair in fixed-role Gray block and enclosing interval.
No universal event-injection theorem is asserted.
"""
import json,math

def gray(n):
 if n==1:return[0]
 a=gray(n//2);return[2*x for x in a]+[2*x+1 for x in a[::-1]]
def run(p):
 n=len(p);m=n//2;x=p[:];E=[]
 for t,d in enumerate(gray(n)):
  for i in range(m):
   j=i+d-(m-1)
   if not 0<=j<m:continue
   j+=m
   if x[i]>x[j]:
    E.append(dict(t=t,d=d,i=i,j=j,A=x[i],B=x[j]));x[i],x[j]=x[j],x[i]
 bypair={}
 for t,e in enumerate(E):bypair.setdefault((e['A'],e['B']),[]).append(t)
 repeats=[]
 for pair,ts in bypair.items():
  for a,b in zip(ts,ts[1:]):
   u,v=E[a],E[b];laterL=u['i'];laterR=v['j'];outsideR=u['j'];outsideL=v['i']
   # To route A from previous R to new L it must cross a larger C;
   # to route B from previous L to new R it must cross a smaller D.
   high=[e for e in E[a+1:b]if e['B']==pair[0]]
   low=[e for e in E[a+1:b]if e['A']==pair[1]]
   assert high and low
   C=min(e['A']for e in high);D=max(e['B']for e in low)
   assert D<pair[1]<pair[0]<C
   repeats.append(dict(pair=pair,t0=u['t'],t1=v['t'],enclosing=(D,C),minimal_expansion=(C-D)/(pair[0]-pair[1]),events_between=b-a))
 return dict(n=n,total=len(E),unique_pairs=len(bypair),repeated_steps=len(repeats),max_pair_multiplicity=max(map(len,bypair.values())),min_expansion=min((r['minimal_expansion']for r in repeats),default=None),repeats=repeats)
rows=[]
for line in open('scratch-route-inverse-pressure-biclique-climb.txt'):
 p=json.loads(line.split('source=')[1]);row=run(p);print({k:v for k,v in row.items()if k!='repeats'},flush=True);rows.append(row)
open('scratch-route-inverse-pressure-pair-enclosure.json','w').write(json.dumps(rows,indent=2))
