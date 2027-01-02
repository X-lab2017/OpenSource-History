"""Check the paired editions and editorial references."""
import re,csv,fitz,json,collections
from pathlib import Path
folder=Path('build')
a=fitz.open(next(folder.glob('*打印版.pdf')))
b=fitz.open(next(folder.glob('*跨页评审稿.pdf')))
assert (len(a),len(b))==(400,201)
normalize=lambda t:re.sub(r'\s+','',t)
pages={};blocks=collections.defaultdict(list)
for f in sorted(Path('pages').glob('*.tsv')):
 for line in f.read_text().splitlines():
  if line.startswith('# '):n=int(line[2:]);continue
  x,y,sty,d,t=line.split('\t')
  blocks[n].append((float(x),float(y),t.strip()))
assert len(blocks)==400
for n,p in enumerate(a,1):
 assert not p.get_links() and abs(p.rect.width-595.276)<.01
 s=normalize(p.get_text());pages[n]=s
 assert len(s)>10 and '↗' not in s and '�' not in s,n
 if 4<=n<=399:assert s.endswith(f'{n:03}'),(n,s[-35:])
 assert not any(x in s for x in ['下一条001','点击查阅','回到篇目总览','主要史料']),n
 for x,y,t in blocks[n]:
  if len(t)>4 and normalize(t) not in s: print('Review extraction',n,t[:30])
for j,p in enumerate(b):
 assert p.rect.width==(558 if j in [0,200] else 1116)
 for link in p.get_links():
  if link['kind']==1:assert 0<=link['page']<201
  else:assert link['kind']==2,link
 want=[1]if j==0 else [400]if j==200 else [2*j,2*j+1]
 assert normalize(p.get_text())==''.join(pages[n]for n in want),j
assert len(a.get_toc())==len(b.get_toc())
assert all(v[2]==u[2]//2+1 for u,v in zip(a.get_toc(),b.get_toc()))
topics=list(csv.reader(open('topics.csv')))[1:]
assert len(topics)==120
idx={};dirs={}
for j in range(392,400):
 for x,y,t in blocks[j]:
  if x<50 and t.isdigit() and len(t)==3 and y<750:
   idx[t]=[int(v)for xx,yy,v in blocks[j]if abs(yy-y)<.2 and xx in (284,322)]
for j in [24,46,76,106,144,182,228,274]:
 for n in [j+2,j+3]:
  for x,y,t in blocks[n]:
   if x<65 and t.isdigit() and len(t)==3 and y<750:
    dirs[t]=[int(v) for xx,yy,v in blocks[n] if xx>470 and abs(yy-y)<6 and v.isdigit()]
assert len(idx)==len(dirs)==120
for i,(tid,word,heading,start,ref)in enumerate(topics,1):
 start,ref=int(start),int(ref)
 assert i==int(tid) and start%2==0 and 326<=ref<=371
 assert dirs[tid]==[start] and sorted(idx[tid])==[start,ref],(tid,dirs[tid],idx[tid])
 assert tid in pages[start][:85] and tid in pages[ref],(tid,start,ref)
 assert ref//2 in [k.get('page') for k in b[start//2].get_links()]
 assert not any(x in pages[start+1]for x in ['相关概念','主要史料','跨篇0','维基百科↗'])
assert all('史料选读' in pages[n][:18]for n in range(326,372))
print('PASS',len(a),len(b),len(topics),len(a.get_toc()),sum(len(p.get_links())for p in b))
refs={};control=json.loads(Path('links.json').read_text())
for p in range(326,372):
 for x,y,t in blocks[p]:
  if x<41 and y>95 and re.match(r'^\d{3}[　 ]',t):
   assert t[:3] not in refs
   refs[t[:3]]=p
assert refs=={r[0]:int(r[-1])for r in topics}
for tid,word,heading,start,ref in topics:
 assert any(t[0]==int(start) and t[-1]==int(ref) for t in control)
 assert any(392<=t[0]<400 and t[1]==313 and t[-1]==int(ref) for t in control)
print('PASS · 120 reference headings and all term links')
