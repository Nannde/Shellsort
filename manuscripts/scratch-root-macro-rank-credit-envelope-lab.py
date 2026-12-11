"""Bounded marginal rank-credit diagnostics. NEVER sum maxima as an attained cost."""
from pathlib import Path
from fractions import Fraction
import subprocess
import json


def main():
    exe=Path('scratch-root-macro-rank-credit-envelope-lab.exe').resolve();rows=[]
    for H in range(1,8):
        out=subprocess.run([str(exe),str(H)],capture_output=True,text=True,check=True)
        row=json.loads(out.stdout)
        for item in row['rows']:item['maxExpectedCredit']=str(Fraction(item['maxCreditSum'],row['wordCount']))
        row['largestMarginalExpectedCredit']=str(max(Fraction(r['maxCreditSum'],row['wordCount']) for r in row['rows']))
        rows.append(row)
        Path('scratch-root-macro-rank-credit-envelope-lab.json').write_text(json.dumps(
            dict(scope='Finite marked-rank marginal upper diagnostics ONLY; no all-H '
                       'constant, compatible sum, or uniform-input expectation theorem.',rows=rows),indent=2),encoding='utf-8')
        print(json.dumps(dict(H=H,maxMarginal=row['largestMarginalExpectedCredit'],
                             rankEnvelopes=[r['maxExpectedCredit'] for r in row['rows']])),flush=True)


if __name__=='__main__':main()
