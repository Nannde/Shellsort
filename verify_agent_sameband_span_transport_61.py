"""Verify exact span-potential formulas and canonical Pratt countertrace."""
import itertools
import json
from fractions import Fraction
from diagnose_agent_shared_birth_green_61 import gaps


def psi(x,band):
    return sum(j-i for i in range(len(x)) for j in range(i+1,len(x))
               if x[i]>x[j] and band[x[i]]==band[x[j]])


def cross_delta(x,band,i,j):
    a,b=x[i],x[j];A,C=band[a],band[b];h=j-i
    delta=0
    for k,c in enumerate(x):
        if i<k<j:
            if band[c]==C:
                delta+=(k-i) if c<b else -(j-k)
            elif band[c]==A:
                delta+=(j-k) if c>a else -(k-i)
        elif k<i:
            if band[c]==A and c>a:delta+=h
            if band[c]==C and c>b:delta-=h
        elif k>j:
            if band[c]==C and c<b:delta+=h
            if band[c]==A and c<a:delta-=h
    return delta


def compact_delta(x,band,i,j):
    a,b=x[i],x[j];A,C=band[a],band[b];h=j-i
    ra=sum(band[c]==A for c in range(a))
    rb=sum(band[c]==C for c in range(b))
    rho=sum(band[c]==A for c in x[:i])
    sigma=sum(band[c]==C for c in x[:j])
    return h*(rho-ra+rb-sigma)+sum(j-k for k in range(i+1,j)if band[x[k]]==A)+sum(k-i for k in range(i+1,j)if band[x[k]]==C)


def verify_swap(x,band,i,j):
    a,b=x[i],x[j];assert a>b
    old=psi(x,band);post=x[:];post[i],post[j]=post[j],post[i]
    actual=psi(post,band)-old
    if band[a]==band[b]:assert actual==-(j-i)*(a-b)
    else:assert actual==cross_delta(x,band,i,j)==compact_delta(x,band,i,j)
    return post,actual


def phi_f(x,band,f):
    return sum(f(j-i) for i in range(len(x)) for j in range(i+1,len(x))
               if x[i]>x[j] and band[x[i]]==band[x[j]])


def internal_f_drop(x,i,j,f):
    a,b=x[i],x[j]
    value=f(j-i)
    for k,c in enumerate(x):
        if not b<c<a:continue
        if k<i:value+=f(j-k)-f(i-k)
        elif k>j:value+=f(k-i)-f(k-j)
        elif i<k<j:value+=f(k-i)+f(j-k)
    return value


def verify_tails(x,band,i,j):
    a,b=x[i],x[j];g=j-i
    post=x[:];post[i],post[j]=post[j],post[i]
    for H in range(1,len(x)):
        f=lambda s: int(s>=H)
        drop=phi_f(x,band,f)-phi_f(post,band,f)
        if band[a]==band[b]:
            assert drop==internal_f_drop(x,i,j,f)
            assert drop>=int(g>=H)
            if g>=H:assert drop<=2*g-1
            if H<=g<2*H:
                strips=sum(b<c<a and (i-H<k<=j-H or i+H<=k<j+H)
                           for k,c in enumerate(x))
                assert drop==1+strips and drop<=a-b
        elif g>=H:assert abs(drop)<=2*(g-1)
        else:assert abs(drop)<=2*g
    if band[a]==band[b]:
        for f in (lambda s:s,lambda s:s*s,lambda s:s.bit_length()):
            drop=phi_f(x,band,f)-phi_f(post,band,f)
            assert drop==internal_f_drop(x,i,j,f)>=f(g)


def inverse_lca_counter():
    word=gaps(32,'pratt');x,band=canonical(32,word)
    def lca_size(a,b):
        if a==11 or b==11:return 5
        if (a<=13)==(b<=13):return 2
        return 4
    def value(x):
        return sum((Fraction(1,lca_size(x[i],x[j]))
                    for i in range(32) for j in range(i+1,32)
                    if x[i]>x[j] and 11<=x[j]<x[i]<=15 and j-i>=4),Fraction())
    for h in word:
        for end in range(h,32):
            j=end
            while j>=h and x[j-h]>x[j]:
                i=j-h;a,b=x[i],x[j]
                if h==3 and (i,j)==(12,15):
                    assert (a,b)==(14,13) and band[a]==band[b]
                    before=value(x);post=x[:];post[i],post[j]=post[j],post[i]
                    after=value(post)
                    assert before==Fraction(1,4) and after==Fraction(1,2)
                    return dict(B=32,gap=h,positions=(i,j),ranks=(a,b),
                                physical_threshold=4,potential_before=str(before),
                                potential_after=str(after))
                x[i],x[j]=x[j],x[i];j-=h
    raise AssertionError('Expected canonical counter event was not reached')


def inverse_physical_counter():
    word=gaps(64,'pratt');x,band=canonical(64,word)
    f=lambda s: Fraction(1,1<<(s.bit_length()-1))
    for h in word:
        for end in range(h,64):
            j=end
            while j>=h and x[j-h]>x[j]:
                i=j-h;a,b=x[i],x[j]
                if h==9 and (i,j)==(2,11):
                    assert (a,b)==(10,8) and band[a]==band[b] and x[1]==9
                    drop=internal_f_drop(x,i,j,f)
                    assert drop==Fraction(-3,4)
                    return dict(B=64,gap=h,positions=(i,j),ranks=(a,b),
                                middle_rank_position=(9,1),potential_drop=str(drop))
                x[i],x[j]=x[j],x[i];j-=h
    raise AssertionError('Expected inverse-physical counter event was not reached')


def canonical(n,word):
    S=bytearray(n);S[0]=1;birth=[len(word)+1]*n;birth[0]=0
    for t,h in enumerate(word,1):
        nxt=S[:]
        for u in range(h,n):
            if nxt[u-h]:nxt[u]=1
        for u in range(n):
            if nxt[u]and not S[u]:birth[u]=t
        S=nxt
    positions=sorted(range(n),key=lambda i:(birth[n-1-i],i))
    x=[0]*n;band=[]
    for rank,pos in enumerate(positions):x[pos]=rank;band.append(birth[n-1-pos])
    return x,band


def countertrace(G=1):
    word=[G*h for h in gaps(32,'pratt')]+([1]if G>1 else [])
    x,band=canonical(32*G,word);found=None
    for h in word:
        for end in range(h,len(x)):
            j=end
            while j>=h and x[j-h]>x[j]:
                i=j-h;a,b=x[i],x[j]
                pre=x[:];post,delta=verify_swap(x,band,i,j)
                if h==4*G and (i,j)==(14*G-1,18*G-1):
                    assert (a,b)==(12,10)
                    entries=sum((pre[k]<b and band[pre[k]]==band[b])or(pre[k]>a and band[pre[k]]==band[a])for k in range(i+1,j))
                    assert entries==0 and delta==4*G
                    assert pre.index(14)==13*G-1 and pre.index(12)==14*G-1
                    assert post.index(12)==18*G-1
                    found=dict(G=G,B=32*G,gap=h,positions=(i,j),ranks=(a,b),entries=entries,psi_before=psi(pre,band),psi_after=psi(post,band))
                x=post;j-=h
    assert found is not None and x==list(range(len(x)))
    return found


def main():
    checks=0
    for n in range(1,6):
        for cuts in itertools.product((0,1),repeat=n-1):
            band=[0]
            for split in cuts:band.append(band[-1]+split)
            for permutation in itertools.permutations(range(n)):
                x=list(permutation)
                for i in range(n):
                    for j in range(i+1,n):
                        if x[i]>x[j]:
                            verify_swap(x,band,i,j)
                            verify_tails(x,band,i,j)
                            checks+=1
    print(json.dumps(dict(arbitrary_partition_swap_checks=checks,
                         canonical_countertraces=[countertrace(G)for G in range(1,5)],
                         inverse_lca_counter=inverse_lca_counter(),
                         inverse_physical_counter=inverse_physical_counter())))


if __name__=='__main__':main()
