from itertools import permutations, product
from math import factorial, log2

def run(x, gs):
    a=list(x); w=c=b=0
    for g in gs:
        for i in range(g, len(a)):
            b += 1; v=a[i]; j=i
            while j>=g:
                c += 1
                if a[j-g] > v:
                    a[j]=a[j-g]; j-=g; w += 1
                else: break
            a[j]=v
    return tuple(a),w,c,b

for n in range(2,7):
    inputs=list(permutations(range(n)))
    count=0
    for p in range(0,min(5,n-1)):
        for P in product(range(2,n), repeat=p):
            image=set(); total_c=total_w=0
            for x in inputs:
                y,w,c,b=run(x,P); image.add(y); total_c+=c; total_w+=w
            rhs=log2(factorial(n))-log2(len(image))
            assert total_c/len(inputs)+1e-12 >= rhs
            B=sum(n-g for g in P)
            assert total_w/len(inputs)+1e-12 >= rhs-B
            count += 1
    print(n,count)
print('PASS')
