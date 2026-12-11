from importlib.machinery import SourceFileLoader
M=SourceFileLoader('slack','scratch-joint-history-oct19-matching-slack-compensated.py').load_module()
import json
for line in open('scratch-route-inverse-pressure-biclique-climb.txt'):
 b=json.loads(line.split('source=')[1]);h=len(b)//2;m=2*h;a=[None]*(2*m)
 for i in range(h):
  a[2*i]=b[i]
  a[m+2*((i-1)%h)+1]=b[h+i]
  a[2*i+1]=2*h+i
  a[m+2*i]=3*h+i
 print('embedded',h,[(C,M.diagnose(a,C)) for C in (1,4,8)],flush=True)
