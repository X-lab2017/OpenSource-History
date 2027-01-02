"""Render the editable book. Run in the edition directory."""
from vector import render
import hashlib,json,base64,zlib,fitz,io,os,sys,re,functools,collections
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools import subset
get=lambda path:json.loads(Path(path).read_text())
out=Path('build');out.mkdir(exist_ok=True)
styles=get('styles.json')
toc=get('bookmarks.json')
links=get('links.json')
text={};art={}
for file in sorted(Path('pages').glob('*.tsv')):
 for line in file.read_text().splitlines():
  if line.startswith('# '):num=int(line[2:]);text[num]=[];continue
  x,y,k,dx,t=line.split('\t',4);text[num].append((float(x),float(y),int(k),dx,t))
for file in sorted(Path('art').glob('*.svgz64')):
 for ln in file.read_text().splitlines():
  n,s=ln.split(' ',1);art[int(n)]=s
assert len(text)==len(art)==400
def svg(n):return zlib.decompress(base64.b64decode(art[n]))
if '--unpack' in sys.argv:
 (out/'svg').mkdir(exist_ok=True)
 for n in art:(out/f'svg/{n:03}.svg').write_bytes(svg(n))
 sys.exit()
root=Path(os.environ.get('BOOK_FONTS','/usr/share/fonts'))
fontpaths={'jost':'truetype/artifacts/jost/Jost_700Bold.ttf','italic':'truetype/noto/NotoSerif-Italic.ttf','ns':'truetype/noto/NotoSans-Regular.ttf','latin':'truetype/liberation/LiberationSans-Bold.ttf'}
for name,face in [('sans','Sans'),('bold','Sans'),('song','Serif'),('title','Serif')]:
 fontpaths[name]='opentype/noto/Noto'+face+'CJK-'+('Bold' if name in ('bold','title') else 'Regular')+'.ttc'
from revision.layout import apply,paint
apply(text,styles,links,toc)
(out/'proof.md').write_text('\n\n'.join(f'## {n:03}\n\n'+'  \n'.join(t for x,y,k,dx,t in text[n]) for n in sorted(text)))
chars=collections.defaultdict(set)
for rows in text.values():
 for x,y,k,dx,t in rows:chars[styles[k][0]].update(t)
fonts={};buffers={}
def prepare(key):
 cs=chars[key]
 src=root/fontpaths[key]
 if src.suffix=='.ttc':
  cache=out/(key+hashlib.sha256((''.join(sorted(cs))+str(src.stat().st_size)).encode()).hexdigest()[:14]+'.otf')
  if cache.exists():
   buffers[key]=cache.read_bytes();fonts[key]=fitz.Font(fontbuffer=buffers[key]);return
  ft=TTFont(src,fontNumber=2);opt=subset.Options();opt.recalc_timestamp=False;opt.retain_gids=True
  sub=subset.Subsetter(options=opt);sub.populate(text=''.join(sorted(cs)));sub.subset(ft)
  tmp=io.BytesIO();ft.save(tmp);buffers[key]=tmp.getvalue();cache.write_bytes(buffers[key])
 else:buffers[key]=src.read_bytes()
 fonts[key]=fitz.Font(fontbuffer=buffers[key])
for key in chars:prepare(key)
@functools.lru_cache(None)
def glyph(font,ch):
 g=fonts[font].has_glyph(ord(ch))
 if g==0 and not ch.isspace():print('Missing',font,repr(ch))
 return g,fonts[font].glyph_advance(ord(ch))
def pdftext(p,rows):
 cmds=['BT'];used=set()
 for x,y,k,dx,t in rows:
  f,z,c=styles[k]
  if f not in used:
   if f not in fx:fx[f]=p.insert_font(fontname=f,fontbuffer=buffers[f])
   else:
    res=int(p.parent.xref_get_key(p.xref,'Resources')[1].split()[0])
    p.parent.xref_set_key(res,'Font/'+f,str(fx[f])+' 0 R')
   used.add(f)
  rgb=' '.join('%.4f'%(int(c[j:j+2],16)/255) for j in (0,2,4))
  cmds.append(f'/{f} {z} Tf {rgb} rg')
  seq=dx.split(',') if ',' in dx else []
  if seq and len(seq)!=len(t)-1:seq=[];dx=''
  for j,ch in enumerate(t):
   gid,w=glyph(f,ch)
   if gid:cmds.append('1 0 0 1 %.2f %.2f Tm <%04X> Tj'%(x,802.5-y,gid))
   if j<len(t)-1:x+=float(seq[j])/100 if seq else float(dx)/100 if dx else w*z
 cmds.append('ET')
 # Append the typeset stream directly so no placeholder font is registered.
 d=p.parent
 ref=d.get_new_xref()
 d.update_object(ref,'<<>>')
 d.update_stream(ref,'\n'.join(cmds).encode())
 refs=p.get_contents()+[ref]
 d.xref_set_key(p.xref,'Contents','['+' '.join(f'{i} 0 R' for i in refs)+']')
def save(d,name,ntoc):
 d.set_toc(ntoc)
 d.set_metadata({'title':'全球开源科技简史 · '+name,'author':'王伟','subject':'1949—2026　八篇一百二十个词条'})
 d.save(out/f'全球开源科技简史_{name}.pdf',deflate=True,garbage=3)
fx={}
doc=fitz.open()
for n in range(1,401):
 p=doc.new_page(width=558,height=802.5)
 sf=out/f'svg/{n:03}.svg'
 bg=fitz.open('pdf',render(sf.read_bytes() if sf.exists() else svg(n)))
 p.show_pdf_page(p.rect,bg,0)
 if n==2:p.draw_rect((25,597,533,752),color=None,fill=(1,1,1))
 if n not in (1,3,400):
  if not any(y>753 and styles[k][2]=='ffffff'for x,y,k,dx,t in text[n]):
   p.draw_rect((0,746,558,802.5),color=None,fill=(1,1,1))
  if any('图解' in t and y<39 for x,y,k,dx,t in text[n]) and n<314:
   p.draw_rect((0,676,558,748),color=None,fill=(1,1,1))
 paint(p,n)
 pdftext(p,text[n])
 if n in [1,2,23,28,29,53,115,187,301,326,372,373,398,400]:
  p.get_pixmap(matrix=fitz.Matrix(.66,.66)).save(str(out/f'{n}.png'))
printbook=fitz.open()
w,h=595.276,841.89
for n,page0 in enumerate(doc,1):
 p=printbook.new_page(width=w,height=h)
 offset=(w-558)/2+(5 if n%2 else -5)
 p.show_pdf_page(fitz.Rect(offset,(h-802.5)/2,offset+558,(h+802.5)/2),doc,n-1)
save(printbook,'400页清爽打印版',toc)
printbook.close()
spread=fitz.open()
def page(n):return n//2
def shift(n):return 558 if n%2 and n!=1 else 0
for n in range(1,401):
 x=shift(n)
 if not x:s=spread.new_page(width=558 if n in (1,400) else 1116,height=802.5)
 s.show_pdf_page((fitz.Rect(x,0,x+558,802.5)),doc,n-1)
seen=set()
for n,x,y,X,Y,to in links:
 key=(n,x,y,X,Y,to)
 if key in seen:continue
 seen.add(key);r=fitz.Rect(x+shift(n),y,X+shift(n),Y)
 if isinstance(to,int):l=dict(kind=1,page=page(to),to=fitz.Point(0,0))
 else:l=dict(kind=2,uri=to)
 l['from']=r;spread[page(n)].insert_link(l)
save(spread,'400页跨页评审稿',[[l,t,page(n)+1]for l,t,n in toc])
