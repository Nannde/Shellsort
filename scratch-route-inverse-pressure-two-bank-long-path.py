"""True two-bank wholeword entry realizing isolated Gray sensitivity paths.
No fresh firstband background is inserted at a checkpoint: the constructed
initial input ALREADY holds the entire real prefix before the primary bank.
"""
import importlib.util,json,random,math,sys

def load(n,p):
 s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
T=load('T','scratch-route-global-positive-two-bank.py');G=load('G','scratch-route-transport-fee-continuation-gray-walk.py');L=load('L','scratch-route-inverse-pressure-checkpoint-hook-lp.py')
def realize(q,events):
 R=q+1;n=q//4;offset=q//4;lo=R+2*offset;C=T.build(q,R);phase=C['phases'][-1];prefix=C['word'][:phase['middle']];primary=C['word'][phase['middle']:phase['end']]
 w=[r*R for r in range(q)]
 for g in prefix:w=[min(w[r],g+w[(r-g)%q])for r in range(q)]
 S={0};U=set()
 for t,color,role,dest in events:(U if role=='R'else S).add(dest)
 sources={2*s for s in S};sinks={lo+2*t for t in U}
 low=set(sinks);high=set(sources)
 for t in sinks:
  for g in primary:
   v=t-g
   if v not in sources:low.add(v)
 for s in sources:
  for g in primary:
   v=s+g
   if v not in sinks:high.add(v)
 low.update(-g for g in [q,R]+prefix)
 a=[-10*max(w)]*q
 for x in low:
  for r in range(q):a[r]=max(a[r],(x-w[(x-r)%q])//q+1)
 bad=[x for x in high if x<x%q+q*a[x%q]]
 if bad:return dict(q=q,status='true_entry_conflict',count=len(bad),example=bad[:4])
 assert a[0]==0
 v=min(a);a=tuple(x-v for x in a);p=0+q*(-v)
 assert all(a[(r+h)%q]<=a[r]+(r+h)//q for h in [q,R]+prefix for r in range(q))
 upper=list(a);upper[0]+=1
 assert all(upper[(r+h)%q]<=upper[r]+(r+h)//q for h in [q,R]+prefix for r in range(q))
 B=dict(word=C['word'],phases=tuple((s['d'],s['start'],end,0)for s in C['phases']for end in(s['middle'],s['end'])))
 f,ee,cp=L.field(a,0,B)
 expected=sum(role=='L'for t,color,role,dest in events)
 # Independently replay actual marker actions and compare their physical gaps.
 _,trace=L.P.fee(a,0,C['word']);expectedtrace=[(role,lo+2*color)for t,color,role,dest in events]
 assert trace==expectedtrace,(q,f,expected,trace,expectedtrace)
 assert f==expected
 return dict(q=q,status='genuine_same_wholeword_rankedge',fee=f,initial_hook=ee[0],residual=f-ee[0],normalized_residual=(f-ee[0])/math.log(q+1),counts=a,r=0,hook_checkpoints=ee,checkpoint_indices=cp,events=events,selected_sources=sorted(sources),selected_sinks=sorted(sinks))
def run(q,trials=100):
 n=q//4;order=T.reflected(n)[::-1];rng=random.Random(8149+q);best=None;feasible=0;conflicts=0
 for it in range(trials):
  events=G.greedy(order,rng,0 if it==0 else rng.random()*.7,cover=True,greedy_constraints=True)
  if not events:continue
  row=realize(q,events)
  if row['status']=='true_entry_conflict':conflicts+=1;continue
  feasible+=1
  if best is None or row['fee']>best['fee']:best=row
 print(dict(q=q,feasible=feasible,conflicts=conflicts,bestfee=best['fee']if best else None,hook=best['initial_hook']if best else None,residual=best['residual']if best else None),flush=True)
 return best or dict(q=q,status='no_feasible_path',conflicts=conflicts)
if __name__=='__main__':
 rows=[run(q,80)for q in map(int,sys.argv[1:]or['64','128','256','512','1024'])]
 open('scratch-route-inverse-pressure-two-bank-long-path.json','w').write(json.dumps(rows,indent=2))
