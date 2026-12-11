"""Probe a genuinely temporal positive-edge reserve, without assuming capacity."""
import json

def advance(H,q):
 r=q//2;out=[-1]*(min(len(H)-1,r)+1)
 for s,h in enumerate(H):
  d=(s+r)//q;u=abs(s-q*d);out[u]=max(out[u],h+d)
 return out

def main():
 checks=0
 for M in range(1,25):
  def dfs(q,H,path):
   global checks
   R=len(H)-1
   h=min(H[1:]) if R else H[0]
   if M>(2*R+1)*3**h:
    return dict(M=M,R=R,minreserve=h,word=path,H=H,failed=True)
   if q<1:return None
   bad=dfs(q-2,advance(H,q),path+[q])
   if bad:return bad
   return dfs(q-2,H,path)
  bad=dfs(2*M-1,[0]*(M+1),[])
  if bad:print(json.dumps(bad));return
  print(json.dumps(dict(M=M,failed=False)),flush=True)
if __name__=='__main__':main()
