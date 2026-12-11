exec(open('verify_qclose.py').read().split('for Q in')[0])
def score_swap(a,b,u,v,q):
 # a,b positions; u>v ranks
 return min(1,max(0,(a-u)/q))+min(1,max(0,(v-b)/q))
for Q in [4,8,16,32,64]:
 y,p=build(Q);q=Q-1;z,m=shell_pass(y,q);L=sum(score_swap(a,b,u,v,q) for a,b,u,v in m)
 # exact far stalls count score=1; partial values?
 vals=[score_swap(a,b,u,v,q) for a,b,u,v in m]
 print(Q,'moves',len(m),'L',L,'ones',sum(abs(s-1)<1e-9 for s in vals),'zero',sum(s==0 for s in vals),'partials',sorted(set(vals))[:10], 'max',max(vals))
