import verify_root_residue_congestion_potential as v
import bisect
def inv(x):
 a=[];n=0
 for z in x:n+=len(a)-bisect.bisect_right(a,z);bisect.insort(a,z)
 return n
for m in range(1,13):
 k=2*m+1;q=k-1;P=k*(m+1)
 cs=[(j+l)%k for j in range(k) for l in range(m+1)]
 out=[]
 for t in [3,4]:
  x=v.from_colors(cs*t,k);y,w=v.insertion(x,(q,));d=inv(x)-inv(y);out.append((w,d,q*w-d))
 slope=[out[1][i]-out[0][i] for i in range(3)]
 print(m,P,slope,[z/P for z in slope],out[0])
