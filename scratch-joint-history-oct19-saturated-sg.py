from math import log

def gray(n):
 if n==1:return[0]
 a=gray(n//2);return[2*x for x in a]+[2*x+1 for x in a[::-1]]
def sg(h):
 m=h*h
 L=[l for l in range(h-1) if (h-2-l).bit_count()%2==0];K=len(L)
 C=[j*h+h-1 for j in range(K)];rank={c:t for t,c in enumerate(gray(2*m))}
 E=sorted((rank[y-x+m-1],x,y) for x in L for y in C)
 rows=[]
 for _,x,y in E:
  if x not in rows:rows.append(x)
 cols=[y for _,x,y in E if x==rows[0]]
 assert all([y for _,xx,y in E if xx==x]==cols for x in rows)
 a=[None]*(2*m);lo=0
 for x in range(m):
  if x not in L:a[x]=lo;lo+=1
 for t,x in enumerate(rows):a[x]=m+t
 for t,y in enumerate(cols):a[m+y]=m-1-t
 hi=m+K
 for y in range(m):
  if y not in C:a[m+y]=hi;hi+=1
 assert sorted(a)==list(range(2*m))
 return a,K

def mat(a,k):
 m=len(a)//2;left=[a[i]>=k for i in range(m)];right=[a[m+j]<k for j in range(m)];M={}
 for r,g in enumerate(gray(m)):
  c=(g+1)%m
  for i in range(m):
   j=(i+c)%m
   if left[i] and right[j]:left[i]=right[j]=False;M[j]=(r,i)
 return M,{i for i,v in enumerate(left) if v}

def cp(m,U):
 J=m.bit_length()-1
 if not U:return m*(J+1)
 used=[{v%(m>>t) for v in U} for t in range(J+1)]
 return sum(next(t for t in range(J+1) if v%(m>>t) in used[t]) for v in range(m))
def nearest(m,U):
 rr={((g+1)%m):t+1 for t,g in enumerate(gray(m))}
 return [min((rr[(j-u)%m] for u in U),default=m+1) for j in range(m)]
def main(h):
 b,K=sg(h);q=len(b)//2;m=2*q;a=[None]*(2*m)
 for i in range(q):
  a[2*i]=b[i];a[m+2*((i-1)%q)+1]=b[q+i]
  a[2*i+1]=2*q+i;a[m+2*i]=3*q+i
 k=q+1;B,U=mat(a,k);C,V=mat(a,k+1)
 diff=sum(B.get(j)!=C.get(j) for j in set(B)|set(C))
 # At a changed sink with old and new partners there are two changed edges.
 edgecost=len({(i,j) for j,(r,i) in B.items()} ^ {(i,j) for j,(r,i) in C.items()})
 gain=cp(m,V)-cp(m,U)
 Q=nearest(m,U);R=nearest(m,V)
 A=sum(log(v) for v in R)-sum(log(v) for v in Q)
 H0=sum(log(Q[j]-(r+1)) for j,(r,i) in B.items())
 H1=sum(log(R[j]-(r+1)) for j,(r,i) in C.items())
 print(dict(h=h,K=K,parentm=m,k=k,path=edgecost,U=len(U),V=len(V),cluster_gain=gain,nearest_gain=A,Hchange=H1-H0,residual4=edgecost+H1-H0-4*A),flush=True)
if __name__=='__main__':
 for h in (4,8,16,32,64):main(h)
