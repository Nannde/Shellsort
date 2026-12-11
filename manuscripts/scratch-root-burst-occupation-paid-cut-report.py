"""Split exact actual periodic fees at a uniformly certified §343 tail cut.

No trajectory is restarted. Tail certificate does not certify prefix cost.
"""
from fractions import Fraction as F
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parent


def certified_tail(n,m,word):
    b=m.bit_length()-1
    anchors={q for j in range(1,b) for q in [1<<j,(1<<j)-1]}
    cut=word.index(m-1)+1
    total=2*sum(n*((1<<j)-1)//2 for j in range(1,b))
    for q in word[cut:]:
        if q in anchors:
            continue
        s=1<<q.bit_length()
        total+=n*(((s-1)*(s-2)-1)//q)//2
    return cut,total


def main():
    source=json.loads((ROOT/'scratch-root-burst-actual-band-occupation-probe.json').read_text())
    output=[]
    for c in source:
        n=1<<c['H'];d=c['d'];word=list(map(int,c['word']))
        whole_scans=sum(n-q for q in word)
        affordable=[]
        for b in range(1,c['H']):
            m=1<<b
            cut,upper=certified_tail(n,m,word)
            if upper<=whole_scans:
                affordable.append((m,cut,upper))
        m,cut,upper=max(affordable)
        stages=sorted((s for band in c['bands'] for s in band['stages']),key=lambda s:s['index'])
        assert [s['index'] for s in stages]==list(range(len(word)))
        prefix=sum(int(s['moves']) for s in stages[:cut])
        tail=sum(int(s['moves']) for s in stages[cut:])
        whole=prefix+tail
        assert F(whole,d)==F(c['periodicMovesPerN'])
        prefix_tv=sum(F(s['rowTVDensity']) for s in stages[:cut])
        assert F(prefix,d)<=cut+prefix_tv
        # Periodic source density is bounded by the analytic all-length cap:
        # protected finite realizations and a limit in their length justify it.
        assert F(tail,d)<=F(upper,n)
        prefix_bands=[b for b in c['bands'] if b['startIndex']+b['passes']<=cut]
        tail_bands=[b for b in c['bands'] if b['startIndex']>=cut]
        partial=[b for b in c['bands'] if b not in prefix_bands and b not in tail_bands]
        row=dict(kind=c['kind'],name=c['name'],H=c['H'],d=d,m=m,cut=cut,
                 prefixPasses=cut,tailPasses=len(word)-cut,
                 actualPrefixMovesPerN=str(F(prefix,d)),actualTailMovesPerN=str(F(tail,d)),
                 prefixCostFraction=str(F(prefix,whole)),certifiedTailMovesPerN=str(F(upper,n)),
                 actualPrefixRankTVDensity=str(prefix_tv),
                 prefixRankTVToWholeScans=str(prefix_tv/F(whole_scans,n)),
                 completePrefixBandReturnPerN=str(sum(F(b['returnOccupationPerN']) for b in prefix_bands)),
                 completeTailBandReturnPerN=str(sum(F(b['returnOccupationPerN']) for b in tail_bands)),
                 partialBands=[b['m'] for b in partial],
                 scope='Actual source fees split on one history; tail upper uniform, prefix values source-specific.')
        output.append(row)
        print(json.dumps(row),flush=True)
    (ROOT/'scratch-root-burst-occupation-paid-cut-report.json').write_text(
        json.dumps(output,indent=2),encoding='utf-8')


if __name__=='__main__':main()
