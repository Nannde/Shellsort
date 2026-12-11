"""Driver for exact one-band random-word rank-path optimization.

UNREGISTERED finite evidence; builds all order rewards first, then optimizes
ONE shared input rank path. No max/expectation interchange.
"""
from pathlib import Path
from fractions import Fraction
from math import comb
import subprocess
import json


def main():
    exe=Path('scratch-root-random-macroband-exact-rank-dp.exe').resolve();rows=[]
    for H in range(1,8):
        result=subprocess.run([str(exe),str(H)],capture_output=True,text=True,check=True)
        row=json.loads(result.stdout);mean=Fraction(row['exactMaxInputSumWordMoves'],row['wordCount'])
        if H%2==0:
            k=H//2;sortedmax=(4*k+1)*(1-Fraction(comb(2*k,k),4**k))
        else:
            k=(H-1)//2;sortedmax=4*k+3-(4*k+2)*Fraction(comb(2*k,k),4**k)
        row.update(exactMaxInputWordExpectation=str(mean),sortedHalfEnvelopeFrom198=str(sortedmax),
                   equalsSortedHalfEnvelope=mean==sortedmax)
        rows.append(row)
        Path('scratch-root-random-macroband-exact-rank-dp.json').write_text(json.dumps(
            dict(scope='Finite exact one-macroband common rank-path optimization. '
                       'No all-H linear expectation theorem or complete-word bound.',rows=rows),
            indent=2),encoding='utf-8')
        print(json.dumps(row),flush=True)


if __name__=='__main__':main()
