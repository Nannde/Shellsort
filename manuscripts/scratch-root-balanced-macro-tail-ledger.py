"""Same-input actual tail and actual remaining-word ledger; finite analysis.

Uses the separately audited chain-cost implementation read-only.
"""
from pathlib import Path
import json
from verify_root_balanced_macro_drift_probe import word,sorted_pass,tail


def main():
    original=json.loads(Path('scratch-root-balanced-macro-drift-probe.json').read_text())
    rows=[]
    for source in original:
        if source['H'] not in [10,13,14]:continue
        n=source['n'];t=source['t'];q=n//2-1
        f=[2,0,8,1,12,4,3,6];h=[7,11,9,10,13,14,5,15]
        cur=[g*t+a for groups in [f,h] for a in range(t) for g in groups]
        gaps,_,_=word(n);stages=[];cumW=cumC=0;previous=tail(cur);targetIndex=None
        for index,(g,oldstage) in enumerate(zip(gaps,source['stages'])):
            after,w,c=sorted_pass(cur,g);newtail=tail(after)
            assert (w,c)==(oldstage['moves'],oldstage['comparisons'])
            cumW+=w;cumC+=c
            stages.append(dict(index=index,gap=g,moves=w,comparisons=c,tailBefore=previous,
                               tailAfter=newtail,tailDrift=newtail-previous,
                               remainingActualMoves=source['wholeMoves']-cumW,
                               remainingActualComparisons=source['wholeComparisons']-cumC))
            if g==q:targetIndex=index
            cur=after;previous=newtail
        assert cur==list(range(n)) and cumW==source['wholeMoves']
        target=stages[targetIndex];repair=None
        for j in range(targetIndex+1,len(stages)):
            if stages[j]['tailAfter']<=target['tailBefore']:
                block=stages[targetIndex:j+1]
                repair=dict(endGap=stages[j]['gap'],passes=len(block),
                            blockMoves=sum(z['moves'] for z in block),
                            blockComparisons=sum(z['comparisons'] for z in block),
                            netTailDrift=stages[j]['tailAfter']-target['tailBefore'])
                break
        largestDrops=sorted(stages[targetIndex+1:],key=lambda r:r['tailDrift'])[:3]
        row=dict(H=source['H'],n=n,target=target,firstTailRepair=repair,
                 largestLaterDrops=largestDrops,stages=stages)
        rows.append(row)
        Path('scratch-root-balanced-macro-tail-ledger.json').write_text(json.dumps(rows,indent=2),encoding='utf-8')
        print(json.dumps({key:row[key] for key in ['H','n','target','firstTailRepair','largestLaterDrops']}),flush=True)


if __name__=='__main__':main()
