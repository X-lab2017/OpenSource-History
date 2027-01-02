"""Export text-only page proofs, or apply corrected lines with the same line count."""
import sys
from pathlib import Path
import re
for src in sorted(Path('pages').glob('*.tsv')):
 dest=Path('copy')/(src.stem+'.txt')
 dest.parent.mkdir(exist_ok=True)
 rows=src.read_text().splitlines()
 if '--apply' in sys.argv:
  if not dest.exists():continue
  revised=dest.read_text().splitlines()
  if len(rows)!=len(revised):raise ValueError(str(dest)+' line count changed')
  changes=[]
  for a,b in zip(rows,revised):
   if a.startswith('# '):
    if a!=b:raise ValueError('Keep page numbers unchanged')
    changes.append(a);continue
   x,y,style,dx,t=a.split('\t')
   if b!=t:
    if '\t' in b or not b.strip():raise ValueError(str(dest))
    changes.append('\t'.join([x,y,style,'',b]))
   else:changes.append(a)
  src.write_text('\n'.join(changes)+'\n')
 else:
  if dest.exists() and '--refresh' not in sys.argv:raise FileExistsError(dest)
  dest.write_text('\n'.join(l.split('\t')[-1]for l in rows)+'\n')
