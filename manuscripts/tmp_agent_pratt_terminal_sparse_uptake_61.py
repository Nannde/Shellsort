from pathlib import Path

source=Path('tmp_agent_pratt_terminal_birth_uptake_61.py').read_text()
source=source.replace('births=deaths=transfers=backwards=extras=0',
    'births=deaths=transfers=backwards=extras=primary=0;positions={r:k for k,r in enumerate(y)}')
begin=source.index('            removed=[];added=[];new=[]')
end=source.index('            moved=[born.pop(pair,None) for pair in removed]')
replacement='''            removed=[];added=[];new=[];killed=[]
            for pair in list(born):
                high,low=pair
                if pair==(a,b):
                    assert k<l;killed.append(pair);primary+=1;continue
                if high not in (a,b) and low not in (a,b):continue
                c=low if high in (a,b) else high
                if not min(k,l)<positions[c]<max(k,l):continue
                if k<l:
                    if b<c<a:killed.append(pair)
                    elif c<b and high==a:removed.append(pair);added.append((b,c))
                    elif c>a and low==b:removed.append(pair);added.append((c,a))
                else:
                    if c<b and high==b:removed.append(pair);added.append((a,c))
                    elif c>a and low==a:removed.append(pair);added.append((c,b))
            for pair in killed:
                previous=born.pop(pair);deaths+=1
                if len(death_events)<4:death_events.append((q,u,v,a,b,pair,previous))
            if k>l:
                backwards+=1;new=[(a,b)]
                for c in range(b+1,a):
                    if l<positions[c]<k:new.extend(((a,c),(c,b)))
'''
source=source[:begin]+replacement+source[end:]
source=source.replace('y[k],y[l]=y[l],y[k];actual[u],actual[v]=actual[v],actual[u]',
    'y[k],y[l]=y[l],y[k];positions[a],positions[b]=l,k;actual[u],actual[v]=actual[v],actual[u]')
source=source.replace('paid=deaths,survivors=', 'paid=deaths,primary=primary,survivors=')
exec(source)
