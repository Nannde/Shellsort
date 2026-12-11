from verify_qclose import build

def node_reserve(x,N):
 lo,mid,hi=N//2,5*N//8,3*N//4
 seen=0; c=0
 for v in x:
  if mid<=v<hi: seen+=1
  elif lo<=v<mid: c+=seen
 return c
for Q in [8,16,32,64]:
 y,p=build(Q); N=Q*Q; q=Q-1
 before=node_reserve(y,N)
 x=y[:]; A,B=x[0],x[q]; x[0],x[q]=B,A
 after=node_reserve(x,N)
 crossed=[r for r in range(1,q) if N//2<=y[r]<5*N//8]
 print(Q, 'A,B=',A,B,'J before/after/delta=',before,after,after-before,
       'crossed positions=',crossed,'count=',len(crossed))
 assert crossed==list(range(Q//4,3*Q//8))
 assert after-before==Q//8
