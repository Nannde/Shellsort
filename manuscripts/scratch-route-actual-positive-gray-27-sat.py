exec(open('scratch-route-actual-positive-gray-unit-mixed-probe.py').read().split('rng=Random')[0])
import z3
m=8;es=gates(m);a=[z3.Int('a%d'%i) for i in range(2*m)]
s=z3.Solver();s.set(timeout=30000);s.add(z3.Distinct(a));s.add(*[z3.And(x>=0,x<2*m) for x in a]);cur=a[:];bits=[]
for t,(i,j) in enumerate(es):
 p=z3.Bool('b%d'%t);s.add(p==(cur[i]>cur[j]));v=z3.Int('l%d'%t);w=z3.Int('r%d'%t)
 s.add(v==z3.If(p,cur[j],cur[i]),w==z3.If(p,cur[i],cur[j]));cur[i]=v;cur[j]=w;bits.append(z3.If(p,1,0))
s.add(z3.Sum(bits)>=27);r=s.check();print(r,flush=True)
if r==z3.sat:
 md=s.model();src=[md[x].as_long() for x in a];print(src,run(src,es))
