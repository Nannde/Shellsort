import json
rows=json.load(open('scratch-route-inverse-pressure-pair-enclosure.json'))
for row in rows:
 bypair={}
 for r in row['repeats']:bypair.setdefault(tuple(r['pair']),[]).append(r)
 vals=[]
 for pair,es in bypair.items():
  u={}
  for e in es:u[tuple(e['enclosing'])]=1
  union=max(e['enclosing'][1]for e in es)-min(e['enclosing'][0]for e in es)
  vals.append((len(es),pair,union,len(u),[(e['t0'],e['t1'],e['enclosing'])for e in es]))
 print(row['n'],sorted(vals,reverse=True)[:2])
