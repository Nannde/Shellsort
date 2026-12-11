exec(open('verify_qclose.py').read().split('for Q in')[0])
def final(Q):
 y,p=build(Q);q=Q-1;z,m=shell_pass(y,q);N=Q*Q
 for rr in range(Q//4,3*Q//8):
  pp=p[rr]; vals={pp*Q+k for k in range(Q)}
  pos=[i for i,v in enumerate(z) if v in vals]
  init=[i for i,v in enumerate(y) if v in vals]
  print('Q',Q,'r',rr,'p',pp,'init',init,'final',pos,'cross N/2 init/final',sum(i<N/2 for i in init),sum(i<N/2 for i in pos))
final(8);final(16)
