"""Actual correlated pushforward law; exact counts expose an unpriced export."""
from itertools import product
from importlib.util import spec_from_file_location,module_from_spec
from collections import Counter
from pathlib import Path
from math import log2
from fractions import Fraction
import json
s=spec_from_file_location('odd','scratch-agent-oct27-joint-geometry-odd-base-orbits.py');o=module_from_spec(s);s.loader.exec_module(o)
def entropy(c):
 n=sum(c.values());return log2(n)-sum(v*log2(v) for v in c.values())/n

def normalize(v):return tuple(x-v[0] for x in v)
def main():
 rows=[]
 for K,word in ((3,[5,3,10,10,5,2,9,1]),(4,[11,25,5,3,30,4,14,21,30,1]),(5,[35,3,15,24,56,1])):
  q=1<<K;law=Counter()
  for E in product(*(range(1<<max(0,K-j-1)) for j in range(K))):law[normalize(o.raw_from_coeff(K,0,[(1<<j)*(2*E[j]+1) for j in range(K)]))]+=1
  total=sum(law.values());events=[]
  for g in word:
   before=law;new=Counter();moves=0
   for v,count in law.items():
    z,w=o.infinite_pass(v,g);new[normalize(z)]+=count;moves+=count*w
   mean=Fraction(moves,total*q);loss=entropy(before)-entropy(new)
   events.append(dict(g=g,exact_mean_moves_per_site=[mean.numerator,mean.denominator],before_multiplicity_histogram=dict(Counter(before.values())),after_multiplicity_histogram=dict(Counter(new.values())),before_entropy=entropy(before),after_entropy=entropy(new),entropy_loss=loss,loss_over_one_plus_fee=loss/(1+float(mean))))
   law=new
  assert len(law)==1
  rows.append(dict(K=K,q=q,original_parameter_count=total,word=word,events=events))
 Path('scratch-agent-oct27-joint-geometry-correlated-entropy-export-audit.json').write_text(json.dumps(dict(scope='Exact actual periodic pushforwards of one fixed independent-digit original law. Entropies are descriptive floating evaluations of saved exact integer count histograms; no asymptotic lower inferred.',rows=rows),indent=2),encoding='utf-8')
 print(json.dumps([dict(K=r['K'],last=r['events'][-1]) for r in rows]))
if __name__=='__main__':main()
