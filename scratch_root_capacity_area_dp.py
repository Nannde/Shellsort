"""Exploratory abstract-walk area deficit, conditional on certified capacities."""
import json

def optimize(k):
    bound=(3**(k-1)+1)//2
    states={(0,0,0):(0,[])};best=-1;witness=None;counts=0
    for L in range(bound):
        new={}
        for (a,h,T),(S,path) in states.items():
            for b in (a-1,a+1):
                if b<=0 or b>k:continue
                H=max(h,b);t=L+1 if b==H else T;s=S+b;counts+=1
                if H==k:
                    deficit=k*(L+1)-s
                    if deficit>best:best,witness=deficit,path+[b]
                    continue
                cap=(3**H-1)//2
                if 2*(L+1)-t>cap or 2*(L+1)+3**(H-b)>3**H:continue
                key=(b,H,t)
                if key not in new or s<new[key][0]:new[key]=(s,path+[b])
        states=new
    return dict(k=k,largest_first_hit=bound,max_deficit=best,witness=witness,transitions=counts)
if __name__=='__main__':
    for k in range(1,6):print(json.dumps(optimize(k)))
