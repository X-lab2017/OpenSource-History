"""内容、面序和链接的内部校验。外部 URL 为落稿时的取证路径。"""
from build import *
from collections import Counter
from datetime import date
from xml.etree import ElementTree
def norm(x):return re.sub(r'\s','',x)
d=fitz.open('spreads.pdf')
assert len(d)==23 and len(names)==23 and len(codes)==45
assert len(refs)==40 and len(fields)==10
assert len([ln for ln in read('book.txt').splitlines() if ln.startswith('%')])==20
assert [x[2] for x in d.get_toc()]==list(range(1,24))
assert len(set(z[2] for z in refs.values()))==40
assert (date(1998,3,31)-date(1998,1,22)).days==68
assert (date(1998,2,3)-date(1998,1,22)).days==12
for v in first.values():
 p=v['成书面序']
 assert norm(v['新题']) in norm(d[1].get_text())
 assert spread[p] in [x.get('page') for x in d[1].get_links()]
 assert [k for k,x in book.items() if x[0].startswith(v['新题号'][1:])]==[str(int(p)+i) for i in range(int(v['成书页数']))]
for i,p in enumerate(d):
 assert p.rect.width==d[0].rect.width*(1 if i==0 else 2)
 p.get_pixmap(matrix=fitz.Matrix(.4,.4))
 for lnk in p.get_links():
  assert lnk['kind']==2 and lnk['uri'].startswith('https://') or lnk['kind']==1 and 0<=lnk['page']<len(d)
 assert '�' not in p.get_text()
 for b in p.get_text('blocks'):
  assert b[0]>=-1 and b[1]>=-1 and b[2]<=p.rect.width+1 and b[3]<=p.rect.height+1
for k,(lab,yr,title0,links,pars) in book.items():
 pos=codes.index(k);p=d[spread[k]];x=0 if pos%2 else d[0].rect.width
 t=norm(p.get_text(clip=fitz.Rect(x,0,x+558,735)))
 assert norm(title0) in t
 for s in pars:
  s=s.split('|')[-1].lstrip('!#').replace('<br>','')
  assert norm(s) in t,(k,s)
 for i in links:
  assert spread[capcut(i)] in [lnk.get('page') for lnk in p.get_links() if x<=lnk['from'].x0<x+558]
for n,(_,_,url) in refs.items():
 assert url in [a.get('uri') for a in d[spread[capcut(n)]].get_links()]
for f in Path('figures').glob('*.svg'):ElementTree.parse(f)
assert len(list(Path('figures').glob('*.svg')))==20
for role,question,t,x,y in fields:
 assert norm(t) in norm(d[20].get_text())
assert len(read('chapter.md').split('](figures/'))==21
print('已核对 8 个词条、34 个故事页面、20 幅 SVG、10 个学科、40 份原件及全部书签。')
print(Counter(a['kind'] for p in d for a in p.get_links()))
