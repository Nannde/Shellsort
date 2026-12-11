"""Independent residue Dijkstra replay, no registered verifier imports."""
from heapq import heappop,heappush
from pathlib import Path
import json
from scratch_root_oct27_interleaved_geometric_acquisition import construct


def apery(H,coins):
    infinity=10**50;w=[infinity]*H;w[0]=0;queue=[(0,0)]
    while queue:
        a,r=heappop(queue)
        if w[r]!=a:continue
        for coin in coins:
            v=a+coin;s=v%H
            if v<w[s]:w[s]=v;heappush(queue,(v,s))
    assert max(w)<infinity
    return w


def main():
    cases=passes=minimal=0
    for h in range(3,10):
        for t in sorted({3,min(h,max(3,h.bit_length()))}):
            for k in sorted({0,min(h,h.bit_length()),min(h,2*h.bit_length())}):
                result=construct(h,t,1,k);H=1<<h;coins=[H,H+1]
                w=apery(H,coins)
                assert w==[r*(H+1) for r in range(H)]
                for index,g in enumerate(result['word']):
                    assert g<w[g%H]
                    assert 2*g>=w[2*g%H] and 3*g>=w[3*g%H]
                    if index>=result['preseed_passes']:
                        smaller=g-H
                        assert smaller<=0 or 2*smaller<w[2*smaller%H] or 3*smaller<w[3*smaller%H]
                        minimal+=1
                    coins.append(g);w=apery(H,coins);passes+=1
                assert w==result['apery'];cases+=1
    out={'cases':cases,'independent_parent_replays':passes,'minimal_requested_residue_checks':minimal,
         'scope':'Independent exact arithmetic of genuinely paid candidate words, not output exponent extrapolation.'}
    Path(__file__).with_name('scratch-root-oct27-interleaved-geometric-acquisition-audit.json').write_text(json.dumps(out,indent=2),encoding='utf8')
    print(json.dumps(out),flush=True)


if __name__=='__main__':main()
