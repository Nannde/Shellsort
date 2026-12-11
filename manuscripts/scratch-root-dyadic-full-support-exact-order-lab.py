"""UNREGISTERED exact finite band-order experiment, saved incrementally.

ALL ordinary inputs and ALL band orders through N9. No all-N theorem.
"""
from pathlib import Path
import subprocess
import json


def main():
    exe=Path('scratch-root-dyadic-full-support-exact-order-lab.exe').resolve();rows=[]
    for N in range(2,10):
        result=subprocess.run([str(exe),str(N)],capture_output=True,text=True,check=True)
        data=json.loads(result.stdout);reports=data['rows']
        for row in reports:
            assert sorted(row['word'])==list(range(1,N)) and row['word'][-1]==1
            assert row['maxComparisons']>=N*(N-1)//2
            assert row['sumComparisons']>=row['inputPermutations']*N*(N-1)//2
        value=min(r['maxMoves'] for r in reports)
        best=[r for r in reports if r['maxMoves']==value]
        data['summary']=dict(wordCount=len(reports),exactMinimaxWithinBandOrders=value,
                             numberBestWords=len(best),oneBest=best[0],
                             largestWordWorstMoves=max(r['maxMoves'] for r in reports))
        rows.append(data)
        Path('scratch-root-dyadic-full-support-exact-order-lab.json').write_text(json.dumps(
            dict(scope='Exact finite full-support descending-dyadic-band order family. '
                       'No unrestricted schedule optimum/all-N bound or average-total-time candidate.',
                 rows=rows),indent=2),encoding='utf-8')
        print(json.dumps(dict(N=N,**data['summary'])),flush=True)


if __name__=='__main__':main()
