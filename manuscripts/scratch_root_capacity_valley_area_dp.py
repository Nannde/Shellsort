"""Exploratory abstract area with both exact low-suffix conditions."""
import json
NEG=-10**9

def optimize(k):
    bound=(3**(k-1)+1)//2;states={(0,0,0,0,NEG,0):(0,[])};best=-1;witness=None;counts=0;maxstates=1
    for L in range(bound):
        n=L+1;new={}
        for (a,h,T,U,B,last_one),(S,path) in states.items():
            for b in (a-1,a+1):
                if b<=0 or b>k:continue
                if b==1 and last_one and n<2*last_one+1:continue
                one=n if b==1 else last_one
                H=max(h,b);s=S+b;counts+=1
                if H==k:
                    deficit=k*n-s
                    if deficit>best:best,witness=deficit,path+[b]
                    continue
                if b==H:t=u=n;bb=NEG
                elif b==H-1:t=T;bb=max(B,n-2*(U+1));u=n
                else:t=T;u=U;bb=B
                cap=(3**H-1)//2
                if 2*n-t>cap or 2*n+3**(H-b)>3**H:continue
                if u>t and 2*n+1+bb>cap:continue
                if n>max(t,u) and 4*n-2*max(t,u)-t>cap:continue
                key=(b,H,t,u,bb,one)
                if key not in new or s<new[key][0]:new[key]=(s,path+[b])
        states=new;maxstates=max(maxstates,len(states))
    return dict(k=k,largest_first_hit=bound,max_deficit=best,witness=witness,transitions=counts,maxstates=maxstates)
if __name__=='__main__':
    for k in range(1,6):print(json.dumps(optimize(k)))
