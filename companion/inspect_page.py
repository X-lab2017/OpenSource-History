"""Inspect or edit an individual base page. Run inside companion/."""
from pathlib import Path
import argparse,json
p=argparse.ArgumentParser()
p.add_argument('page',type=int,choices=range(1,149),metavar='PAGE')
g=p.add_mutually_exclusive_group()
g.add_argument('--export',action='store_true')
g.add_argument('--apply',action='store_true')
a=p.parse_args()
file=Path(f'plates/{(a.page-1)//8+1:02}.jsonl')
rows=file.read_text().splitlines()
i=(a.page-1)%8
obj=json.loads(rows[i])
assert obj['id']==a.page
Path('build').mkdir(exist_ok=True)
f=Path(f'build/{a.page:03}.json')
v=f.with_suffix('.svg')
if a.export:
 v.write_text(obj.pop('svg'))
 f.write_text(json.dumps(obj,ensure_ascii=False,indent=2))
elif a.apply:
 obj=json.loads(f.read_text())
 assert obj['id']==a.page and obj['lines'] and 'links' in obj
 obj['svg']=v.read_text()
 assert obj['svg'].startswith('<svg')
 rows[i]=json.dumps(obj,ensure_ascii=False,separators=(',',':'))
 file.write_text('\n'.join(rows)+'\n')
else:
 for j,line in enumerate(obj['lines']):print(j,line[-1])
