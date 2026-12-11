from pathlib import Path
import importlib.util,json,random
s=importlib.util.spec_from_file_location("under",Path(__file__).with_name("scratch-route-word-selection-underload.py"));u=importlib.util.module_from_spec(s);s.loader.exec_module(u)
from scratch_root_rank_block_cycle_envelope import graph_at_modulus
from scratch_root_anchored_rank_transfer import _edge_fee,_ideal
out={"literal_matching_edges":0,"wholeword_markers":0,"binary_swap_derivatives":0}
def literal(a,r,g):
 q=len(a);B={i+q*j for i in range(q) for j in range(a[i])};p=r+q*a[r]
 I={v-g for v in B if v>=g and v-g not in B}
 assert not any(v+2*g in B and v not in B for v in range(max(B,default=0)+1))
 Bout=(B|I)-{v+g for v in I}
 count=[0]*q
 for v in Bout:count[v%q]+=1
 if p-g>=0 and p-g not in B:newp=p-g
 elif p+g in B:newp=p+g
 else:newp=p
 k=min(count);aout=tuple(v-k for v in count)
 return aout,newp%q,len(I)
for q in range(2,8):
 G=graph_at_modulus((q,q+1),(),max_states=4000,max_work=100000000)
 c=q*(q-1)
 for a in G["states"]:
  for r in range(q):
   raw=tuple(v+int(i==r) for i,v in enumerate(a))
   if not _ideal(raw,(q,q+1)):continue
   for g in range(max(1,c//2),c+q):
    z=u.underload_pass(a,r,g);b,rr,A=literal(a,r,g)
    assert (z["state"],z["residue"],z["binary_swaps"])==(b,rr,A)
    assert z["moves"]==_edge_fee(a,r,(g,))[0]
    rawA=literal(raw,0,g)[2] # Binary swap count independent of dummy marker validity.
    assert rawA-A==z["signed_binary_derivative"]
    out["literal_matching_edges"]+=1;out["binary_swap_derivatives"]+=1
 rng=random.Random(q)
 for _ in range(100):
  ei=rng.choice(G["edges"]);a=G["states"][ei[0]];r=ei[2]
  word=tuple(rng.randrange(max(1,c//2),c+q) for _ in range(8));fee=0
  for g in word:
   z=u.underload_pass(a,r,g);fee+=z["moves"];a=z["state"];r=z["residue"]
  assert fee==_edge_fee(G["states"][ei[0]],ei[2],word)[0]
  out["wholeword_markers"]+=1
out["status"]="PASS";Path(__file__).with_name("scratch-route-word-selection-underload-audit.json").write_text(json.dumps(out,indent=2));print(json.dumps(out))
