"""Exact first-collision certificates for temporal block compression.

No filesystem writes. Fixed words, arbitrary permutations. This is an exact
transport certificate, not an asymptotic schedule optimizer.
"""
from collections import Counter


def profile(x, word):
    a=tuple(x); states=[a]; W=[]; C=[]; E=[]
    for g in word:
        old=a; a=list(a); w=c=0
        for i in range(g,len(a)):
            key=a[i];j=i
            while j>=g:
                c+=1
                if a[j-g]<key:break
                a[j]=a[j-g];j-=g;w+=1
            a[j]=key
        a=tuple(a)
        p={v:i for i,v in enumerate(old)}
        numerator=sum(abs(i-p[v]) for i,v in enumerate(a))
        assert numerator%g==0
        W.append(w);C.append(c);E.append(numerator//g);states.append(a)
    return dict(states=states,W=W,C=C,E=E)


def compress(x,lengths):
    if any(n<=0 for n in lengths) or sum(lengths)!=len(x):
        raise ValueError('positive block lengths must sum to input size')
    y=[];blocks=[];off=0;block_of={}
    for b,n in enumerate(lengths):
        old=x[off:off+n]
        ranks={v:i for i,v in enumerate(sorted(old))}
        local=tuple(off+ranks[v] for v in old)
        blocks.append(local);y.extend(local)
        for v in old:block_of[v]=b
        off+=n
    # In rank order, inversions of block labels count cross-block inversions.
    freq=Counter();cross=0
    for v in sorted(x):
        b=block_of[v]
        cross+=sum(c for old_b,c in freq.items() if old_b>b)
        freq[b]+=1
    return tuple(y),blocks,cross


def certificate(x,word,lengths,max_rank_edits=10000,max_trace_work=20000000):
    x=tuple(x);word=tuple(word);lengths=tuple(lengths)
    if sorted(x)!=list(range(len(x))):raise ValueError('ordinary permutation required')
    if any(not isinstance(g,int) or g<=0 for g in word):raise ValueError('positive integer gaps required')
    y,blocks,cross=compress(x,lengths)
    if cross>max_rank_edits or (cross+1)*max(1,len(word))*max(1,len(x))**2>max_trace_work:
        return dict(status='UNKNOWN',reason='trace work cap',values=None)
    cur=x;target_positions={v:i for i,v in enumerate(y)}
    events=[];no_meeting=0
    for edit in range(cross):
        positions={v:i for i,v in enumerate(cur)}
        # An adjacent value descent in the target-order list reduces exactly
        # one Coxeter inversion toward y.
        target_index={v:y[positions[v]] for v in range(len(x))}
        r=next(r for r in range(len(x)-1) if target_index[r]>target_index[r+1])
        pr=profile(cur,word)
        event=None
        for t,g in enumerate(word):
            before=pr['states'][t]
            a=before.index(r);b=before.index(r+1)
            if (a-b)%g:continue
            s=1 if a<b else -1
            u,v=sorted((a,b));c=pr['states'][t+1].index(r)
            chi=int(any(before[k]<r for k in range(u%g,v,g)))
            eta=int(u<=c and c+g<=v)
            event=dict(edit=edit,rank=r,pass_index=t,sign=s,chi=chi,eta=eta,
                       gap=g,entry_sites=[a,b],sorted_lower_site=c)
            break
        if event is None:no_meeting+=1
        else:events.append(event)
        cur=tuple(r+1 if v==r else r if v==r+1 else v for v in cur)
    assert cur==y
    initial=profile(x,word);compressed=profile(y,word)
    event_delta={k:[0]*len(word) for k in ['W','C','E']}
    for ev in events:
        t=ev['pass_index'];s=ev['sign']
        event_delta['W'][t]+=s
        event_delta['C'][t]+=s*ev['chi']
        event_delta['E'][t]+=2*s*ev['eta']
    for key in ['W','C','E']:
        assert [b-a for a,b in zip(initial[key],compressed[key])]==event_delta[key]
    return dict(status='EXACT',cross=cross,initial=x,compressed=y,
                initial_profile=initial,compressed_profile=compressed,
                events=events,nonmeeting_edits=no_meeting,event_delta=event_delta,
                bounds=dict(W_l1=cross,C_l1=cross,E_l1=2*cross))
