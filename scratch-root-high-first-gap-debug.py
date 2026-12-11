def fold(e,q):
 r=(q-1)//2;d=(e+r)//q
 return ((-1 if d&1 else 1)*(e-q*d),abs(d))
for m in range(2,151):
 for q in range(max(3,((m+1)//2)|1),m+1,2):
  r=(q-1)//2
  pre={}
  for e in range(1,m+1):
   v,_=fold(e,q);pre.setdefault(v,[]).append(e)
  for v in range(1,r+1):
   if not(v in pre and q-v in pre):
    print('bad',m,q,r,v,pre.get(v),pre.get(q-v),fold(v,q),fold(q-v,q));raise SystemExit
print('ok')

