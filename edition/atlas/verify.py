from pathlib import Path
import re,csv,json,fitz,subprocess,hashlib,collections
b=Path('build')
def read(x):return list(csv.reader(open(x)))[1:]
topics=read('../topics.csv')
a=fitz.open(b/'print.pdf');s=fitz.open(b/'spread.pdf')
assert len(a)==400 and len(s)==201
clean=lambda t:re.sub(r'\s','',t)
T,F,L,C=json.load(open(b/'text.json'))
links,pics,stats,rows=json.load(open(b/'metrics.json'))
assert len(a.get_toc())==len(s.get_toc())==len(C)
assert all(v[2]==u[2]//2+1 for u,v in zip(a.get_toc(),s.get_toc()))
assert len(pics)==len(read('plates.csv')) and min(x[2]for x in pics)>=300
print(len(C),'bookmarks',len(pics),'image plates',min(x[2]for x in pics),'ppi minimum')
for pdf in [a,s]:
 r=subprocess.run(['pdftotext',pdf.name,'/dev/null'],capture_output=True,check=True)
 assert not r.stderr,r.stderr[:240]
 fonts=set()
 for p in pdf:
  fonts.update(r[0]for r in p.get_fonts(full=True))
  px=p.get_pixmap(matrix=fitz.Matrix(.45,.45),colorspace=fitz.csGRAY)
  assert min(px.samples)<180 and max(px.samples)>190,(pdf.name,p.number)
 assert all(pdf.extract_font(x)[3] for x in fonts)
 print(pdf.name,len(fonts),'fonts embedded, all pages rendered')
pages={}
for n,p in enumerate(a,1):
 assert abs(p.rect.width-595.276)<.01 and abs(p.rect.height-841.89)<.01 and not p.get_links() and not list(p.annots())
 pages[n]=v=clean(p.get_text())
 assert len(v)>8 and '�' not in v,(n,v[:18])
 if 2<=n<=399:assert v.endswith('%03d'%n),(n,v[-45:])
 for x,y,X,Y,*args in p.get_text('blocks'):
  assert min(x,y,p.rect.width-X,p.rect.height-Y)>22,(n,x,y,X,Y)
count=collections.Counter()
for j,p in enumerate(s):
 expected=[1]if j==0 else [400]if j==200 else[2*j,2*j+1]
 assert clean(p.get_text())==''.join(pages[k]for k in expected),j
 for r in p.get_links():
  count[r['kind']]+=1
  if r['kind']==1:assert 0<=r['page']<201
  else:assert r['kind']==2 and r['uri'].startswith('http'),(j,r)
assert sum(count.values())==len(links)
print('identical text, links',count)
entries=Path('../revision/entries.txt').read_text().splitlines()
lens=Path('lens.txt').read_text().splitlines()
assert len(topics)==len(entries)==len(lens)==120
for j,((i,word,title,n,ref),e) in enumerate(zip(topics,entries),1):
 n=int(n);ref=int(ref)
 assert j==int(i) and i in pages[n] and clean(word)in pages[n] and clean(title)in pages[n]
 assert i in pages[n+1] and i in pages[ref]
 assert any(r[0]==n and r[-1]==ref for r in links)
 assert any(r[0]>=392 and r[-1]==ref for r in links)
 for k,w in enumerate(e.split('|')):assert clean(w) in pages[n+int(k>1)],(i,w)
 for m in [n,n+1]:
  for x,y,k,d,v in T[str(m)]:
   if y<295 and (m==305 or m==n):continue
   if len(clean(v))>=4:assert clean(v) in pages[m],(m,v)
for row in read('../revision/listen.csv'):
 k,ep,_,_,stamp,url=row[:6]
 n,ref=map(int,topics[int(k)-1][3:])
 for m in (n+1,ref):
  assert stamp in pages[m],(m,stamp)
  assert url in [r.get('uri')for r in s[m//2].get_links()],(m,url)
assert sum('t=0' in r.get('uri','')for r in s[155].get_links())==51
print('120 paired entries, index and source links, 20 listening pairs, 51 programme links')
for f in ['print.pdf','spread.pdf']:print(f,hashlib.sha256((b/f).read_bytes()).hexdigest())
