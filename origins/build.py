"""在 origins 目录生成第一篇与跨篇通读，复用 sampler 的图形语言。"""
from pathlib import Path
import sys,csv,re,json,html
sys.path.insert(0,str(Path('../sampler').resolve()))
import fitz
from weasyprint import HTML
from art import *
from diagrams import fig
T='#086F64';M='#496266';R='#AC3B24';D='#17354C';S='#B8D8DB'
def read(f):return Path(f).read_text(encoding='utf-8')
def pages():
 records={}
 for s in read('book.txt').strip().split('@')[1:]:
  ln=s.strip().splitlines()
  folio,lab,yr,title,refs=ln[0].split('|')
  records[folio]=[lab,yr,title,[int(n) for n in refs.split(',') if n],ln[1:]]
 return records
book=pages()
refs={int(x[0]):x[1:] for x in csv.reader(read('sources.tsv').splitlines(),delimiter='\t')}
fields=[x.split('|') for x in read('fields.txt').splitlines()]
plan=list(csv.DictReader(read('../research/review/selection.csv').splitlines()))
first={x['成书面序']:x for x in plan[:8]}
assert len(book)==34 and len(first)==8
longnames=['把工具接起来，能把它带走吗？','谁付钱开发，谁有权分享？','两种让软件流传的办法','Linux 的两次起步','“开源”有了名字和定义','网景终于交出了什么？']
links=[('A1','011 · 018'),('B1','010 · 016 · 019'),('C1','029'),('D1','033'),('E1','043 · 044 · 046'),('F1','045')]
contents=[('16','开源从哪里来'),('18','五十份素数表'),('20','气象学家与机房的图书馆'),('22','书名里常被省去的那一半'),('24','霍珀为什么不肯让人抄程序'),('26','IBM 用户的约定'),('28','汽车厂的人盯上了空档'),('30','两家公司，两个版本'),('32','ALGOL 60 与共同语言'),('34','两台终端，两次二加二'),('36','从挑选部件到选择自己的路')]
names=[('cover','封面'),('contents','开篇与目录')]+contents+[(name,longnames[i]) for i,(name,k) in enumerate(links)]+[('path','开源的来路与三条主线'),('map','十个学科读一段历史'),('ref1','史料一　剑桥、SHARE 与分时计算'),('ref3','史料二　从软件工程到 Mozilla')]
codes=['cover','contents','list']+list(book)+['path','essay','map','mapR','ref1','ref2','ref3','ref4']
spread={k:(i+1)//2 for i,k in enumerate(codes)}
assert [spread[i] for i,t in names]==list(range(len(names)))
def num(x):return x.zfill(3) if x.isdigit() else x
def esc(x):return html.escape(str(x),quote=True)
def box(x,y,w,s,fs=18,fc=N,kind='sans',align='left',lh=1.5,url='',extra=''):
 tag='a' if url else 'div'
 dst=f' href="{esc(url if url.startswith("http") else "#p"+url)}"' if url else ''
 return f'<{tag} class="box {kind}"{dst} style="left:{x}px;top:{y}px;width:{w}px;font-size:{fs}px;color:{fc};text-align:{align};line-height:{lh};{extra}">{s}</{tag}>'
def line(x,y,w,c='#ABBCB8',h=1):return box(x,y,w,'',0,extra=f'height:{h}px;background:{c}')
def page(k,s,bg=W):return f'<section id="p{k}" style="background:{bg}">{s}</section>'
def head(a,b,accent=T,muted=M,sep='#9FB7B0'):
 return box(56,45,442,a,14,accent,'sans bold',url='list',extra='letter-spacing:.7px')+box(432,45,255,b,14,muted,'sans bold','right')+line(56,82,632,sep)
def foot(k,s,muted=M,sep='#9FB7B0'):
 left=not codes.index(k)%2==0
 return line(56,910,632,sep)+box(56,924,345,(num(k)+'　　'+s if left else '全球开源科技简史'),14,muted,'sans bold',url='list')+box(369,924,319,('目录　／　第一篇' if left else s+'　　'+num(k)),14,muted,'sans bold','right',url='list')
def title(t,c=N):
 return box(54,101,649,t,min(37.6,640/len(t)),c,'serif bold',lh=1.34)
def art(x,y,string):return box(x,y,744,string,0)
def section(c):return '第一篇' if c.isdigit() else '跨篇通读'
def capcut(j):
 return 'ref'+str((j-1)//10+1)
def img(key,caption):
 h,a,labels=fig(key)
 inside=svg(a,744,h)
 for x,y,w,v,fs,c in labels:
  inside+=box(x,y,w,esc(v),fs,c,'sans bold','center',1.4,extra='white-space:nowrap')
 return f'<div class="ill" style="height:{h}px">{inside}</div><div class="caption">{esc(caption)}</div>'
def coverpage():
 s=box(55,38,500,'X – LAB　　 ／　　 第一篇',16,B,'sans bold')+box(413,37,268,'1949   —   1998',18,I,'latin bold','right',extra='letter-spacing:2px')
 s+=box(51,90,670,'全球开源科技简史',76,I,'serif bold',lh=1.36,extra='letter-spacing:2px')
 s+=box(57,206,650,'A BRIEF HISTORY OF OPEN SOURCE TECHNOLOGY',17,I,'latin bold',extra='letter-spacing:2.8px')
 s+=art(0,217,cover())+box(0,868,744,'开源是怎样诞生的',35,I,'serif bold','center',url='list',extra='letter-spacing:5px')
 return page('cover',s,N)
def front():
 s=head('写给读者','1949   —   1998')+title('一个陌生人，能把程序带走吗？')
 s+=box(56,190,632,'现在，从网上下载一个浏览器，几分钟就能装好。倘若网页上的字排得不好看，你能自己改一改，再把改好的浏览器送给朋友吗？',20,N,'serif',lh=1.85)
 s+=box(56,340,632,'要做成这件事，你得能拿到适合修改的源代码。作者还得事先允许你使用、研究、修改和再分发软件，包括把修改版交给别人。这些许可不能只留给某一群人，也不能排斥商业用途。',20,N,'serif',lh=1.85)
 s+=box(55,524,629,'这就是理解开源的起点。',26,T,'serif bold')
 s+=art(0,578,svg(ribbon(-6,750,lambda x:58+18*sin(x*.011),56,F,N,11,9),744,117))
 s+=box(56,710,632,'让程序走出机房，靠的是一代程序员的发明。让陌生人有权接着改，经历了一场争取软件自由的运动。等这两条路在互联网上相遇，开源才有了今天的模样。',20,N,'serif',lh=1.82)
 s+=box(56,868,633,'读原件　　开源促进会《开源定义》　↗',14,T,'sans bold',url=refs[34][2])+line(56,910,632)+box(56,923,625,'更多的人　　更高的起点　　更多的可能',14,M,'sans bold')
 left=page('contents',s,I)
 s=head('目录　　／　　第一篇','点击题名直达')+title('开源是怎样诞生的')
 s+=box(56,170,442,'第一篇　　开源的前史',17,T,'sans bold',url='16')+box(483,170,205,'1949 — 1968',18,T,'latin bold','right',url='16')
 for j,(k,item) in enumerate(first.items()):
  y=221+j*37
  s+=box(56,y,51,item['新题号'][1:],16,T,'latin bold',url=k)+box(116,y,66,item['年份'],16,M,'latin',url=k)+box(186,y-1,435,item['新题'],17.1,N,'sans',url=k)+box(612,y,76,num(k),16,T,'latin bold','right',url=k)
 s+=line(56,531,631)+box(56,549,451,'跨篇通读　　从 UNIX 到开源的诞生',17,R,'sans bold',url='A1')+box(485,549,203,'1969 — 1998',18,R,'latin bold','right',url='A1')
 for i,(k,s0) in enumerate(links):
  y=599+i*36
  s+=box(56,y,50,k[0],17,R,'latin bold',url=k)+box(110,y-1,435,longnames[i],17,N,'sans',url=k)+box(505,y+1,181,s0,14.5,M,'latin bold','right',url=k)
 s+=line(56,831,631)+box(56,844,180,'开源的来路　↗',16,T,'sans bold',url='path')+box(258,844,263,'十个学科读一段历史　↗',16,T,'sans bold',url='map')+box(528,844,160,'史料与原件　↗',16,T,'sans bold','right',url='ref1')
 s+=line(56,910,632)+box(56,921,647,'第一篇沿用全书页码。通读右栏为相关词条编号，字母为本册专用。',14,M)
 return left+page('list',s)
def opener():
 s=head('第一篇　　／　　开源的前史','1949   —   1968',B,I,'#577A84')+art(0,109,chapter(1,'#66D6C1',G,'#527994'))
 s+=box(54,670,649,'开源从哪里来',54,W,'serif bold')+box(56,788,638,'同事之间早就会互相借程序了。一个素不相识的人，<br>又是怎样获得修改和转交程序的权利的？',21,W,'serif',lh=1.72)
 s+=foot('16','第一篇',S,'#577A84')
 return page('16',s,'#143745')
def story(k,fs=20,lh=1.78,gap=16):
 if k=='16':return opener()
 i=codes.index(k)
 lab,yr,ttl,source,items=book[k]
 dark=k in ['19','32','37','B2','E1','F2']
 bg=(D if k in ('32','B2','E1') else N) if dark else I if i%2 else W
 ac,mut,ink,sep=(G,S,W,'#557882') if dark else (T if k.isdigit() else R,M,N,'#A9BFBB')
 s=head(lab,yr,ac,mut,sep)+title(ttl,ink)+foot(k,section(k),mut,sep)
 mid=''
 for part in items:
  if part.startswith('%'):mid+=img(*part[1:].split('|'))
  elif part[0]=='#':mid+='<h3>'+part[1:]+'</h3>'
  elif part[0]=='!':mid+='<div class="pull">'+part[1:]+'</div>'
  else:mid+='<p>'+part+'</p>'
 s+=f'<div class="flow" data-page="{k}" style="color:{ink};font-size:{fs}px;line-height:{lh};--gap:{gap}px;--accent:{ac}">'+mid+'</div>'
 s+=box(56,865,42,'史料',14,ac,'sans bold',url=capcut(source[0]))
 for j0,s0 in enumerate(source):
  s+=box(99+47*j0,865,46,f'{s0:02}'+('  ·' if j0<len(source)-1 else ' ↗'),14,ac,'sans bold',url=capcut(s0))
 nxt=codes[i+1]
 if i%2==0:
  nlab=book[nxt][2] if nxt in book else '开源的来路　／　回望半个世纪'
  s+=box(353,865,335,nlab+'　→',14,ac,'sans bold','right',url=nxt)
 else:
  s+=box(431,865,257,'学科索引　↗',14,mut,'sans','right',url='map' if k in ('17','18','20','22','24','26','32','34','36','A1') else 'mapR')
 return page(k,s,bg)
def paths():
 rows=[v.split('\t') for v in read('connections.tsv').splitlines()]
 s=head('回望　　／　　从共享到开源','1949   —   1998',B,I,'#537986')+title('半个世纪，十个时刻',W)
 s+=box(56,164,632,'按年份并读。点击任一行，可回到故事发生的地方。',16,S)
 s+=line(137,241,2,'#52958C',567)
 for j,(year,who,note,dst) in enumerate(rows):
  y=223+63*j;col=B if j<5 else G
  s+=box(56,y,74,year,19,col,'latin bold',url=dst)
  s+=box(126,y+2,25,'●',15.5,col,'sans','center',url=dst)
  s+=box(163,y+1,129,who,16.7,W,'sans bold',url=dst)
  s+=box(291,y+1,394,note,16.2,S,'sans',url=dst)
 s+=line(56,910,632,'#537986')+box(56,925,340,'跨篇通读　　／　　历史年表',14,S,'sans bold',url='list')+box(478,925,210,'目录　↗',14,B,'sans bold','right',url='list')
 lt=page('path',s,N)
 a,*rows=read('synthesis.txt').splitlines()
 s=head('回望　　／　　三条线索','知识积累与创新能力')+title(a)
 for pos,v in zip([182,342,500,631],rows[:-1]):
  s+=box(56,pos,632,v,19.4,N,'serif',lh=1.75,extra='text-align:justify')
 s+=line(56,752,53,F,4)+box(56,775,633,rows[-1],20.5,T,'serif bold',lh=1.67)
 s+=line(56,910,632)+box(56,925,290,'全球开源科技简史　　／　　第一篇',14,M,'sans bold',url='list')+box(427,925,260,'十个学科读一段历史　→',14,T,'sans bold','right',url='map')
 return lt+page('essay',s)
def fieldpage(q):
 key=['map','mapR'][q];col=[T,R][q]
 s=head('篇末　　／　　十个学科读一段历史','学科对读　　'+str(q+1)+' / 2',col)
 s+=title(['谁让分享成为可能？','谁让陌生人也能参与？'][q])
 for j,(sub,query,val,d1,d2) in enumerate(fields[5*q:5*q+5]):
  y=181+141*j
  s+=line(56,y,631)+box(56,y+14,172,sub,17,col,'sans bold')
  s+=box(247,y+12,441,query,19.5,N,'serif bold')+box(247,y+53,442,val,16.25,N,'sans',lh=1.67)
  s+=box(56,y+55,71,num(d1)+' ↗',15,M,'sans bold',url=d1)+box(136,y+55,90,num(d2)+' ↗',15,M,'sans bold',url=d2)
 s+=line(56,910,632)+box(56,925,380,'页码可跳转至对应的历史现场',14,M,'sans')+box(407,925,280,'返回目录　↗',14,col,'sans bold','right',url='list')
 return page(key,s,I if not q else W)
def srcpage(idx):
 buckets=[range(10*j+1,10*j+11) for j in range(4)]
 k='ref'+str(idx+1);col=T if idx<2 else R
 s=head('原件与出处　　／　　'+str(idx+1)+' / 4','点击标题查阅原件',col)+title(['从剑桥到美国机房','从用户协会到大学课堂','从软件工程到自由软件','从 Linux 到火狐浏览器'][idx])
 for j,n in enumerate(buckets[idx]):
  y=176+j*71
  title0,nota,url=refs[n]
  dest={2:'20',6:'24',8:'25',11:'27',15:'32',19:'35',21:'A1',23:'C2',26:'B2',33:'E2',34:'contents',36:'E2',38:'17',39:'F1'}.get(n,next((k for k,v in book.items() if n in v[3]),'contents'))
  if dest=='contents':dest_label='卷首'
  else:dest_label=num(dest)
  s+=line(56,y,632)+box(56,y+8,43,f'{n:02}',18,col,'latin bold')+box(104,y+6,494,title0+'　↗',16.4,N,'sans bold',url=url)
  s+=box(596,y+9,92,'回到 '+dest_label,13.6,col,'sans bold','right',url=dest)+box(104,y+37,593,nota,13.5,M,'sans',lh=1.38)
 s+=line(56,910,633)+box(56,925,322,'全球开源科技简史　　／　　第一篇',14,M,'sans bold',url='list')+box(410,925,277,'返回目录　↗',14,col,'sans bold','right',url='list')
 return page(k,s,I if not idx%2 else W)
css="""
@page{size:744px 980px;margin:0}
*{box-sizing:border-box}body{margin:0;font-family:"Noto Serif CJK SC";font-kerning:normal;color:#102B36}
section{position:relative;width:744px;height:980px;margin:0;break-after:page;overflow:hidden}
.box,.flow{position:absolute}.flow{left:56px;top:178px;width:632px}
a{display:block;color:inherit;text-decoration:none}
.latin{font-family:'Jost','Noto Sans CJK SC'} .sans,h3,.caption{font-family:'Noto Sans CJK SC'} .bold{font-weight:700}
.flow p{margin:0;text-align:justify;line-break:strict}
.flow h3{margin:0;line-height:1.52;font-size:1.1em;color:var(--accent)}
.flow > * + *{margin-top:var(--gap)}
.flow > * + p,.flow > * + h3{margin-top:var(--gap)}
.ill{position:relative;left:-56px;width:744px;background:#102B36}
.ill+.caption{font-size:14px;color:#496266;line-height:1.56;margin-top:9px}
.pull{font-size:1.21em;line-height:1.6;font-weight:700;color:var(--accent);padding:10px 0}
.pull::before{display:block;content:'';background:#FF633E;width:48px;height:4px;margin-bottom:15px}
svg{display:block}
"""
def generate():
 style={k:[20.4,1.8,18] for k in book}
 coverhtml=coverpage()+front()
 last=paths()+fieldpage(0)+fieldpage(1)+''.join(srcpage(i) for i in range(4))
 def run():
  web='<html lang="zh-CN"><meta charset="utf-8"/><style>'+css+'</style><body>'+coverhtml+''.join(story(k,*style[k]) for k in book)+last+'</body></html>'
  h=HTML(string=web).render()
  assert len(h.pages)==len(codes)
  return h
 def info(h):
  result={}
  for i,pag in enumerate(h.pages):
   for z in pag._page_box.descendants():
    if type(z).__name__=='AbsolutePlaceholder' and z.element.get('data-page'):
     result[codes[i]]=z.height
  return result
 for j in range(4):
  h=run();size=info(h);assert len(size)==33
  changed=[]
  for k,a in size.items():
   fs,lh,gap=style[k]
   if a>667:
    fac=(646/a)**.38
    style[k]=[round(max(17.8,fs*fac),2),round(max(1.58,lh*fac),2),max(11,int(gap*fac*fac))]
   elif a<558 and j==0:
    style[k]=[21.45,1.88,23]
   elif a<600 and j==0:style[k]=[20.85,1.84,21]
   else:continue
   changed.append(k)
  if not changed:break
  print(j,[(i,round(size[i])) for i in changed])
 for k,v in size.items():
  if v<545 or v>664:print(k,round(v),style[k])
 doc=fitz.open('pdf',h.write_pdf())
 assert len(doc)==len(codes)
 w,H=doc[0].rect.width,doc[0].rect.height
 final=fitz.open()
 for j in range(len(names)):
  p=final.new_page(width=w if j==0 else w*2,height=H)
  for side,ip in enumerate([0] if not j else [2*j-1,2*j]):
   p.show_pdf_page(fitz.Rect(side*w,0,side*w+w,H),doc,ip)
 for i,p in enumerate(doc):
  dest=final[(i+1)//2];dx=0 if not i or i%2 else w
  for q in p.get_links():
   fr=q['from']+(dx,0,dx,0)
   if q['kind']==2:dest.insert_link(dict(kind=2,uri=q['uri'],**{'from':fr}))
   else:
    assert q['kind'] in (1,4) and q['page']>=0
    dest.insert_link(dict(kind=1,page=(q['page']+1)//2,to=fitz.Point(0,0),**{'from':fr}))
 final.set_metadata(dict(title='全球开源科技简史｜第一篇　开源是怎样诞生的',subject='程序共享的前史与现代开源的诞生　1949—1998'))
 final.set_toc([[1 if i in [0,1,2,13,19,20,21,22] else 2,t,i+1] for i,(k,t) in enumerate(names)])
 final.set_page_labels([dict(startpage=i,prefix=(num(k)+'-'+num(codes[2*i]) if 2<=i<=18 else ['Cover','Contents'][i] if i<=1 else ('Overview','Disciplines','Sources-I','Sources-II')[i-19])) for i,(k,t) in enumerate(names)])
 final.xref_set_key(final.pdf_catalog(),'PageLayout','/SinglePage')
 final.xref_set_key(final.pdf_catalog(),'Lang','(zh-CN)')
 final.save('spreads.pdf',garbage=2,deflate=True)
 print(len(doc),'单页',len(final),'PDF 页')
if __name__=='__main__':generate()
