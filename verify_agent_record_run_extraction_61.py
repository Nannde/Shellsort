"""Exact audit of running-minimum record extraction on one input."""
import json,random
from pathlib import Path
from verify_agent_multigeneration_lane_router_61 import tracepass
from verify_agent_adjacent_rank_regeneration_61 import edges


def state(n,H,s,h):
    if h==0:return list(range(n))
    p=H-h
    if h>=s:
        return [i if i<p or i>=H+s else p+1+2*(i-p) if i<p+s
                else s+i if i<H else p+2*(i-H) for i in range(n)]
    return [i if i<p or i>=H+h else p+1+2*(i-p) if i<H
            else p+2*(i-H) for i in range(n)]


def maxspan(x):
    return max((j-i for i in range(len(x)) for j in range(i+1,len(x)) if x[i]>x[j]),default=0)


def records(word):
    out=[];barrier=float('inf')
    for h in word:
        if h<barrier:out.append(h);barrier=h
    return out


def main():
    states=inertpasses=words=paid=0;rng=random.Random(61183)
    for n in range(2,33):
        for H in range(1,n):
            s=min(H,n-H)
            x=state(n,H,s,H)
            assert sorted(x)==list(range(n))
            for h in range(H,0,-1):
                assert x==state(n,H,s,h)
                assert maxspan(x)==h
                c=min(h,s);p=H-h
                assert edges(x)=={p+2*j for j in range(c)}
                expected={(p+j,H+j,p+2*j+1,p+2*j) for j in range(c)}
                extra=range(h+1,n) if n<=12 else sorted({h+1,n-1})
                for g in extra:
                    if g>=n or g<=h:continue
                    y,z=tracepass(x,g);assert y==x and z['w']==0;inertpasses+=1
                x,z=tracepass(x,h)
                assert set(z['pairs'])==expected
                assert z['w']==z['deaths']==z['rankone']==c and z['rho']==1
                assert z['births']==min(h-1,s)
                assert x==state(n,H,s,h-1)
                states+=1
            for L in sorted({1,H,(H+1)//2}):
                tags=[]
                large=list(range(H+1,n));rng.shuffle(large)
                tags.extend((g,'inert') for g in large)
                for h in range(H,H-L,-1):
                    tags.append((h,'target'))
                    if h>H-L+1:
                        tags.extend((rng.randrange(h,n),'inert') for _ in range(rng.randrange(4)))
                prefix=[g for g,tag in tags];rec=records(prefix)
                start=rec.index(H)
                assert rec[start:]==list(range(H,H-L,-1))
                x=state(n,H,s,H);current=H;cost=births=deaths=0
                for g,tag in tags:
                    if tag=='inert':
                        before=x[:];x,z=tracepass(x,g)
                        assert x==before and z['w']==0
                    else:
                        assert g==current and x==state(n,H,s,current)
                        x,z=tracepass(x,g);cost+=z['w'];births+=z['births'];deaths+=z['deaths']
                        current-=1
                exact=sum(min(h,s) for h in range(H-L+1,H+1))
                k=max(0,L-(H-s+1))
                assert cost==exact==L*s-k*(k+1)//2==deaths
                assert 2*cost>=s*L
                assert births==sum(min(h-1,s) for h in range(H-L+1,H+1))
                assert deaths-births==s-min(H-L,s)
                assert x==state(n,H,s,H-L)
                # A genuinely arbitrary continuation on the same input trace.
                suffix=list(range(1,n));rng.shuffle(suffix)
                total=cost
                for g in suffix:
                    x,z=tracepass(x,g);total+=z['w']
                assert x==list(range(n)) and total>=cost
                words+=1;paid+=cost
    result=dict(closed_selected_states=states,inert_intervening_pass_checks=inertpasses,
                complete_words_with_extracted_prefix=words,certified_prefix_events=paid,
                all_checks_passed=True)
    Path('scratch-agent-record-run-extraction-audit-61.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result))

if __name__=='__main__':main()
