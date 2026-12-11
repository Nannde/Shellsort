"""Exact rational certificate for a complete OP direct word on Fix(8,9).
Imports only pure functions; no registered verifier main is run.
"""
import importlib.util
from pathlib import Path
from fractions import Fraction as F
import json
import hashlib
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix


def module(name,path):
    spec=importlib.util.spec_from_file_location(name,path)
    obj=importlib.util.module_from_spec(spec);spec.loader.exec_module(obj)
    return obj


def main():
    oldpath=Path('verify_root_residue_congestion_potential.py')
    oldhash=hashlib.sha256(oldpath.read_bytes()).hexdigest()
    graph=module('read_only_registered_rank_map',str(oldpath))
    op=module('new_op_constructor','scratch-agent-oct27-global-build-odd-parent-geometric-package.py')
    program=op.construct(3,3);word=[item[0] for item in program['modules']]
    states,edges=graph.graph(8,9,word)
    matrix=lil_matrix((len(states)+1,len(edges)))
    for j,(u,v,r,w) in enumerate(edges):
        matrix[u,j]+=1;matrix[v,j]-=1;matrix[-1,j]=1
    rhs=np.zeros(len(states)+1);rhs[-1]=1
    result=linprog(-np.array([w for u,v,r,w in edges]),A_eq=matrix.tocsr(),b_eq=rhs,bounds=(0,None),method='highs')
    assert result.success
    rate=F(float(-result.fun)).limit_denominator(10**6)
    potential=[F(float(v)).limit_denominator(10**6) for v in result.eqlin.marginals[:-1]]
    flow=[F(float(v)).limit_denominator(10**6) for v in result.x]
    assert all(rate+potential[v]-potential[u]>=w for u,v,r,w in edges)
    assert all(v>=0 for v in flow) and sum(flow)==1
    balance=[F(0)]*len(states)
    for amount,(u,v,r,w) in zip(flow,edges):balance[u]+=amount;balance[v]-=amount
    assert not any(balance)
    assert sum(amount*w for amount,(_,_,_,w) in zip(flow,edges))==rate
    corrections=[]
    for rem in range(8):
        terminal=graph.normalize(tuple(int(i<rem) for i in range(8)))
        corrections.append(str(potential[states.index(terminal)]-potential[0]))
    out={'status':'exact','H':8,'word':word,'states':len(states),'edges':len(edges),
         'rate':str(rate),'terminal_corrections':corrections,'source_sha256':oldhash,
         'potentials':[{'state':a,'value':str(v)} for a,v in zip(states,potential)],
         'flow':[{'u':u,'v':v,'rank_residue':r,'fee':w,'amount':str(z)} for z,(u,v,r,w) in zip(flow,edges) if z],
         'scope':'Exact finite normalized graph certificate for the entire direct word; not an asymptotic result in H and not a second global all-size proof.'}
    assert hashlib.sha256(oldpath.read_bytes()).hexdigest()==oldhash
    Path(__file__).with_name('scratch-root-oct27-odd-parent-rank-certificate.json').write_text(json.dumps(out,indent=2),encoding='utf8')
    print(json.dumps({k:v for k,v in out.items() if k not in ('potentials','flow')}),flush=True)


if __name__=='__main__':main()
