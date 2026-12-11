"""A separate exact probe of genuinely paid high-valuation preprocessing."""
import json
from pathlib import Path
from random import Random
from scratch_root_oct27_interleaved_geometric_acquisition import construct,verify


def main():
    rows=[];checks=[];rng=Random(271033)
    for h in (6,8,10,12,14,16):
        t=min(h,max(3,h.bit_length()))
        for k in (0,min(h,h.bit_length()),min(h,2*h.bit_length())):
            x=construct(h,t,1,k);end=x['rows'][-1]
            row={key:x[key] for key in ('h','t','preseed_levels','preseed_passes','nominal_rows')}
            row.update({key:end[key] for key in ('passes','conductor','four_variance','basis')})
            rows.append(row)
            if h==6:checks.append({'levels':k,**verify(x,rng)})
            print(json.dumps(row),flush=True)
    Path(__file__).with_name('scratch-root-oct27-partial-preseed-probe-lab.json').write_text(json.dumps({'rows':rows,'literal_checks':checks,'scope':'Paid high-level seeds followed by exact interleaved matching acquisitions; finite diagnostics only.'},indent=2),encoding='utf8')
    print(json.dumps({'literal_checks':checks}),flush=True)


if __name__=='__main__':main()
