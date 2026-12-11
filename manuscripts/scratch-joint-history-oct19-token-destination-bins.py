exec(open('scratch-joint-history-oct19-stable-sweep.py').read().split("if __name__")[0])
import json

def bins(src):
 m=len(src)//2;word=gray_edges(m);a=src[:];E=[]
 for t,(i,j) in enumerate(word):
  if a[i]>a[j]:E.append((i,j,a[i],a[j]));a[i],a[j]=a[j],a[i]
 dest=[0]*(2*m)
 for p,k in enumerate(a):dest[k]=p
 result=[]
 for rule in ('before','after','min','max'):
  bs=[0]*(m.bit_length()+1)
  for i,j,A,B in E:
   for k in (A,B):
    pre=i if k==A else j;post=j if k==A else i
    def lev(v):
     d=(v-dest[k])%(2*m)
     return (d&-d).bit_length()-1 if d else m.bit_length()
    u,v=lev(pre),lev(post)
    z=u if rule=='before' else v if rule=='after' else min(u,v) if rule=='min' else max(u,v)
    bs[z]+=1
  result.append((rule,bs))
 return result
for line in open('scratch-route-inverse-pressure-biclique-climb.txt'):
 src=json.loads(line.split('source=')[1]);print(len(src)//2,bins(src),flush=True)
