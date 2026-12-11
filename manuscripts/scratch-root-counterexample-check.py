def ins(x,g):
 a=list(x);w=c=0
 for i in range(g,len(a)):
  z=a[i];j=i
  while j>=g:
   c+=1
   if a[j-g]<z:break
   a[j]=a[j-g];j-=g;w+=1
  a[j]=z
 return tuple(a),w,c
x=(1,0,5,3,2,8,6,4,10,9,7)
for g in (3,4,1):
 y,w,c=ins(x,g);print(g,w,c,y)
print('sorted',sorted(x))

