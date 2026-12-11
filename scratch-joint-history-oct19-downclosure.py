from itertools import permutations
exec(open('scratch-joint-history-oct19-stable-sweep.py').read().split("if __name__")[0])
m=4;word=gray_edges(m);patterns=set()
for src in permutations(range(2*m)):
 a=list(src);mask=0
 for t,(i,j) in enumerate(word):
  if a[i]>a[j]:mask|=1<<t;a[i],a[j]=a[j],a[i]
 patterns.add(mask)
maxes=[s for s in patterns if s.bit_count()==9];best=(0,None)
for s in maxes:
 cnt=0;t=s
 while True:
  cnt+=t in patterns
  if not t:break
  t=(t-1)&s
 if cnt>best[0]:best=cnt,s
print('patterns',len(patterns),'maxmasks',len(maxes),'bestsubsetrealized',best[0],'of',512,'mask',best[1],flush=True)
for s in patterns:
 t=s
 while t:
  bit=t&-t
  if s^bit not in patterns:print('downclosurefail',s,s^bit,flush=True);raise SystemExit
  t-=bit
print('all downclosed',flush=True)
