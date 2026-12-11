"""Finite positive-integer certificates for the proved half-power reduction.

Writes only new unregistered oct26 output when explicitly run. No old
verifier or audit is imported. The all-r tail is analytic in the note.
"""
import json
from math import gcd
from pathlib import Path
from scratch_root_oct26_smooth_biased_priority import split,word


def certificate(limit=4096):
    generators=[h for h in range(1,limit) if split(h)[1] in (1,5,11)]
    result=[]
    for r in range(1,limit):
        if gcd(r,6)!=1 or r in (1,5,11):continue
        coins=[h for h in generators if h<r and split(h)[0]**2*split(h)[1]>r]
        previous=[None]*(r+1);previous[0]=0
        for h in coins:
            for j in range(h,r+1):
                if previous[j] is None and previous[j-h] is not None:previous[j]=h
        assert previous[r] is not None,r
        j=r;terms=[]
        while j:
            h=previous[j];terms.append(h);j-=h
        assert sum(terms)==r
        assert all(h<r and split(h)[0]**2*split(h)[1]>r for h in terms)
        result.append({'r':r,'terms':terms})
    return result


if __name__=='__main__':
    cert=certificate()
    out=Path(__file__).with_name('scratch-root-oct26-half-priority-core-certificate.json')
    out.write_text(json.dumps({'scope':'finite arithmetic identities; analytic tail in note',
                               'exclusive_limit':4096,'identities':cert},indent=2),encoding='utf-8')
    print(json.dumps({'identities':len(cert),'all_positive':True,'exclusive_limit':4096}),flush=True)
