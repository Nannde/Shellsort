exec(open('scratch-agent-global-bridge-probe.py').read().split('for k in range')[0])
import networkx as nx
for k in range(3,8):
 q=k-1;s,e=v.graph(k,k+1,(1,));A=lil_matrix((len(e),len(s)+1));b=[]
 vals=[]
 for z,(i,j,r,inv) in enumerate(e):
  w=v.fee(s[i],r,(q,)); after=v.fee(s[i],r,(q,1))-w;loss=q*w+after-inv;vals.append((w,inv-after,loss))
  A[z,0]=-1; A[z,1+i]+=1;A[z,1+j]-=1;b.append(-loss)
 out=linprog([1]+[0]*len(s),A_ub=A.tocsr(),b_ub=b,bounds=[(None,None)]*(len(s)+1),method='highs')
 G=nx.DiGraph()
 for z,(i,j,r,inv) in enumerate(e):
  if abs(out.fun+out.x[1+j]-out.x[1+i]-vals[z][2])<1e-7:G.add_edge(i,j,z=z)
 cyc=nx.find_cycle(G);rows=[(s[a],e[G[a][b]['z']][2],vals[G[a][b]['z']]) for a,b in cyc]
 print(k,out.fun,rows)
