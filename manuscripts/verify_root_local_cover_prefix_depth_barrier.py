"""Independent literal prefixes, missing-pair path certificates and padding.

No old sources/verifiers imported. Graph BFS witnesses and separate
transitive closure crosscheck every finite cover/failure assertion.
"""
from pathlib import Path
from itertools import product
from collections import deque
from random import Random
import json

BASE6=[6,11,1,5,9,4,0,7,10,3,8,2]
BASE20=[14,36,33,34,5,26,39,32,19,6,20,31,13,15,2,27,8,9,3,35,
        38,4,29,10,21,18,7,1,24,17,37,25,22,30,16,28,0,11,12,23]


def run(x,H,word):
    y=list(x);fee=0
    for d in word:
        gap=H+d
        for i in range(gap,2*H):
            key=y[i];j=i
            while j>=gap and y[j-gap]>key:
                y[j]=y[j-gap];j-=gap;fee+=1
            y[j]=key
    return y,fee


def failure(x,H):
    adjacent=[[] for _ in x]
    for i in range(H):
        for j in range(i,H):
            if x[i]>x[H+j]:adjacent[i].append(H+j);adjacent[H+j].append(i)
    for i in range(H):
        parent={i:None};todo=deque([i])
        while todo:
            u=todo.popleft()
            for v in adjacent[u]:
                if v not in parent:parent[v]=u;todo.append(v)
        for j in range(i):
            v=H+j
            if x[i]>x[v] and v in parent:
                path=[v]
                while parent[path[-1]] is not None:path.append(parent[path[-1]])
                path.reverse()
                assert path[0]==i and path[-1]==v
                for a,b in zip(path,path[1:]):
                    L,R=(a,b) if a<H else (b,a)
                    assert L<H<=R and L<=R-H and x[L]>x[R]
                return dict(missingPair=[i,v],availableInversePath=path)
    return None


def closurecover(x,H):
    reachable=[{v} for v in range(2*H)]
    for i in range(H):
        for j in range(i,H):
            if x[i]>x[H+j]:reachable[i].add(H+j);reachable[H+j].add(i)
    for k in range(2*H):
        for i in range(2*H):
            if k in reachable[i]:reachable[i]|=reachable[k]
    return all(x[i]<x[H+j] or H+j not in reachable[i]
               for i in range(H) for j in range(i))


def pad(base,H):
    h=len(base)//2;assert H>=h
    y=[v+H-h for v in base[:h]]+list(range(H-h))
    y+=[v+H-h for v in base[h:]]+list(range(H+h,2*H))
    assert sorted(y)==list(range(2*H));return y


def main():
    failed=pathgates=0;reports=[]
    for base,maxlen,certificate in [(BASE6,1,[0,1]),(BASE20,2,[0,1,7])]:
        H=len(base)//2;rows=[]
        for p in range(maxlen+1):
            for word in product(range(H),repeat=p):
                y,fee=run(base,H,word);bad=failure(y,H)
                assert bad is not None and not closurecover(y,H)
                rows.append(dict(prefix=list(word),**bad));failed+=1
                pathgates+=len(bad['availableInversePath'])-1
        y,fee=run(base,H,certificate)
        assert failure(y,H) is None and closurecover(y,H)
        reports.append(dict(H=H,input=base,minimumCertificatePasses=len(certificate),
                            attainingPrefix=certificate,attainingPrefixFee=fee,
                            allFailedPrefixCertificates=rows))
    rng=Random(406);padding=0
    for base in [BASE6,BASE20]:
        h=len(base)//2
        for H in [h,h+1,2*h+3,100]:
            x=pad(base,H)
            for _ in range(25):
                word=[rng.randrange(H) for _ in range(rng.randrange(5))]
                y,cost=run(x,H,word)
                restricted=[d for d in word if d<h]
                z,c=run(base,h,restricted)
                assert cost==c
                assert [v-(H-h) for v in y[:h]+y[H:H+h]]==z
                assert y[h:H]==x[h:H] and y[H+h:]==x[H+h:]
                assert (failure(y,H) is None)==(failure(z,h) is None)
                padding+=1
    audit=dict(scope='Explicit no one/two-pass local-cover certificate; all-H inert padding, not unbounded depth',
               leanVerified=False,completeFailedPrefixes=failed,
               explicitAvailablePathGateChecks=pathgates,
               independentlyCrosscheckedCoverCertificates=2,
               sameWordPaddedNumericalPrefixes=padding,
               reports=reports,
               allSizeConclusion='Every H>=20 has a fixed input requiring exactly3 macro passes for local inversion cover',
               boundary='No unbounded prefix depth or general superlinear macro cost proved; main and secondary goals OPEN')
    Path('scratch-root-local-cover-prefix-depth-barrier-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    compact={k:v for k,v in audit.items() if k!='reports'}
    compact['witnessSummaries']=[{k:v for k,v in r.items() if k!='allFailedPrefixCertificates'} for r in reports]
    print(json.dumps(compact,ensure_ascii=False))


if __name__=='__main__':main()
