from pathlib import Path
import importlib.util,json
from fractions import Fraction as F
s=importlib.util.spec_from_file_location("rot",Path(__file__).with_name("scratch-route-word-selection-rotation.py"));r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
from scratch_root_rank_block_cycle_envelope import graph_at_modulus
from scratch_root_general_joint_rank_energy import joint_rank_graph
out={"covariant_move_graphs":0,"original_move_edges":0,"signed_graphs":0,"original_signed_edges":0,"lifted_exact_cycle_prices":0}
for q in range(2,9):
 for w in ((1,),(3,2,1),(q+2,q-1,1)):
  G=graph_at_modulus((q,q+1),w,max_states=15000,max_work=100000000)
  Q=r.quotient(G);assert len(G["states"])==q*len(Q["states"])
  out["covariant_move_graphs"]+=1;out["original_move_edges"]+=len(G["edges"])
  if w==(3,2,1):
   C=r.certify_quotient_cycle(G,Q,max_cycle_work=50000000,max_cells=5000000)
   assert C["status"]=="exact";rho=F(C["mean"]);h=C["full_potential"]
   assert all(f<=rho+h[v]-h[u] for u,v,k,f in G["edges"])
   out["lifted_exact_cycle_prices"]+=1
for q in range(2,7):
 for terms in (((0,2,1),(1,3,-2),(2,5,3)),((0,7,-3),(2,2,-5))):
  G=joint_rank_graph((q,q+1),(3,1),terms,modulus=q,max_states=1000,max_work=100000000)
  Q=r.quotient(G);out["signed_graphs"]+=1;out["original_signed_edges"]+=len(G["edges"])
  C=r.certify_quotient_cycle(G,Q,max_cycle_work=50000000,max_cells=5000000)
  assert C["status"]=="exact";out["lifted_exact_cycle_prices"]+=1
try:
 r.quotient(dict(status="exact",comparison_coefficient=1,comparison_prefix_cap=1))
except ValueError:out["comparison_phase_rejections"]=1
else:raise AssertionError("comparison phase accepted")
out["status"]="PASS";Path(__file__).with_name("scratch-route-word-selection-rotation-audit.json").write_text(json.dumps(out,indent=2));print(json.dumps(out))
