"""Check print and navigation integrity after export."""
import os,fitz,csv,re,collections
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
d=fitz.open('review.pdf')
assert len(d)==70 and len(d.get_toc())==70
norm=lambda s:re.sub(r'\s+','',s)
text=[norm(p.get_text()) for p in d]
with open('pages.tsv') as f: rows=list(csv.reader(f,delimiter='\t'))
assert len(rows)==160
def where(j):
 return 15+3*(int(j)-1) if j.isdigit() else {'卷首':4,'后记':45,'序':14,'终':45,'附':48}[j]
for i,(num,title,act,dest,note) in enumerate(rows):
 p=48+i//10
 assert int(num)==i+1 and norm(note) in text[p]
 assert any(x.get('page')==where(dest)-1 and x['from'].y0>134+63*(i%10)-8 and x['from'].y0<151+63*(i%10) for x in d[p].get_links()),num
for p in d:
 boxes=[]
 for b in p.get_text('dict')['blocks']:
  for l in b.get('lines',[]):
   for s in l['spans']:
    if not s['text'].strip(): continue
    x,y=s['origin'];z=s['size'];r=fitz.Rect(x+1,y-z*.81,s['bbox'][2]-1,y+z*.04)
    assert p.rect.contains(r) and not any((r&old).get_area()>18 for old in boxes),(p.number,s['text'])
    boxes.append(r)
 for url in p.get_links():
  if url['kind']==fitz.LINK_GOTO:assert 0<=url['page']<len(d)
 p.get_pixmap(matrix=fitz.Matrix(.7,.7))
for i,r in enumerate(csv.DictReader(open('sources.csv'))):
 assert any(a.get('uri')==r['url'] for a in d[64+i//12].get_links()),r['id']
assert len(list(csv.DictReader(open('matrix.csv'))))==50
print('70 pages, 160 editorial decisions, 50 matrix cells, 60 reference links. OK')
