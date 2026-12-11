from pathlib import Path

source=Path('tmp_agent_pratt_activated_source_61.py').read_text()
source=source.replace('A=N=E=0;diff=', 'records=[];A=N=E=0;diff=')
source=source.replace('E+=1','E+=1;records.append((q,i,j,a,b))')
source=source.replace('final=inversions(y);assert E<=2*A-final',
    'slots={w:p for p,w in wire.items()}; terminal_negative=[z for z in records if slots[z[1]]>slots[z[2]]]; print("terminal negative",h,len(terminal_negative),terminal_negative[:3],flush=True); final=inversions(y);assert E<=2*A-final')
exec(source)
