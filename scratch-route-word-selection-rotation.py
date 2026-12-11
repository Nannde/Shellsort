"""Exact physical-LOW cyclic quotient of retained whole-word rank graphs.
Comparison fields with an absolute-prefix phase are deliberately excluded.
"""

def rotate(a):
 b=(a[-1]+1,)+tuple(a[:-1]);c=min(b)
 return tuple(x-c for x in b)

def canonical(a):
 q=len(a);b=tuple(a)
 for _ in range((-sum(a))%q):b=rotate(b)
 assert sum(b)%q==0
 return b

def quotient(graph):
 if graph.get("status")!="exact":return dict(status="UNKNOWN",reason="exact graph required")
 if graph.get("comparison_prefix_cap",0) or graph.get("comparison_coefficient",0):
  raise ValueError("absolute comparison phase is not rotation invariant")
 states=graph.get("normalized_states",graph["states"]);q=graph["q"]
 if any(len(a)!=q or min(a)!=0 for a in states):raise ValueError("normalized count states required")
 index={tuple(a):u for u,a in enumerate(states)}
 reps=sorted(set(canonical(a) for a in states));repindex={a:i for i,a in enumerate(reps)}
 projection=[repindex[canonical(a)] for a in states]
 edgeindex={(u,r):(v,w) for u,v,r,w in graph["edges"]}
 for u,a in enumerate(states):
  b=rotate(a);uu=index[b]
  for r in range(q):
   if (u,r) not in edgeindex:continue
   v,w=edgeindex[(u,r)];vv,ww=edgeindex[(uu,(r+1)%q)]
   assert states[vv]==rotate(states[v]) and ww==w
 assert len(states)==q*len(reps)
 edges=[]
 for i,a in enumerate(reps):
  u=index[a]
  for r in range(q):
   if (u,r) in edgeindex:
    v,w=edgeindex[(u,r)];edges.append((i,projection[v],r,w))
 return dict(status="exact",q=q,states=reps,edges=edges,
             original_to_quotient=projection,original_vertex_count=len(states),
             start=projection[graph["start"]],objective=graph.get("objective"),
             scope="EXACT cyclic quotient with checked full edge covariance")

def lift_dual(original,small,potential,price):
 if len(potential)!=len(small["states"]):raise ValueError("dual size")
 h=[potential[i] for i in small["original_to_quotient"]]
 if not all(w<=price+h[v]-h[u] for u,v,r,w in original["edges"]):
  return dict(status="REJECTED",potential=None)
 return dict(status="EXACT_FULL_ALL_EDGE_DUAL",potential=h,price=price)


def certify_quotient_cycle(original,small,**limits):
 from fractions import Fraction
 from scratch_root_anchored_rank_transfer import certify_cycle_price
 # The quotient has no original rank-time phase. A quotient cycle can have
 # arbitrary length; physical closed lifting is checked through the dual.
 abstract=dict(small,q=1)
 cert=certify_cycle_price(abstract,**limits)
 if cert.get("status")!="exact":return cert
 rho=Fraction(cert["mean"]);den=rho.denominator
 potential=[Fraction(x,den) for x in cert["potentialScaled"]]
 lift=lift_dual(original,small,potential,rho)
 assert lift["status"]=="EXACT_FULL_ALL_EDGE_DUAL"
 return dict(cert,full_potential=lift["potential"],
             scope="EXACT quotient cycle mean with lifted original ALL-edge dual")
