"""Exact ordinary counterexample to transferring a GS charge to q-s."""
from pathlib import Path
import json


STATE = [100,93,87,81,75,69,63,57,51,45,39,33,27,21,16,12,9,6,3,1,0,
         108,102,95,89,83,77,71,65,59,53,47,41,35,29,23,18,14,10,7,4,2,
         116,110,104,97,91,85,79,73,67,61,55,49,43,37,31,25,20,15,11,8,5,
         123,118,112,106,99,101,94,88,82,76,70,64,58,52,46,40,34,28,22,17,13,
         128,125,120,114,107,109,103,96,90,84,78,72,66,60,54,48,42,36,30,24,19,
         131,129,126,121,115,117,111,105,98,92,86,80,74,68,62,56,50,44,38,32,26,
         133,132,130,127,122,124,119,113]


def stock(a, q):
    return sum(max(0,a[i]-a[i+q]) for i in range(len(a)-q))


def held(a,g):
    return all(a[i]<a[i+g] for i in range(max(0,len(a)-g)))


def main():
    assert sorted(STATE) == list(range(134))
    q, s, large_q, gap = 2, 21, 23, 45
    oldorders = [s,gap-large_q,gap+large_q]
    assert oldorders == [21,22,68]
    assert all(held(STATE,g) for g in oldorders)
    output = STATE[:]
    moves = comparisons = scans = 0
    events = []
    for i in range(gap,len(output)):
        scans += 1
        j = i
        while j>=gap:
            comparisons += 1
            if output[j-gap] <= output[j]:
                break
            events.append(dict(left=j-gap,right=j,high=output[j-gap],low=output[j]))
            output[j-gap],output[j] = output[j],output[j-gap]
            moves += 1
            j -= gap
    before,after = stock(STATE,q),stock(output,q)
    large_before,large_after = stock(STATE,large_q),stock(output,large_q)
    assert moves == 39 and before-after == 30 and moves>before-after
    assert moves <= large_before-large_after
    assert all(held(output,g) for g in oldorders+[gap])
    result=dict(scope='route boundary only: held center difference does not transfer strict GS price',
                n=len(STATE),q=q,s=s,large_q=large_q,gap=gap,entry=STATE,output=output,
                actually_held_orders=oldorders,moves=moves,comparisons=comparisons,scans=scans,
                small_stock_before=before,small_stock_after=after,small_drop=before-after,
                valid_large_stock_before=large_before,valid_large_stock_after=large_after,
                valid_large_drop=large_before-large_after,events=events)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
    print(json.dumps({k:v for k,v in result.items() if k not in ('entry','output','events')}))


if __name__ == '__main__':
    main()
