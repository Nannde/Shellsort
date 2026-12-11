
"""Standard-library exact verification of height-transport rational duals.
Reconstructs every nonzero dual constraint from the model, rather than trusting saved row coefficients.
"""
import json
from fractions import Fraction as F
from itertools import product,combinations,permutations
from pathlib import Path

def verify(path):
 D=json.loads(path.read_text(encoding='utf-8'));n=D['D'];h=D['h'];qs=D['prefix'];os=D['local_orders'];rows=D['rows'];N=len(rows)
 ch=[tuple(range(r,n,h)) for r in range(h)]
 S={0};Sp={0}
 for d in range(1,n):
  if any(d-q in S for q in qs):S.add(d)
  if any(d-q in Sp for q in qs+[h]):Sp.add(d)
 P=[(i,j) for i in range(n) for j in range(i+1,n) if j-i in S]
 post=[(i,j) for i in range(n) for j in range(i+1,n) if j-i in Sp]
 # Prove the stored local-order catalog is exhaustive, not merely valid.
 for c,chain in enumerate(ch):
  aa=chain[::2];bb=chain[1::2];catalog=[]
  for positions in combinations(range(len(chain)),len(aa)):
   chosen=set(positions);a=iter(aa);b=iter(bb);seq=[next(a) if j in chosen else next(b) for j in range(len(chain))]
   if any(seq.index(u)>seq.index(v) for u,v in P if u in chain and v in chain):continue
   reward=sum(seq.index(u)>seq.index(v) for j,u in enumerate(chain) for v in chain[j+1:])
   catalog.append({'tokens':seq,'reward':reward})
  assert catalog==os[c]
  # Independent permutation-set audit also rejects duplicated catalog rows.
  listed=[tuple(item['tokens']) for item in os[c]]
  assert len(listed)==len(set(listed)),('duplicate local order',c)
  allowed=set()
  for seq in permutations(chain):
   if [v for v in seq if v in aa]!=list(aa) or [v for v in seq if v in bb]!=list(bb):continue
   if any(seq.index(u)>seq.index(v) for u,v in P if u in chain and v in chain):continue
   allowed.add(seq)
  assert set(listed)==allowed,('incomplete local-order catalog',c)
  assert len(catalog)==len(allowed)
 combos=[]
 for choices in product(*[range(len(o)) for o in os]):
  edges=set(P)
  for c,s in enumerate(choices):
   seq=os[c][s]['tokens'];assert set(seq)==set(ch[c])
   assert [v for v in seq if v in ch[c][::2]]==list(ch[c][::2])
   assert [v for v in seq if v in ch[c][1::2]]==list(ch[c][1::2])
   assert os[c][s]['reward']==sum(seq.index(a)>seq.index(b) for j,a in enumerate(ch[c]) for b in ch[c][j+1:])
   edges.update((a,b) for j,a in enumerate(seq) for b in seq[j+1:])
  indeg=[0]*n;adj=[[] for _ in range(n)]
  for a,b in edges:indeg[b]+=1;adj[a].append(b)
  ready=[u for u in range(n) if not indeg[u]];cnt=0
  while ready:
   u=ready.pop();cnt+=1
   for v in adj[u]:
    indeg[v]-=1
    if not indeg[v]:ready.append(v)
  if cnt==n:combos.append(choices)
 actual_rows=[]
 for t in range(1,n):
  for choices in combos:
   for cuts in product(*[range(len(c)+1) for c in ch]):
    if sum(cuts)!=t:continue
    low=set(v for c,(s,k) in enumerate(zip(choices,cuts)) for v in os[c][s]['tokens'][:k]);phys=set(v for c,k in zip(ch,cuts) for v in c[:k])
    if any(v in low and u not in low for u,v in P):continue
    if any(v in phys and u not in phys for u,v in post):continue
    actual_rows.append({'t':t,'orders':list(choices),'cuts':list(cuts),'low':sorted(low),'physical':sorted(phys),'hamming':len(phys^set(range(t)))})
 assert actual_rows==rows
 states={t:sorted(set(tuple(e['cuts']) for e in rows if e['t']==t)) for t in range(1,n)}
 trans=[]
 for t in range(1,n-1) if D.get('height_transport',True) else []:
  for a in states[t]:
   for b in states[t+1]:
    if all(x<=y for x,y in zip(a,b)):trans.append([t,list(a),list(b)])
 assert trans==D['transitions']
 off=[];nn=N
 for o in os:off.append(nn);nn+=len(o)
 start=nn;nn+=len(trans);assert nn==D['variables']
 eq=[]
 def add(row,rhs=0):eq.append((row,rhs))
 for c in range(h):add({off[c]+i:1 for i in range(len(os[c]))},1)
 for t in range(1,n):
  for c in range(h):
   for s in range(len(os[c])):
    row={j:1 for j,e in enumerate(rows) if e['t']==t and e['orders'][c]==s};row[off[c]+s]=-1;add(row)
 for t in range(1,n-1) if D.get('height_transport',True) else []:
  for side in [0,1]:
   for state in states[t+side]:
    row={j:-1 for j,e in enumerate(rows) if e['t']==t+side and tuple(e['cuts'])==state}
    row.update({start+j:1 for j,(tt,a,b) in enumerate(trans) if tt==t and tuple(a if side==0 else b)==state});add(row)
 ub=[]
 for t in range(1,n-1):
  for v in range(n):
   for name in ['low','physical']:
    row={}
    for j,e in enumerate(rows):
     x=(int(e['t']==t)-int(e['t']==t+1))*int(v in e[name])
     if x:row[j]=x
    ub.append(row)
 if D.get('speed',False):
  for t in range(1,n-1):
   for c in range(h):
    for a in range(2,len(ch[c])+1):
     row={}
     for j,e in enumerate(rows):
      val=int(e['t']==t+1 and e['cuts'][c]>=a)-int(e['t']==t and e['cuts'][c]>=a-1)
      if val:row[j]=val
     ub.append(row)
 assert D['constraint_counts']==[len(eq),len(ub)]
 lhs=[F(0)]*nn;bound=F(0)
 for term in D['equations']:
  i=term['index'];row,rhs=eq[i];assert row==dict(term['row']) and rhs==term['rhs'];mult=F(term['multiplier'])
  bound+=mult*rhs
  for j,v in row.items():lhs[j]+=mult*v
 for term in D['inequalities']:
  i=term['index'];row=ub[i];assert row==dict(term['row']) and term['rhs']==0;mult=F(term['multiplier']);assert mult>=0
  for j,v in row.items():lhs[j]+=mult*v
 alpha=D['reward_weight'];beta=D['footrule_weight']
 obj=[beta*e['hamming'] for e in rows]+[alpha*o['reward'] for oo in os for o in oo]+[0]*len(trans)
 assert obj==D['objective'];assert all(a>=b for a,b in zip(lhs,obj));assert bound==F(D['bound'])
 print(path.name,': exact bound',bound,'verified;',N,'joint rows;',nn,'variables;',len(eq),'equalities;',len(ub),'nesting inequalities.')
if __name__=='__main__':
 for prefix in ['scratch-agent-height-transport-dual-','scratch-agent-speed-dual-']:
  for weights in (['1-1','1-2'] if 'height-transport' in prefix else ['0-1','1-1','1-2']):verify(Path(__file__).with_name(prefix+weights+'-61.json'))
