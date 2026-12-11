"""Actual-input audit of local profile payment and dense bucket obstruction."""
import json,random,math
from fractions import Fraction
from pathlib import Path
from verify_agent_atom_record_fragmentation_61 import emit,modelpass,inv,fragments
from verify_agent_multigeneration_lane_router_61 import tracepass


def execute_profile(H,padding,word):
    blocks=[H]+[0]*padding;x=emit(blocks);costs=[];cuts=[];barrier=H+1;weighted=Fraction()
    for q in word:
        old=blocks[:];active=[h for h in blocks if h>=q]
        lower=sum((Fraction(h*(h+1)//2-inv(fragments(h,q)),2*(h-q)+1) for h in active),Fraction())
        blocks,w=modelpass(blocks,q);x,z=tracepass(x,q)
        assert x==emit(blocks) and z['w']==w and w>=lower
        assert 2*w>=sum(active) and 4*q*w>=sum(h*h for h in active)
        assert sum(blocks)==sum(old)-sum(h//q for h in active)
        weighted+=lower;costs.append(w);barrier=min(barrier,q);cuts.append((blocks[:],barrier))
    assert sum(costs)>=weighted and x==list(range(len(x)))
    for j,(state,r) in enumerate(cuts):
        beta=1;prev=r
        for q in word[j+1:]:
            if q<prev:beta=max(beta,prev-q);prev=q
        tail=sum(costs[j+1:]);I=inv(state)
        assert tail*(2*beta-1)>=I
        nonempty=[h for h in state if h]
        if nonempty:
            M=sum(nonempty);T=len(nonempty)
            assert 2*T*(2*beta-1)*tail>=M*M
    return sum(costs),len(cuts)


def main():
    rng=random.Random(61190);profiles=cuts=early=bu=wit=0
    for n in range(4,39):
        for H in sorted({1,n//3,n//2}):
            word=list(range(1,n));rng.shuffle(word)
            _,c=execute_profile(H,n-2*H,word);profiles+=1;cuts+=c
    for r in range(2,21):
        high=list(range(r+1,4*r));rng.shuffle(high)
        word=[r]+high+list(range(r-1,0,-1))
        cost,_=execute_profile(2*r,0,word)
        assert cost==r*r+2*r
        early+=1
    for k in range(2,8):
        n=1<<k;word=[]
        for j in range(k-1,-1,-1):
            q=1<<j;word.extend(range(q,2*q))
        assert sorted(word)==list(range(1,n)) and word[-1]==1
        for H in sorted({2,n//4,n//2-1,n//2}):
            if H<2:continue
            cost,_=execute_profile(H,n-2*H,word)
            assert cost<=H*(1+int(math.log2(H)))
            prev=H+1;b=0
            for q in word:
                if q<prev:b=max(b,prev-q);prev=q
            assert 4*b>H
            bu+=1
    for q in range(2,33):
        x=[0]*(2*q);x[0]=2;x[1]=0;x[q]=3;x[q+1]=1
        for i in range(2,q):x[i]=2*i;x[q+i]=2*i+1
        assert sorted(x)==list(range(2*q))
        y,z=tracepass(x,q);assert y==x and z['w']==0
        y,z=tracepass(y,q+1)
        assert z['w']==1 and z['events']==[(0,q+1,2,1)]
        wit+=1
    result=dict(actual_profile_words=profiles,actual_cut_suffix_checks=cuts,
                exact_early_large_jump_fine_tail_words=early,dense_bucket_source_words=bu,
                nonrecord_active_input_witnesses=wit,all_checks_passed=True)
    Path('scratch-agent-local-profile-dense-buckets-audit-61.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result))

if __name__=='__main__':main()
