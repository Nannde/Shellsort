exec(open('verify_qclose.py').read().split('for Q in')[0])
for Q in [8,16,32]:
 y,p=build(Q); q=Q-1; z,m=shell_pass(y,q);N=Q*Q
 Jlo,Jhi=N//2,3*N//4; split=5*N//8
 # swaps crossing rank split where both values in J
 cr=[]
 for a,b,u,v in m:
  lo,hi=sorted((u,v))
  if Jlo<=lo<split and split<=hi<Jhi: cr.append((a,b,u,v))
 print('\nQ',Q,'cross count',len(cr))
 print('first',cr[:20])
 # for each crossing, physical positions endpoints span b-a=q; source home positions u,v; maybe crossings net by direction
 # count unique low/high token crossing events? rank lower/upper
 # births spans rank? endpoint positions relative home
 # inspect specified p chains r range: positions r+kQ and rank pQ+k
 for r in range(Q//4,3*Q//8):
  print('r',r,'p',p[r], 'position rank lows',[(p[r]*Q+k, r+k*Q) for k in [0,Q-1]])
