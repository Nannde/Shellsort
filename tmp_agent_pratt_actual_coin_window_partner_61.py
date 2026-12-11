from diagnose_agent_pratt_recursive_old_pool_61 import orbit
from verify_agent_pratt_terminal_component_stock_61 import green_wire_graph

def check(h):
    data=orbit(h);phases,f=green_wire_graph(data)
    wire=dict(data['input']);windows={r:[] for r in range(h)};initial={r:p for p,r in wire.items()};rank_at=dict(data['input'])
    for snap in data['snapshots']:
        q=snap['q']
        for e in snap['events']:
            if e['green']:
                i,j=wire[e['u']],wire[e['v']]
                windows[i]=[];windows[j]=[]
                wire[e['u']],wire[e['v']]=wire[e['v']],wire[e['u']]
                rank_at[e['u']],rank_at[e['v']]=rank_at[e['v']],rank_at[e['u']]
        for e in snap['events']:
            if not e['green']:
                i,j=wire[e['u']],wire[e['v']]
                for w,before,after,partner in ((i,e['a'],e['b'],j),(j,e['b'],e['a'],i)):
                    history=windows[w]
                    history.append((q,before,after,partner,e['u'],e['v']))
                    if len(history)>=2:
                        a,b=history[-2:]
                        if (a[2]-a[1])*(b[2]-b[1])<0:
                            return dict(h=h,wire=w,initial_position=initial[w],final_position=f[w],window_history=list(history))
                rank_at[e['u']],rank_at[e['v']]=rank_at[e['v']],rank_at[e['u']]
    return None

if __name__=='__main__':
    for h in (243,729,1024,2187,6561):print(check(h),flush=True)
