
from itertools import combinations,product
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix

def allocations(n,sizes):
 def rec(rem,k,out):
  if k==len(sizes)-1:yield out+[tuple(rem)];return
  for aa in combinations(rem,sizes[k]):yield from rec(tuple(v for v in rem if v not in aa),k+1,out+[aa])
 yield from rec(tuple(range(n)),0,[])
def solve(n,h,qs,height_transport=False,reward_weight=1,footrule_weight=2,speed=False):
 ch=[tuple(range(r,n,h)) for r in range(h)];S={0}
 for d in range(1,n):
  if any(d-q in S for q in qs):S.add(d)
 arcs=[(i,j) for i in range(n) for j in range(i+1,n) if j-i in S]
 postS=S.copy()
 for d in range(1,n):
  if d-h in postS:postS.add(d)
 postarc=[(i,j) for i in range(n) for j in range(i+1,n) if j-i in postS];os=[]
 for c in ch:
  aa=c[::2];bb=c[1::2];lst=[]
  for ap in combinations(range(len(c)),len(aa)):
   sa=set(ap);a=iter(aa);b=iter(bb);o=tuple(next(a) if j in sa else next(b) for j in range(len(c)))
   if any(o.index(u)>o.index(v) for u,v in arcs if u in c and v in c):continue
   r=sum(o.index(u)>o.index(v) for i,u in enumerate(c) for v in c[i+1:]);lst.append((o,r))
  os.append(lst)
 combos=[]
 for choices in product(*[range(len(o)) for o in os]):
  edges=arcs+[(a,b) for c,s in enumerate(choices) for j,a in enumerate(os[c][s][0]) for b in os[c][s][0][j+1:]]
  indeg=[0]*n;adj=[[] for _ in range(n)]
  for a,b in set(edges):indeg[b]+=1;adj[a].append(b)
  stack=[i for i in range(n) if not indeg[i]];cnt=0
  while stack:
   a=stack.pop();cnt+=1
   for b in adj[a]:
    indeg[b]-=1
    if not indeg[b]:stack.append(b)
  if cnt==n:combos.append(choices)
 es=[]
 for t in range(1,n):
  for choices in combos:
   for cuts in product(*[range(len(c)+1) for c in ch]):
    if sum(cuts)!=t:continue
    lo=frozenset(v for c,(s,k) in enumerate(zip(choices,cuts)) for v in os[c][s][0][:k])
    if any(v in lo and a not in lo for a,v in arcs):continue
    ph=frozenset(v for c,k in zip(ch,cuts) for v in c[:k])
    if any(v in ph and a not in ph for a,v in postarc):continue
    es.append((t,choices,cuts,lo,ph,len(ph^set(range(t)))))
 N=len(es);off=[];nn=N
 for o in os:off.append(nn);nn+=len(o)
 trans=[]
 if height_transport:
  states={t:sorted(set(e[2] for e in es if e[0]==t)) for t in range(1,n)}
  for t in range(1,n-1):
   for aa in states[t]:
    for bb in states[t+1]:
     if all(a<=b for a,b in zip(aa,bb)):trans.append((t,aa,bb))
 nn+=len(trans)
 obj=[-footrule_weight*e[-1] for e in es]+[-reward_weight*r for o in os for _,r in o]+[0]*len(trans);A=[];rhs=[]
 for c in range(h):
  row=[0]*nn
  for j in range(off[c],off[c]+len(os[c])):row[j]=1
  A.append(row);rhs.append(1)
 for t in range(1,n):
  for c in range(h):
   for s in range(len(os[c])):
    row=[int(e[0]==t and e[1][c]==s) for e in es]+[0]*(nn-N);row[off[c]+s]=-1;A.append(row);rhs.append(0)
 if height_transport:
  start=N+sum(map(len,os))
  for t in range(1,n-1):
   for side in [0,1]:
    for state in states[t+side]:
     row=[-int(e[0]==t+side and e[2]==state) for e in es]+[0]*(nn-N)
     for j,(tt,aa,bb) in enumerate(trans):row[start+j]=int(tt==t and (aa if side==0 else bb)==state)
     A.append(row);rhs.append(0)
 B=[]
 for t in range(1,n-1):
  for v in range(n):
   for slot in [3,4]:B.append([(int(e[0]==t)-int(e[0]==t+1))*int(v in e[slot]) for e in es]+[0]*(nn-N))
 if speed:
  for t in range(1,n-1):
   for c in range(h):
    for a in range(2,len(ch[c])+1):
     B.append([int(e[0]==t+1 and e[2][c]>=a)-int(e[0]==t and e[2][c]>=a-1) for e in es]+[0]*(nn-N))
 res=linprog(obj,A_ub=csr_matrix(B),b_ub=np.zeros(len(B)),A_eq=csr_matrix(A),b_eq=np.array(rhs),bounds=(0,None),method='highs')
 al=[]
 for rs in allocations(n,list(map(len,ch))):
  y=[0]*n
  for c,aa in zip(ch,rs):
   for i,v in zip(c,aa):y[i]=v
  al.append((rs,sum(abs(v-i) for i,v in enumerate(y))))
 true=0;best_input=None;best_reward=None;best_F=None;actual_count=0
 for choices in combos:
  rew=sum(os[c][s][1] for c,s in enumerate(choices))
  for rs,F in al:
   x=[0]*n
   for c,s in enumerate(choices):
    for tok,v in zip(os[c][s][0],rs[c]):x[tok]=v
   if any(x[a]>x[b] for a,b in arcs):continue
   actual_count+=1
   if reward_weight*rew+footrule_weight*F>true:true=reward_weight*rew+footrule_weight*F;best_input=x[:];best_reward=rew;best_F=F
 print('D',n,'h',h,'Q',qs,'weights',(reward_weight,footrule_weight),'height_transport',height_transport,'speed',speed,'entries',N,'LP',-res.fun,'true',true,flush=True)
 if height_transport or speed:
  eq=[-Fraction(float(v)).limit_denominator(100000) for v in res.eqlin.marginals]
  ub=[-Fraction(float(v)).limit_denominator(100000) for v in res.ineqlin.marginals]
  assert all(v>=0 for v in ub)
  lhs=[Fraction(0)]*nn
  for coeff,row in list(zip(eq,A))+list(zip(ub,B)):
   if coeff:
    for j,v in enumerate(row):
     if v:lhs[j]+=coeff*int(v)
  assert all(lhs[j]>=Fraction(int(-v)) for j,v in enumerate(obj)),('invalid rationalized dual',min(lhs[j]+Fraction(int(v)) for j,v in enumerate(obj)))
  bound=sum(v*int(b) for v,b in zip(eq,rhs));assert bound==Fraction(true)
  print('Exact rational dual bound',bound,'nonzeros equality',sum(bool(v) for v in eq),'inequality',sum(bool(v) for v in ub),flush=True)
  import json
  cert={'height_transport':height_transport,'speed':speed,'D':n,'h':h,'prefix':sorted(qs,reverse=True),'reward_weight':reward_weight,'footrule_weight':footrule_weight,'bound':str(bound),'variables':nn,'entries':N,'constraint_counts':[len(A),len(B)],'equations':[{'index':i,'multiplier':str(v),'rhs':rhs[i],'row':[[j,int(x)] for j,x in enumerate(A[i]) if x]} for i,v in enumerate(eq) if v],'inequalities':[{'index':i,'multiplier':str(v),'rhs':0,'row':[[j,int(x)] for j,x in enumerate(B[i]) if x]} for i,v in enumerate(ub) if v],'objective':[int(-v) for v in obj],'rows':[{'t':e[0],'orders':list(e[1]),'cuts':list(e[2]),'low':sorted(e[3]),'physical':sorted(e[4]),'hamming':e[5]} for e in es],'local_orders':[[{'tokens':list(o),'reward':r} for o,r in seq] for seq in os],'transitions':[[t,list(a),list(b)] for t,a,b in trans]}
  Path(('scratch-agent-speed-dual-' if speed and not height_transport else 'scratch-agent-height-transport-dual-')+str(reward_weight)+'-'+str(footrule_weight)+'-61.json').write_text(json.dumps(cert,separators=(',',':')),encoding='utf-8')
 if -res.fun>true+1e-7:
  print('localorders',os,'truewitness',best_input,best_reward,best_F,'assignments',actual_count,flush=True)
  import json
  rows=[]
  for e,v in zip(es,res.x):
   if v>1e-8:
    rat=Fraction(float(v)).limit_denominator(10000)
    rows.append({'t':e[0],'orders':list(e[1]),'cuts':list(e[2]),'low':sorted(e[3]),'physical':sorted(e[4]),'hamming':e[5],'numerator':rat.numerator,'denominator':rat.denominator})
  data={'height_transport':height_transport,'transport':[[tt,list(aa),list(bb),Fraction(float(res.x[N+sum(map(len,os))+j])).limit_denominator(10000).numerator,Fraction(float(res.x[N+sum(map(len,os))+j])).limit_denominator(10000).denominator] for j,(tt,aa,bb) in enumerate(trans) if res.x[N+sum(map(len,os))+j]>1e-8],'D':n,'h':h,'prefix':sorted(qs,reverse=True),'chains':[list(c) for c in ch],'local_orders':[[{'tokens':list(o),'reward':r} for o,r in lst] for lst in os],'rows':rows,'true_max':true,'true_witness':best_input,'true_reward':best_reward,'true_footrule':best_F,'actual_count':actual_count}
  Path('scratch-agent-height-transport-gap-D10-61.json' if height_transport else 'scratch-agent-combined-nesting-gap-D10-61.json').write_text(json.dumps(data,indent=2),encoding='utf-8')
  for e,v in zip(es,res.x):
   if v>1e-8:print(e,Fraction(float(v)).limit_denominator(10000),flush=True)
  return True
 return False
if __name__=='__main__':
 for n in range(7,11):
  extras=list(range(7,n))
  for mask in range(1<<len(extras)):
   qs=[6]+[x for j,x in enumerate(extras) if mask>>j&1]
   if solve(n,3,qs):raise SystemExit
