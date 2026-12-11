"""Exact finite diagnostics for shared creation-time Green sums."""
import argparse
import json
import math
from pathlib import Path
import time


def gaps(n, family):
    if family == 'pratt':
        out = set()
        a = 1
        while a < n:
            b = a
            while b < n:
                out.add(b)
                b *= 3
            a *= 2
        return sorted(out, reverse=True)
    if family == 'hibbard':
        return sorted({(1 << j)-1 for j in range(1, n.bit_length()+1)
                       if (1 << j)-1 < n}, reverse=True)
    out = set()
    for j in range(n.bit_length()+1):
        for g in ((1 << j)-1, 3*(1 << j)-1, (1 << j)+1, 1 << j):
            if 0 < g < n:
                out.add(g)
    return sorted(out, reverse=True)


def diagnose(n, family, actual=True):
    word = gaps(n, family)
    S = bytearray(n)
    S[0] = 1
    birth = [len(word)+1]*n
    birth[0] = 0
    green = []
    for t, h in enumerate(word, 1):
        prefix = [0]*h
        gamma = 0
        for u in range(n):
            r = u % h
            if not S[u]:
                gamma += prefix[r]
            else:
                prefix[r] += 1
        nxt = S[:]
        for u in range(h, n):
            if nxt[u-h]:
                nxt[u] = 1
        new = 0
        for u in range(n):
            if nxt[u] and not S[u]:
                birth[u] = t
                new += 1
        green.append((h, gamma, new))
        S = nxt
    assert sum(g for _,g,_ in green) <= n*(n-1)//2
    row = dict(D=n, family=family, passes=len(word), sum_green=sum(g for _,g,_ in green),
               max_green=max(g for _,g,_ in green),
               green_over_Dlog2D=sum(g for _,g,_ in green)/(n*math.log2(n)),
               max_over_Dlog2D=max(g for _,g,_ in green)/(n*math.log2(n)))
    if actual:
        order = sorted(range(n), key=lambda i:(birth[n-1-i],i))
        x = [0]*n
        for rank, pos in enumerate(order):
            x[pos] = rank
        costs = []
        for h, gamma, _ in green:
            moves = 0
            for end in range(h,n):
                value = x[end]
                pos = end
                while pos >= h and x[pos-h] > value:
                    x[pos] = x[pos-h]
                    pos -= h
                    moves += 1
                x[pos] = value
            assert moves >= gamma, (n,family,h,moves,gamma)
            costs.append(moves)
        assert x == list(range(n))
        row['birth_actual_total'] = sum(costs)
        row['actual_over_Dlog2D'] = sum(costs)/(n*math.log2(n))
        row['actual_minus_green'] = sum(costs)-row['sum_green']
    return row


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--min-k',type=int,default=6)
    p.add_argument('--max-k',type=int,default=12)
    p.add_argument('--no-actual',action='store_true')
    p.add_argument('--out',default='scratch-agent-shared-birth-green-diagnostics-61.json')
    args=p.parse_args();rows=[]
    for k in range(args.min_k,args.max_k+1):
        for family in ('pratt','hibbard','union'):
            start=time.monotonic()
            row=diagnose(1 << k,family,not args.no_actual)
            row['seconds']=round(time.monotonic()-start,3)
            rows.append(row)
            print(json.dumps(row),flush=True)
    Path(args.out).write_text(json.dumps(rows,indent=2),encoding='utf-8')


if __name__=='__main__':
    main()
