"""Build the phase-one review booklet and regenerate editorial tables."""
from pathlib import Path
import csv, io, re, os, sys, collections, tempfile, json, html
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from fontTools.ttLib import TTFont
from fontTools import subset
import fitz
os.chdir(Path(__file__).resolve().parent)
def lines(p): return Path(p).read_text().strip().splitlines()
def groups(p,n):
 data=lines(p);assert len(data)%n==0
 return [[g[0][1:].split('|'),*g[1:]] for g in (data[i:i+n] for i in range(0,len(data),n))]
cs=groups('chapters.txt',16);ps=groups('claims.txt',7)
rs=[l.split('|') for l in lines('relations.txt')];labs=[l.split('|') for l in lines('labels.txt')]
pages=[l.split('\t') for l in lines('pages.tsv')]
src=list(csv.DictReader(open('sources.csv')));marks=list(csv.DictReader(open('timeline-2002.csv')))
assert [int(r[0]) for r in pages]==list(range(1,161))
assert len(cs)==10 and len(ps)==5 and len(src)==60
cc=collections.Counter(r[2] for r in pages)
with open('matrix.csv','w') as f:
 w=csv.writer(f);w.writerow(['章','学科','命题','作用','具体关系','章论证页','旧稿主去向'])
 for i,group in enumerate(cs):
  meta=group[0];assert meta[-1].split()==[z['id'] for z in src[i*6:i*6+6]]
  assert meta[2].count('1')==1
  for j,x in enumerate(meta[2]):
   assert (rs[i][j]=='—')==(x=='0')
   w.writerow([i+1,meta[0],labs[j][0],['留白','主论','支撑','限制'][int(x)],rs[i][j],15+3*i,'、'.join(y[0] for y in pages if y[3]=='%02d'%(i+1))])
dest={'卷首':4,'后记':45,'序':14,'终':45,'附':48,**{'%02d'%(i+1):15+i*3 for i in range(10)}}
assert all(a[3] in dest and a[2] in ['原留','精修','迁写','重写','备查']for a in pages)
first=['知识怎样越过原来的边界','共同劳动怎样组织起来','创新能力怎样积累']
def part(i):return 0 if i<3 else (1 if i<7 else 2)
def num(i):return '一二三四五六七八九十'[i]
W,H=595,842;left,end=47,548;U=end-left
ink='142F3D';mid='395966';teal='006D64';rust='A4432A';gold='D5A95C';gray='526873';linec='C7D7D4';light='EAF3EF';paper='FBFAF6';white='FFFFFF';sand='F9EFE6';pal=[teal,'325D88',rust]
title='开源究竟改变了什么'
buf=io.BytesIO();c=canvas.Canvas(buf,pagesize=(W,H));c.setTitle(title+'：全书思想体系、学科结构与原创命题规划')
c.setAuthor('X-lab · 第一阶段研究评审稿')
txts=[];links=[];toc=[];bounds=[];scratch=tempfile.TemporaryDirectory();ff=Path(scratch.name)
for k,style in dict(r='SerifCJK-Regular',b='SerifCJK-Bold',s='SansCJK-Regular',h='SansCJK-Bold').items():
 font=TTFont(Path(os.environ.get('NOTO_DIR','/usr/share/fonts/opentype/noto'))/('Noto'+style+'.ttc'),fontNumber=2)
 font.save(ff/(k+'.otf'));font.close()
F={k:fitz.Font(fontfile=str(ff/(k+'.otf'))) for k in 'rsbh'}
def width(t,z,k):return F[k].text_length(t,fontsize=z)
def box(x,y,w,h,color=light):
 c.setFillColor(HexColor('#'+color));c.rect(x,H-y-h,w,h,fill=1,stroke=0)
def ln(x,y,x2,y2,col=linec,s=.55):
 c.setLineWidth(s);c.setStrokeColor(HexColor('#'+col));c.line(x,H-y,x2,H-y2)
def dot(x,y,r,col,fill=1):
 c.setLineWidth(.9);c.setFillColor(HexColor('#'+col));c.setStrokeColor(HexColor('#'+col));c.circle(x,H-y,r,fill=fill,stroke=1)
def link(x,y,x2,y2,v):links.append((p,fitz.Rect(x,y,x2,y2),v))
def tx(x,y,t,z=13,k='r',clr=ink,mw=501,align=0,target=None):
 t=str(t);m=width(t,z,k)
 if m>mw:
  if m>mw*1.25:bounds.append(('squeeze',p,t[:16],round(z*mw/m,1)))
  z*=mw/m;m=mw
 x=x-align*m
 if x<16 or x+m>580 or y>822: bounds.append(('edge',p,x,y,t[:8]))
 txts.append((p,k,x,y,z,t,clr))
 if target:link(x-1,y-z,x+m+1,y+3,target)
def wrap(s,z,k,w):
 out=[];a=''
 for b in re.findall(r'[A-Za-z0-9]+(?:[.·—/-][A-Za-z0-9]+)*|.',s):
  if a and width(a+b,z,k)>w:
   r=''
   if b[0] in '。、，；：？！）》】”“’」％…）' or a.endswith(('“','（','《','「')):
    r=a[-1];a=a[:-1]
    if a and a[-1] in '“《（':r=a[-1]+r;a=a[:-1]
   out.append(a.rstrip());a=r
  a=(a+b).lstrip()
 if a:out.append(a)
 return out
def para(x,y,t,w=501,z=13.1,l=22,k='r',cl=ink,maxy=None):
 q=wrap(t,z,k,w)
 if maxy and y+(len(q)-1)*l>maxy:
  return auto(x,y,t,w,z,l,k,cl,maxy)
 for s in q:tx(x,y,s,z,k,cl,w);y+=l
 return y
def auto(x,y,t,w,z,l,k,cl,maxy):
 orig=z
 while y+(len(wrap(t,z,k,w))-1)*l>maxy and z>8:
  z-=.14;l-=.25
 if z<orig*.88:bounds.append(('small',p,t[:9],round(z,1),maxy))
 return para(x,y,t,w,z,l,k,cl)
def new(j,name,band='',clr=teal):
 global p,col
 if j>1:c.showPage()
 p=j;col=clr;toc.append([1,name,p])
 if j==1:return
 tx(left,37,'开源究竟改变了什么',10.5,'h',ink);tx(154,37,'／　全书规划',9.3,'s',gray)
 tx(end,37,band,10,'h',col,276,1);ln(left,51,end,51,col,1)
 ln(left,790,end,790)
 for x,a,t in [(47,'目录',3),(104,'十科五题',6),(192,'原稿逐页',49),(282,'文献',65),(340,'评审',70)]:tx(x,810,a,9.5,'h',gray,80,0,t)
 tx(end,812,'%02d  /  70'%j,10.5,'h',clr,80,1)
def head(a,b='',y=94):
 tx(left,y,a,24,'b',ink,U)
 if b:tx(left,y+29,b,11.3,'s',gray,U)
def call(y,t,h=85,cl=None,z=13.2):
 box(left,y,U,h,light if cl!=rust else sand);box(left,y,3,h,cl or col)
 para(left+16,y+25,t,U-32,z,21.7,'b',cl or ink,y+h-12)
def block(y,s,h=114,tag=None):
 a,b=s.split('|',1);x=left
 if tag:tx(left,y,tag,11,'h',col,62);x=116
 tx(x,y,a,14.6,'h',col,end-x);para(x,y+25,b,end-x,13.1,21.5,'r',ink,y+h-21)
def sc(i):
 m=cs[i][0];return m[2].index('1')
def auditlink(n):return 49+(int(n)-1)//10
def sign(x,y,s,cl,size=5):
 if s=='1':dot(x,y,size,cl)
 if s=='2':dot(x,y,size,cl,0)
 if s=='3':
  ln(x-size,y+size,x+size,y-size,rust,1.8);ln(x-size,y-size,x+size,y+size,rust,1.8)
 if s=='0':dot(x,y,1.1,linec)
def caption(y,t):tx(left,y,t,10.4,'s',gray,U)
exec(Path('folios.py').read_text())
for i,claim in enumerate(ps):
 m=claim[0];a=9+i;new(a,m[0]+' · '+m[1],'五个命题　/　0%d'%(i+1),rust)
 head(m[0]+'　'+m[1],'原稿第 '+m[2]+' 页及第 132 页　／　工作假说与检验设计')
 call(144,claim[1],84,rust,14.1)
 for t,q in enumerate(claim[2:6]):block(262+109*t,q,109)
 ln(left,689,end,689);para(left,714,claim[-1],U,12.6,19.8,'b',ink,737)
 tx(left,768,'对读章节',10,'s',gray)
 x=116
 for a,cs0 in enumerate(cs):
  r=cs0[0][2][i]
  if r=='0':continue
  sign(x,764,r,teal,3.3);tx(x+10,768,'%02d'%(a+1),10.3,'h',ink,23,0,15+a*3);x+=43
 tx(end,768,'回到原页处置',10.1,'h',rust,90,1,auditlink(m[2]))
opener()
for i,g in enumerate(cs):
 m=g[0];j=15+3*i;cl=pal[part(i)];ch='第'+num(i)+'章';tag=ch+'　/　'+m[0]
 new(j,ch+'　'+m[1],tag+'　·　思想演进',cl)
 head(m[1],first[part(i)]+'　／　拟 '+m[3]+' 页　／　主论「'+labs[sc(i)][0]+'」')
 para(left,164,g[1],U,14.1,23.5,'b',ink,216)
 for a,s in enumerate(g[2:6]):
  yr,l,b=s.split('|');y=258+101*a
  tx(left,y,yr,11.3,'h',cl,72)
  tx(132,y,l,14.6,'h',cl,416)
  para(132,y+24,b,416,12.6,20.4,'r',ink,y+68)
  if a<3:ln(132,y+81,end,y+81)
 call(658,g[6],87,cl)
 tx(left,768,'本章选读　'+m[-1].replace(' ','   '),10,'s',gray,387,0,65+i//2)
 tx(end,768,'查文献　'+str(65+i//2),10.2,'h',cl,85,1,65+i//2)
 new(j+1,ch+'　四节安排',tag+'　·　写作次序',cl)
 head('从一个问题写到下一个问题','四节目录　／　'+m[1])
 for a,q in enumerate(g[7:11]):block(176+116*a,q,116,'0'+str(a+1))
 ln(left,616,end,616);tx(left,645,'图文安排',13.8,'h',cl);para(left,670,g[11],U,13,21,'r',ink,714)
 ids=[a[0] for a in pages if a[3]=='%02d'%(i+1)]
 tx(left,750,'原稿主去向　'+('、'.join(ids) or '新写'),10.1,'s',gray,U,0,auditlink(ids[0]))
 tx(left,770,'以上含书目页。跨章呼应在页级意见中另记，正文只完整讲述一次。',9.8,'s',gray)
 new(j+2,ch+'　试读与检验',tag+'　·　试读与检验',cl)
 head(g[13].split('|')[0],'拟写片段　／　叙述示范，场景与对话按设例读')
 box(left,145,U,112,paper);box(left,145,3,112,cl)
 para(64,175,g[12],465,14.5,24,'r',ink,240)
 tx(left,293,'这一章怎样参与五个命题',14,'h',cl)
 for a,r in enumerate(m[2]):
  x=left+101*a;sign(x+6,319,r,cl,4);tx(x+18,323,labs[a][0],10.8,'h',gray if r=='0' else ink,80,0,9+a)
  if r!='0':para(x,348,rs[i][a],92,10.55,16.7,'s',mid,385)
 ln(left,403,end,403)
 block(436,'可做的比较|'+g[13].split('|')[1],115)
 block(552,'什么结果会改变判断|'+g[14],112)
 tx(left,666,'接到'+('终章' if i==9 else '第'+num(i+1)+'章'),12,'h',cl)
 para(left,696,g[15],U,13.8,22.5,'b',ink,751)
 tx(end,771,'对照矩阵　06',9.8,'h',cl,100,1,6)
synthesis()
for i in range(16):
 a=i*10;b=a+10
 new(49+i,'原稿 %03d—%03d'%(a+1,b),'逐页审读　/　%02d － 16'%(i+1))
 head('原稿 %03d—%03d'%(a+1,b),'原页　／　辨识短题　　　　　　　　　　　　处置　／　主去向　／　保留与调整')
 for q,(n,t,act,to,note) in enumerate(pages[a:b]):
  y=143+q*63
  if q%2==0:box(left-4,y-3,U+8,61,'F2F6F4')
  co={'原留':teal,'精修':'315D80','迁写':'84592F','重写':rust,'备查':gray}[act]
  tx(left,y+13,'%03d'%int(n),11.5,'h',co)
  tx(83,y+13,t,12.1,'h',ink,290)
  tx(396,y+13,act,11,'h',co,45)
  who='第'+num(int(to)-1)+'章' if to.isdigit() else {'序':'序章','终':'终章','附':'附录'}.get(to,to)
  tx(end-3,y+13,who+'   /   %02d'%dest[to],10.3,'h',mid,94,1,dest[to])
  para(83,y+33,note,459,11.45,17.6,'r',ink,y+52)
 tx(left,782,'右上为拟定去向和本规划页码。原留指保护核心文字、图解及其限定条件。',9,'s',gray)
for i in range(5):
 x=2*i;new(65+i,'选读文献　'+cs[x][0][0]+'、'+cs[x+1][0][0],'经典文献与公共原件　/　0%d'%(i+1))
 head('第'+num(x)+'章与第'+num(x+1)+'章的阅读线索','点按条目查看原件或题录。短题供辨识，完整书目信息及证据层级见同步资料。')
 for a in range(2):
  u=x+a;y=164+308*a
  tx(left,y,cs[u][0][0],14.4,'h',teal,390,0,15+3*u)
  tx(end,y,'回读　%d'%(15+3*u),10,'h',teal,95,1,15+3*u)
  for t,r in enumerate(src[6*u:6*u+6]):
   v=y+27+t*44;ln(left,v-16,end,v-16)
   tx(left,v,r['id'],10.7,'h',rust,44);tx(102,v,r['短题'],11.9,'h',ink,368);tx(end,v,r['year'],10.2,'s',mid,70,1)
   tx(102,v+17,r['用途'],10.55,'r',mid,299);tx(end,v+17,r['evidence'],9.55,'s',gray,126,1)
   link(left,v-13,end,v+19,r['url'])
 caption(770,'D、N 沿用十学科研究稿编号。A 为本轮选入的原件或论文。题录级材料只用于定位。')
closebook()
c.showPage();c.save()
assert len(toc)==70 and all(q[2]==i+1 for i,q in enumerate(toc))
print('layout flags',len(bounds),bounds[:35],flush=True)
d=fitz.open(stream=buf.getvalue(),filetype='pdf')
for k in F:
 raw=''.join(t[5] for t in txts if t[1]==k)
 missing={ch for ch in raw if not F[k].has_glyph(ord(ch))}
 if missing:raise ValueError((k,missing))
 font=TTFont(ff/(k+'.otf'));o=subset.Options();o.retain_gids=True;o.layout_features=[]
 sub=subset.Subsetter(options=o);sub.populate(text=raw);sub.subset(font);font.save(ff/(k+'-part.otf'));font.close()
for j,page in enumerate(d,1):
 shape=page.new_shape()
 for k in F:page.insert_font(fontname='Nx'+k,fontfile=str(ff/(k+'-part.otf')))
 for q,k,x,y,z,t,color in txts:
  if q!=j:continue
  shape.insert_text((x,y),t,fontsize=z,fontname='Nx'+k,color=tuple(o/255 for o in bytes.fromhex(color)))
 shape.commit()
 for q,r,v in links:
  if q==j:page.insert_link({'kind':fitz.LINK_URI,'uri':v,'from':r} if isinstance(v,str) else {'kind':fitz.LINK_GOTO,'page':v-1,'to':fitz.Point(0,0),'from':r})
d.set_toc(toc);d.save('review.pdf',garbage=4,deflate=True)
d.close();d=fitz.open('review.pdf')
def norm(s):return re.sub(r'\s+','',s)
texts=[norm(pg.get_text()) for pg in d]
lost=[(j,t) for j,k,x,y,z,t,cx in txts if norm(t) not in texts[j-1]]
print('text flags',len(lost),lost[:3],flush=True)
assert len(d)==70
for i,(_,t,a,b,r) in enumerate(pages):
 assert norm(r) in texts[48+i//10],(i,t)
print('audit 160/160',sum(len(page.get_links())for page in d),'links')
