"""Rebuild a frozen two-packet audit with the Python standard library."""
import csv
import hashlib
import json
from pathlib import Path
import re
import sqlite3

ROOT = Path(__file__).resolve().parent
HEAD = ['grain','area','grade_band','page','pct23']
EXTRA = ['pct24','printed_pp','n23','n24']
HASHES = {
    'initial':'412104b708190905b59b612e7eae51a010ebf2fbe4f9730fff3011ca4ad0acdd',
    'aligned':'0e91db7abd29b2d1eba97ec86aeb000dbd0b66405f3a2801cfa6a376d21cf234'
}

def require(cond, msg):
    if not cond:
        raise ValueError(msg)

def token(s, suppressed=()):
    """Only use a suppression legend verified for the specific source."""
    if s is None or not s.strip(): return 'blank_unknown'
    s = s.strip()
    if s in suppressed: return 'suppressed'
    if re.fullmatch(r'(?:0|[1-9][0-9]?|100)', s): return 'observed'
    return 'unmapped'

def read(name):
    raw = (ROOT/'data'/(name+'.csv')).read_bytes().replace(b'\r\n', b'\n')
    require(hashlib.sha256(raw).hexdigest()==HASHES[name],name+': input changed, review release and manifest')
    reader = csv.DictReader(raw.decode().splitlines())
    require(reader.fieldnames==HEAD+([] if name=='initial' else EXTRA), 'schema drift')
    return list(reader)

def load(conn, name, rows):
    cols = HEAD+([] if name=='initial' else EXTRA)
    defs = ', '.join(c+(' TEXT' if i<3 else ' INTEGER') for i,c in enumerate(cols))
    conn.execute(f'CREATE TABLE {name} ({defs}, PRIMARY KEY(grain, area, grade_band))')
    for r in rows:
        require(set(r)==set(cols) and all(x is not None for x in r.values()), 'schema drift')
        g, area, band = [r[c] for c in HEAD[:3]]
        if g=='state':
            require(area=='FLORIDA' and band in {str(i) for i in range(3,11)},'state grain')
            require(r['page'] in (['4'] if name=='initial' else ['17']),'state page')
        else:
            require(g=='district' and band=='3-10' and area not in {'FLORIDA','STATEWIDE'}
                    and re.fullmatch(r'[A-Z][A-Z .-]+',area), 'district grain')
            require(r['page'] in (['9','10'] if name=='initial' else ['21','22']),'district page')
        for c in ['pct23']+(['pct24'] if name=='aligned' else []):
            status = token(r[c])
            require(status=='observed',f'{area} {c} {status}, stop and review')
        if name=='aligned':
            if g=='state':
                require(r['printed_pp']=='' and all(re.fullmatch('[1-9][0-9]*',r[c]) for c in ['n23','n24']), 'state fields')
            else:
                require(r['n23']==r['n24']=='' and re.fullmatch(r'-?[0-9]+',r['printed_pp']), 'district fields')
        conn.execute(f'INSERT INTO {name} VALUES ('+','.join(['?']*len(cols))+')',
                     [r[c] if r[c] else None for c in cols])

def assemble(initial, aligned):
    db = sqlite3.connect(':memory:')
    db.row_factory=sqlite3.Row
    try:
        load(db,'initial',initial)
        load(db,'aligned',aligned)
        for left,right in [('initial','aligned'),('aligned','initial')]:
            only = db.execute(f'SELECT grain,area,grade_band FROM {left} EXCEPT SELECT grain,area,grade_band FROM {right}').fetchall()
            require(not only, f'{left} unmatched {list(map(tuple,only))}')
        db.executescript((ROOT/'sql/comparison.sql').read_text())
        rows=[dict(r) for r in db.execute('SELECT * FROM audit ORDER BY grain, area, CAST(grade_band AS INTEGER)')]
        release=[dict(r) for r in db.execute('SELECT * FROM report ORDER BY grain, area, CAST(grade_band AS INTEGER)')]
        districts=[r for r in rows if r['grain']=='district']
        require(len(districts)==67 and len(rows)==len(release)==75,'unexpected coverage for these extracts')
        require(all(r['report_pp']==r['printed_pp'] for r in districts), 'district change does not match printed column')
        def direction(x): return (x>0)-(x<0)
        changed=[r['area'] for r in districts if r['blocked_pp']!=r['report_pp']]
        relabel=[r['area'] for r in districts if direction(r['blocked_pp'])!=direction(r['report_pp'])]
        meta=dict(districts=len(districts), state_grades=len(rows)-len(districts),
                  changed_pp=len(changed),changed_direction=relabel,
                  only_in_initial=0,only_in_aligned=0,matched_printed_district_changes=len(districts))
        return rows,release,meta
    finally:
        db.close()

def build():
    result=ROOT/'reports'
    result.mkdir(exist_ok=True)
    rows, release, meta=assemble(read('initial'),read('aligned'))
    for key, records in [('audit',rows),('report',release)]:
        with (result/(key+'.csv')).open('w',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(records[0]),lineterminator='\n')
            w.writeheader()
            w.writerows(records)
    (result/'qa.json').write_text(json.dumps(meta,indent=2)+'\n')
    page=(ROOT/'web/template.html').read_text()
    payload=json.dumps(dict(rows=rows,stats=meta), separators=(',',':')).replace('<',r'\u003c')
    (ROOT/'index.html').write_text(page.replace('%%RESULTS%%',payload))
    print(json.dumps(meta, indent=2))

if __name__=='__main__':
    build()
