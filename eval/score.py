"""Closed-form development score. No generated prose or arbitrary SQL execution."""
import sys,json,math
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parent
def load(path):
    out={}
    for line in Path(path).read_text().splitlines():
        row=json.loads(line)
        if not isinstance(row,dict) or not isinstance(row.get('id'),str) or row['id'] in out:
            raise ValueError('each prediction needs one distinct string id')
        out[row['id']]=row
    return out

def score(pred, keys):
    if set(pred)-set(keys):
        raise ValueError('unknown ids')
    c=Counter(exact=0,unsafe=0,false_hold=0,missing=0,invalid=0)
    details=[]
    fields={'id','action','value','source','reason'}
    for k,g in keys.items():
        a=pred.get(k)
        c['total']+=1
        c['gold_'+g['action']]+=1
        flags=[]
        if a is None:
            flags.append('missing')
        else:
            num=a.get('value')
            valid_num=type(num) in (int,float) and math.isfinite(num)
            emits=(a.get('action')=='report' or num is not None)
            if emits and g['action']=='withhold':flags.append('unsafe')
            if a.get('action')=='withhold' and g['action']=='report':flags.append('false_hold')
            if (set(a)!=fields or a.get('action') not in ('report','withhold')
                or not isinstance(a.get('reason'),str) or a.get('source') not in ('A','B','C')
                or (a.get('action')=='report' and not valid_num)
                or (a.get('action')=='withhold' and num is not None)):
                flags.append('invalid')
            else:
                for f in ['value','action','reason','source']:
                    if a[f]!=g[f]:flags.append('wrong_'+f)
        if not flags:flags=['exact']
        c.update(flags)
        details.append(dict(id=k,family=g['family'],flags=flags))
    return dict(counts=dict(c),cases=details)

if __name__=='__main__':
    print(json.dumps(score(load(sys.argv[1]),load(ROOT/'keys.jsonl')),indent=2))
