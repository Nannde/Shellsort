exec(open('scratch_root_symbolic_cubic_bridge.py',encoding='utf-8').read().split("print('generic='")[0])
t,B=s.symbols('t B')
for name,sub in [
 ('lower',{k:a+B+d+2,b:B+1,m:a,c:a*t}),
 ('upper',{k:a+B+d+2,b:B+1,m:a+B+1,c:a+B+1+(d+1)*t})]:
 E=s.factor(Q.subs(sub,simultaneous=True));P=s.Poly(E,t)
 C0=P.nth(0);C1=P.nth(1);C2=P.nth(2)
 print(name)
 for tag,p in [('B0',C0),('B1',C0+C1/2),('B2',C0+C1+C2)]:
  p=s.factor(p);poly=s.Poly(p,a,B,d);neg=[(powers,coef) for powers,coef in poly.terms() if coef<0]
  print(tag,'terms',len(poly.terms()),'negative',neg,'factor',p)
