"""印面、正文、图解、目录和可点击链接的本地检查。"""
from volume import *
import fitz,re
from collections import Counter
from datetime import date
from urllib.parse import unquote
def norm(x):return re.sub(r'\s','',x)
pdf=fitz.open(root/'spreads.pdf')
assert len(pdf)==len(plan)==51
assert pdf.get_toc()==[[n,t,i+1]for i,(k,t,n)in enumerate(plan)]
assert (date(1998,3,31)-date(1998,1,22)).days==68
external=set();internal=Counter()
def textat(i):return norm(pdf[i].get_text())
def linkset(pg):return {unquote(a['uri']) for a in pg.get_links() if a['kind']==2}
def lookup(pg):return {a['page'] for a in pg.get_links()if a['kind']==1}
for i,pg in enumerate(pdf):
 pg.get_pixmap(matrix=fitz.Matrix(.35,.35))
 assert pg.rect.width==pdf[0].rect.width*(2 if i else 1)
 assert '\ufffd' not in pg.get_text()
 ext=linkset(pg);external.update(ext)
 for a in pg.get_links():
  internal[a['kind']]+=1
  assert a['kind']==1 and 0<=a['page']<51 or a['kind']==2 and a['uri'].startswith('https://'),(i,a)
 for b in pg.get_text('blocks'):
  assert b[0]>=0 and b[1]>=0 and b[2]<=pg.rect.width and b[3]<=pg.rect.height,(i,b)
 # 逐行检查不同文字块有无明显叠印
 rect=[]
 for b in pg.get_text('dict',flags=fitz.TEXTFLAGS_TEXT)['blocks']:
  for row in b.get('lines',[]):
   tx=''.join(s['text'] for s in row['spans'])
   if tx.strip():rect.append((fitz.Rect(row['bbox']),tx))
 for j,(a,tx)in enumerate(rect):
  for b,ot in rect[:j]:
   c=a&b
   assert c.get_area()<=.22*min(a.get_area(),b.get_area()),(i+1,tx,ot,c)
for i,st in enumerate(stories):
 op=pages['c'+str(i)]//2
 assert op in lookup(pdf[1])
 assert all(norm(tx) in textat(op)for tx in heads[i][:4]),i
 for row in st:
  ix=int(row[0]);k=storylink(ix);idx=pages[k]//2;pg=pdf[idx]
  x=0 if (ix-1)%4<2 else pdf[0].rect.width
  txt=norm(pg.get_text(clip=fitz.Rect(x,0,x+pdf[0].rect.width,pg.rect.height)))
  assert all(norm(part)in txt for part in row[:5]),(row[0],[(s[:25],norm(s)in txt)for s in row[:5]])
  for u in [row[8],row[10]]:assert unquote(u)in linkset(pg),(row[0],u,linkset(pg))
  assert idx in lookup(pdf[op]) and op in lookup(pg)
 j=pages['f'+str(i)]//2
 assert j in lookup(pdf[op])
 for s in features[i][-1]:assert unquote(ref(s)[1]) in linkset(pdf[j])
 assert all(norm(t)in textat(j)for t in(features[i][4:9]+(features[i][10],))),i
for group,ix in ((opening,1),(before,2),(frontlines,2),(end,50)):
 assert all(norm(t)in textat(ix)for t in group)
for i,s in enumerate(studies):
 assert norm(fields[i])in textat(49) and norm(s[0])in textat(49)and norm(s[1])in textat(49)
for l,s in sources_text: assert norm(s)in textat(50)
print('全部 120 题、8 篇导读和史料特写、10 大学科、卷首尾声、跨页页序和书签检查通过。')
print('正文与附录字数（含标点和英文字母、不含空白）',sum(len(norm(pg.get_text()))for pg in pdf))
print('唯一外链',len(external),'站内和外部跳转',internal)
