import csv, fitz, hashlib, shutil, subprocess
from pathlib import Path
from collections import Counter
rows=list(csv.DictReader(open('matrix.csv')))
assert [int(r['词号']) for r in rows]==list(range(1,121))
assert sum(r['样书进度']=='设计提案' for r in rows)==112
for r in csv.DictReader(open('images.csv')):
 assert hashlib.sha256(Path('assets/'+r['id']+'.jpg').read_bytes()).hexdigest()==r['sha256']
texts=[]
for name,count in [('book',40),('bookspread',21),('plan',22)]:
 path='build/'+name+'.pdf'
 d=fitz.open(path)
 assert len(d)==count
 if shutil.which('pdftotext'):
  result=subprocess.run(['pdftotext',path,'/dev/null'],capture_output=True,check=True)
  assert not result.stderr,result.stderr[:200]
 links=Counter()
 pages=[]
 for p in d:
  s=''.join(p.get_text().split())
  assert s and '\ufffd' not in s,(name,p.number)
  pages.append(s)
  for f in p.get_fonts():
   assert f[1]!='n/a'
  for l in p.get_links():
   links[l['kind']]+=1
   if l['kind']==1:assert 0<=l['page']<count
   if l['kind']==2:assert l['uri'].startswith('http')
  assert p.get_pixmap(matrix=fitz.Matrix(.3,.3)).width>=150
 texts.append(''.join(pages))
 print(name,count,links,len(texts[-1]))
assert texts[0]==texts[1]
