from itertools import product

def f(x,g):
    y=list(x)
    for r in range(g):
        y[r::g]=sorted(y[r::g])
    return tuple(y)

def moment(x):
    low=x.count(0)
    return sum(i for i,v in enumerate(x) if v==0)-low*(low-1)//2

for n in range(2,11):
    bad=[]
    for x in product((0,1),repeat=n):
        for g in range(1,n):
            direct=moment(f(x,g))
            for h in range(1,n):
                after=moment(f(f(x,h),g))
                if after>direct:
                    bad.append((x,g,h,direct,after))
                    break
            if bad:break
        if bad:break
    print(n,bad[:1])
