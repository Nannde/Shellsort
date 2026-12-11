exec(open('verify_qclose.py').read().split('for Q in')[0])
def trace(Q):
 y,p=build(Q);q=Q-1; N=Q*Q
 # maintain rank positions; insertion swap event sequence
 x=y[:]; hist={v:[i] for i,v in enumerate(x)}
 for start in range(q):
  for pos in range(start+q,N,q):
   j=pos
   while j>=start+q and x[j-q]>x[j]:
    a,b=j-q,j; u,v=x[a],x[b]; x[a],x[b]=v,u
    hist[u].append(b);hist[v].append(a);j-=q
 # stats selected
 print('Q',Q)
 for rr in range(Q//4,3*Q//8):
  pp=p[rr]
  vals=[pp*Q+k for k in range(Q)]
  print('r,p',rr,pp,'sample')
  for v in vals[:3]+vals[-3:]:
   print(v,hist[v][0],hist[v][-1], 'disp',hist[v][-1]-hist[v][0], 'max',max(hist[v]),'min',min(hist[v]))
 # all selected token final positions interval
 for rr in range(Q//4,3*Q//8):
  pp=p[rr]; vals=[pp*Q+k for k in range(Q)]; print('r',rr,'final range',min(next(i for i,w in enumerate(x) if w==v) for v in vals),max(next(i for i,w in enumerate(x) if w==v) for v in vals))
trace(8);trace(16)
