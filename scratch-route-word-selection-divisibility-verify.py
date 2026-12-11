import importlib.util,itertools,random,json,time
from pathlib import Path
p=Path(__file__).with_name("scratch-route-word-selection-divisibility.py")
s=importlib.util.spec_from_file_location("normalizer",p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
out={"two_pass":0,"full_support":0,"random_words":0};start=time.time()
for n in range(2,9):
 for x in itertools.permutations(range(n)):
  for g in range(1,n):
   for h in range(2*g,n,g):
    a,c=m.run(x,(g,));b,d=m.run(x,(h,g));assert a==b
    assert d.W<=c.W and d.C<=c.C+n-h
    out["two_pass"]+=1
for n in range(2,7):
 for tail in itertools.permutations(range(2,n)):
  w=tail+(1,);v,tr=m.normalize(w)
  for x in itertools.permutations(range(n)):
   a,c=m.run(x,w);b,d=m.run(x,v);assert a==b
   assert d.W<=c.W and d.C<=c.C and d.B<=c.B
   out["full_support"]+=1
rng=random.Random(20261017)
for z in range(5000):
 n=rng.randrange(2,100);x=list(range(n));rng.shuffle(x)
 w=tuple(rng.randrange(1,n+5) for _ in range(rng.randrange(1,50)))
 v,tr=m.normalize(w);a,c=m.run(x,w);b,d=m.run(x,v);assert a==b
 assert d.W<=c.W and d.C<=c.C and d.B<=c.B
 out["random_words"]+=1
out["seconds"]=time.time()-start;out["status"]="PASS"
Path(__file__).with_name("scratch-route-word-selection-divisibility-audit.json").write_text(json.dumps(out,indent=2))
print(json.dumps(out))
