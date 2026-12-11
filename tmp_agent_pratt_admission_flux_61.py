from diagnose_agent_pratt_recursive_old_pool_61 import orbit

def inv(ranks,positions):
    return sum(positions[a]>positions[b] for a in ranks for b in ranks if a<b)

def tally(h):
    d=orbit(h); I=IP=IN=B=D=0
    for snap in d['snapshots']:
        q=snap['q'];before=snap['before'];after=snap['after'];z=dict(before)
        for e in snap['events']:
            if e['green']:
                z[e['a']],z[e['b']]=z[e['b']],z[e['a']]
        for n in d['nodes']:
            if q<=n['cut']:continue
            old=[n['rank_lo']]
            for g,ch in n['children'].items():
                if g>q:
                    child=d['nodes'][ch]
                    old.extend(range(child['rank_lo'],child['rank_hi']))
            ii=inv(old,z)-inv(old,before)
            I+=ii;IP+=max(ii,0);IN+=min(ii,0)
            D+=inv(old,z)-inv(old,after)
            if q in n['children']:
                ch=d['nodes'][n['children'][q]]
                B+=sum(after[r]<after[s] for r in range(ch['rank_lo'],ch['rank_hi']) for s in old)
    final=inv(range(h),d['snapshots'][-1]['after'])
    assert D==I+B-final
    return dict(h=h,C=d['certificate'],E=sum(not e['green'] for e in d['swaps']),I=I,IP=IP,IN=IN,B=B,D=D,final=final)

if __name__=='__main__':
    for h in (8,16,32,64,128,243,256,512):print(tally(h),flush=True)
