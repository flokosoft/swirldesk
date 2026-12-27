#!/usr/bin/env python3
"""Compact symbols for FLIGHTDECK only; delegate to existing status providers."""
import json, subprocess, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def get(kind):
    script={'notifications':'notification-status.sh','battery':'battery-waybar.sh'}[kind]
    try:
        p=subprocess.run(['bash',str(ROOT/'scripts'/script)],capture_output=True,text=True,timeout=4,check=True)
        data=json.loads(p.stdout)
        if not isinstance(data,dict):raise ValueError('not an object')
    except (OSError,ValueError,subprocess.SubprocessError):
        return {'text':'?','tooltip':'Status unavailable','class':'offline' if kind=='notifications' else 'missing'}
    c=data.get('class')
    if kind=='notifications':
        data['text']={'active':'','paused':'','offline':''}.get(c,'?')
    elif c in ('battery','charging','plugged','warning','critical'):
        # Keep actual capacity, battery/charging/AC icon and caution classes.
        words=str(data.get('text','')).split()
        if len(words)>=2 and words[-1].endswith('%'):
            data['text']=words[0]+' '+words[-1]
    return data
if __name__=='__main__':
    if len(sys.argv)!=2 or sys.argv[1] not in ('notifications','battery'):sys.exit(2)
    print(json.dumps(get(sys.argv[1]),ensure_ascii=False))
