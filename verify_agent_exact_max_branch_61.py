
"""Exact max-branch verification, using standard-library integer arithmetic only."""
from itertools import product,permutations

def states(caps):return product(*[range(n,-1,-1) for n in caps])
def grid(positions):
 caps=tuple(map(len,positions));k=len(caps)
 before={(c,i,d):sum(p<positions[c][i] for p in positions[d]) for c in range(k) for i in range(caps[c]) for d in range(k) if d!=c}
 dp={caps:0}
 for st in states(caps):
  if st==caps:continue
  best=0
  for c in range(k):
   if st[c]>=caps[c]:continue
   nxt=list(st);nxt[c]+=1;nxt=tuple(nxt)
   g=sum(max(0,before[c,st[c],d]-st[d]) for d in range(k) if d!=c)
   best=max(best,g+dp[nxt])
  dp[st]=best
 return dp

def block_reward(positions,st,order):
 return sum(sum(p>q for p in positions[a][st[a]:] for q in positions[b][st[b]:]) for i,a in enumerate(order) for b in order[i+1:])

def words(counts):
 def rec(rem,out):
  if not sum(rem):yield tuple(out);return
  for c,v in enumerate(rem):
   if v:
    rr=rem[:];rr[c]-=1;yield from rec(rr,out+[c])
 yield from rec(list(counts),[])

def main():
 natural=0
 for b in range(65):
  for a in [b,b+1]:
   pos=[list(range(0,2*b,2))+([2*b] if a>b else []),list(range(1,2*b,2))]
   dp=grid(pos)
   for i,j in dp:
    EA=sum(min(b-j,max(0,u-j)) for u in range(i,a))
    EB=sum(min(a-i,max(0,v+1-i)) for v in range(j,b))
    QA=(a-i)*(a+i-2*j-1)//2;QB=(b-j)*(b+j-2*i+1)//2
    assert dp[i,j]==max(EA,EB)==max(QA,QB),(a,b,i,j,dp[i,j],EA,EB,QA,QB)
    def T(z):z=max(0,z);return z*(z+1)//2
    assert EA==T(a-1-j)-T(i-1-j)
    assert EB==T(b-i)-T(j-i)
    natural+=1
 arbitrary2=0
 for n in range(1,10):
  for word in product(range(2),repeat=n):
   pos=[[i for i,c in enumerate(word) if c==r] for r in range(2)];dp=grid(pos)
   for st,val in dp.items():
    assert val==max(block_reward(pos,st,[0,1]),block_reward(pos,st,[1,0]))
    arbitrary2+=1
 arbitrary3=0;physical_words=0
 for caps in [(2,2,2),(3,2,2),(3,3,2),(3,3,3)]:
  for word in words(caps):
   physical_words+=1;pos=[[i for i,c in enumerate(word) if c==r] for r in range(3)];dp=grid(pos)
   for st,val in dp.items():
    assert val==max(block_reward(pos,st,order) for order in permutations(range(3)))
    arbitrary3+=1
 roundrobin=0
 for k in range(2,6):
  for n in range(1,3*k+1):
   pos=[list(range(r,n,k)) for r in range(k)];caps=tuple(map(len,pos));dp=grid(pos)
   for st,val in dp.items():
    exact=0
    for r in range(k):
     for s in range(r+1,k):
      a,b=caps[r],caps[s];i,j=st[r],st[s]
      assert a==b or a==b+1
      QA=(a-i)*(a+i-2*j-1)//2;QB=(b-j)*(b+j-2*i+1)//2
      exact+=max(QA,QB)
    active=[r for r in range(k) if st[r]<caps[r]]
    order=sorted(active,key=lambda r:k*(st[r]+caps[r]-1)+2*r,reverse=True)
    assert val==exact==block_reward(pos,st,order),(k,n,st,val,exact,order)
    roundrobin+=1
 # Real cross-history example: sorted prefix (3,2), next gap1.
 P=[(0,2),(1,3),(0,3)];legal=[]
 for order in permutations(range(4)):
  if any(order.index(a)>order.index(b) for a,b in P):continue
  ranks={u:i for i,u in enumerate(order)}
  cost=sum(ranks[i]>ranks[j] for i in range(4) for j in range(i+1,4))
  legal.append((cost,order))
 assert max(legal)[0]==2
 assert (2,(1,0,3,2)) in legal
 assert (1,(0,2,1,3)) in legal
 assert not any(order==(1,3,0,2) for _,order in legal)
 print('Natural two-list exact quadratic/triangular branches:',natural,'states through b64.')
 print('Arbitrary two-list physical words through length9:',arbitrary2,'tail states.')
 print('Arbitrary three-list block optimality:',physical_words,'physical words;',arbitrary3,'tail states.')
 print('Round-robin O(k^2) midpoint/pair oracle:',roundrobin,'states for k2..5 and up to3 tokens/list.')
 print('Actual D4 cross-history counterexample verified exactly; no optimizer used.')
if __name__=='__main__':main()
