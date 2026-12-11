from diagnose_agent_pratt_recursive_old_pool_61 import orbit
from verify_agent_pratt_terminal_component_stock_61 import green_wire_graph
from verify_agent_pratt_static_eligible_inventory_61 import pratt_word

for h in sorted(set(pratt_word(1025))-{1}):
    d=orbit(h);ph,f=green_wire_graph(d)
    backwards=[]
    for s in d['snapshots']:
        wire=ph[s['q']]['wire']
        for e in s['events']:
            if not e['green'] and f[wire[e['u']]]>f[wire[e['v']]]:
                e=dict(e);e['width']=f[wire[e['u']]]-f[wire[e['v']]]
                backwards.append(e)
    if backwards:
        maximum=max(e['width'] for e in backwards)
        print(h,len(backwards),maximum,maximum>=h,flush=True)
        if maximum>=h:
            print(next(e for e in backwards if e['width']>=h),flush=True)
            break
