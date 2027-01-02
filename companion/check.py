"""Check the local proof and emit a readable source inventory."""
import fitz, json, collections, re, csv
from pathlib import Path
d=fitz.open('build/book.pdf')
assert len(d)==160
pages=collections.defaultdict(list)
internal=0
for i,p in enumerate(d,1):
 text=p.get_text()
 assert len(text)>55 and '\ufffd' not in text
 if i not in [1,2,3,11,21,33,49,63,73,89,105,160]:assert f'{i:02}/160' in re.sub(r'\s+','',text),i
 for l in p.get_links():
  if l['kind']==1:
   assert 0<=l['page']<160
   internal+=1
  else:
   assert l['kind']==2 and l['uri'].startswith('https://') or l.get('uri','').startswith('http://')
   pages[l['uri']].append(i)
 pix=p.get_pixmap(matrix=fitz.Matrix(.2,.2))
 assert pix.color_topusage()[0]<.999
assert {x[2] for x in d.get_toc()}==set(range(1,161))
s=json.load(open('sources.json'))
with open('build/reading.csv','w') as o:
 w=csv.writer(o);w.writerow(['全书页码','入口','节目或材料','日期','访问地址','转写校验值（目录登记）'])
 for key,(t,u,*meta) in s.items():
  if not pages[u]: print('unused',key);continue
  w.writerow(['、'.join(map(str,pages[u])),t,meta[1] if meta else key,meta[0] if meta else '',u,meta[2] if meta else ''])
print(len(d),'pages',len(d.get_toc()),'bookmarks',internal,'internal',sum(map(len,pages.values())),'external')
print('podcast',len([u for u in pages if 'listen.html?' in u and pages[u]]),'wiki',len([u for u in pages if 'wikipedia.org' in u and pages[u]]))
