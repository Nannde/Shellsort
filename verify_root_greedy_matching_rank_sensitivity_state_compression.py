"""Independent numerical/binary-greedy/path and no-color-history DP audit.

Imports only the NEW DP under test. References ALL actual bounded words,
conditional suffixes and matching edge sets; no old kernels/verifiers.
"""
from pathlib import Path
from itertools import permutations
from fractions import Fraction
import json
from scratch_root_coupled_greedy_matching_rank_credit import expected_rank_credit


def active_colors(code,H):
    out=set()
    for d in range(H):
        for i in range(H-d):
            if code[i]>code[H+i+d]:out.add(d);break
    return out


def ternary_run(code,H,word):
    a=list(code);credit=0
    for d in word:
        for i in range(H-d):
            j=H+i+d
            if a[i]>a[j]:
                credit+=int(a[i]==1 and a[j]==0)
                a[i],a[j]=a[j],a[i]
    return credit,a


def check_path(M,upperM,start,end):
    difference=M^upperM
    if not difference:
        assert start==end;return
    adjacency={}
    for i,j in difference:
        adjacency.setdefault(i,set()).add(j);adjacency.setdefault(j,set()).add(i)
    assert start!=end and {v for v,n in adjacency.items() if len(n)==1}=={start,end}
    assert all(1<=len(n)<=2 for n in adjacency.values())
    visited=set();todo=[start]
    while todo:
        v=todo.pop()
        if v in visited:continue
        visited.add(v);todo.extend(adjacency[v]-visited)
    assert visited==set(adjacency) and len(difference)+1==len(visited)
    assert not ({v for edge in M&upperM for v in edge}&visited)


def numeric_matching_trace(x,rank,H,word,counters=None):
    numeric=list(x);low={r for r,v in enumerate(x) if v<rank};upperlow=low|{x.index(rank)}
    M=set();upperM=set();start=x.index(rank);alpha=beta=0;processed=set()
    for d in word:
        code=[0 if r in low else 1 if r in upperlow else 2 for r in range(2*H)]
        assert not active_colors(code,H)&processed
        for i in range(H-d):
            j=H+i+d
            flag=j in low and i not in low
            upperflag=j in upperlow and i not in upperlow
            if flag:
                low.remove(j);low.add(i);M.add((i,j))
            if upperflag:
                upperlow.remove(j);upperlow.add(i);upperM.add((i,j))
            alpha+=int(flag and not upperflag);beta+=int(upperflag and not flag)
            if numeric[i]>numeric[j]:numeric[i],numeric[j]=numeric[j],numeric[i]
            assert low=={r for r,v in enumerate(numeric) if v<rank}
            assert upperlow=={r for r,v in enumerate(numeric) if v<=rank}
            marker=next(iter(upperlow-low));assert marker==numeric.index(rank)
            assert alpha==len(M-upperM) and beta==len(upperM-M)
            check_path(M,upperM,start,marker)
            for matching in [M,upperM]:
                vertices=[v for edge in matching for v in edge]
                assert len(vertices)==len(set(vertices))
            if counters is not None:counters['gatePathChecks']+=1
        processed.add(d)
        code=[0 if r in low else 1 if r in upperlow else 2 for r in range(2*H)]
        assert not active_colors(code,H)&processed
        if counters is not None:counters['processedColorEligibilityChecks']+=1
    return alpha,beta,M,upperM,numeric


def mask(code):return sum(1<<r for r,v in enumerate(code) if v==0)


def main():
    counters=dict(gatePathChecks=0,processedColorEligibilityChecks=0)
    numericcases=states=wordhistories=conditional=sharedhistories=0
    for H in range(1,4):
        words=list(permutations(range(H)))
        for x in permutations(range(2*H)):
            for rank in range(2*H):
                total=0
                for word in words:
                    alpha,beta,M,U,out=numeric_matching_trace(x,rank,H,word,counters)
                    total+=alpha;numericcases+=1
                I={r for r,v in enumerate(x) if v<rank};low=sum(1<<r for r in I)
                result=expected_rank_credit(H,low,x.index(rank))
                assert result['status']=='exact'
                assert Fraction(result['expectedLargerRankCredit'])==Fraction(total,len(words))
    for H in range(1,5):
        N=2*H;words=list(permutations(range(H)))
        for u in range(N):
            for low in range(1<<N):
                if low>>u&1:continue
                code=[0 if low>>r&1 else 1 if r==u else 2 for r in range(N)]
                total=sum(ternary_run(code,H,word)[0] for word in words);wordhistories+=len(words)
                result=expected_rank_credit(H,low,u)
                assert result['status']=='exact'
                assert Fraction(result['expectedLargerRankCredit'])==Fraction(total,len(words));states+=1
                if H<=3:
                    observed={}
                    for word in words:
                        for length in range(H+1):
                            prefix=word[:length];remaining=set(range(H))-set(prefix)
                            _,current=ternary_run(code,H,prefix)
                            assert not active_colors(current,H)&set(prefix)
                            key=(mask(current),current.index(1))
                            suffixes=list(permutations(remaining))
                            mean=Fraction(sum(ternary_run(current,H,s)[0] for s in suffixes),len(suffixes))
                            fresh=expected_rank_credit(H,key[0],key[1])
                            assert fresh['status']=='exact' and Fraction(fresh['expectedLargerRankCredit'])==mean
                            if key in observed:
                                assert observed[key]==mean;sharedhistories+=1
                            observed[key]=mean;conditional+=1

    # A single source deletion changes cardinality by1 but can cause an
    # arbitrarily long alternating sensitivity path under a bad color order.
    linear_recourses=0
    for m in range(0,65):
        H=2*m+1;N=2*H
        x=list(range(N-1,0,-2))+list(range(N-2,-1,-2))
        alpha,beta,M,U,out=numeric_matching_trace(x,H,H,tuple(range(H)))
        assert alpha==m+1 and beta==m and len(M)-len(U)==1 and len(M^U)==H
        assert M=={(m-r,H+m+r) for r in range(m+1)}
        assert U=={(m-r-1,H+m+r) for r in range(m)}
        linear_recourses+=1

    data=json.loads(Path('scratch-root-coupled-greedy-matching-rank-credit-lab.json').read_text())['rows']
    exact_reports=unknown_reports=0
    baseline=json.loads(Path('scratch-root-macro-rank-credit-envelope-lab.json').read_text())['rows']
    for row in data:
        if row['status']!='exact':
            assert row['status']=='unknown' and 'expectedLargerRankCredit' not in row;unknown_reports+=1;continue
        exact_reports+=1
        H=row['H'];repeat=expected_rank_credit(H,row['lowMask'],row['markedInitialPosition'])
        assert repeat['status']=='exact' and repeat['expectedLargerRankCredit']==row['expectedLargerRankCredit']
        if H<=7:
            maximal=max(baseline[H-1]['rows'],key=lambda v:v['maxCreditSum'])
            assert Fraction(row['expectedLargerRankCredit'])==Fraction(maximal['maxExpectedCredit'])
        # The larger rows are ONE initial mask each, not exhaustive envelopes.
    limit=expected_rank_credit(7,11888,2,max_states=1,timeout_seconds=1)
    assert limit['status']=='unknown' and 'expectedLargerRankCredit' not in limit
    audit=dict(scope='Actual rank traffic equals one greedy-matching alternating difference '
                     'path. Globally active colors yield exact current-state DP; no constant recourse bound.',
               leanVerified=False,ordinaryAdjacentThresholdWordHistories=numericcases,
               exactGatePathMatchingChecks=counters['gatePathChecks'],
               noEligibleProcessedColorChecks=counters['processedColorEligibilityChecks'],
               allSmallRankEntryStates=states,allSmallRankWordHistories=wordhistories,
               exactConditionalPrefixFutureLaws=conditional,
               repeatedStateDifferentHistoryAgreements=sharedhistories,
               allParameterLinearRecourseWitnessChecks=linear_recourses,
               exactSelectedDPLaboratoryReports=exact_reports,excludedUnknownReports=unknown_reports,
               explicitLimitUnknownChecked=True,
               note='All-H sensitivity expectation and whole-word minimax remain open; larger masks are diagnostics only.')
    Path('scratch-root-greedy-matching-rank-sensitivity-state-compression-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(audit,ensure_ascii=False))


if __name__=='__main__':main()
