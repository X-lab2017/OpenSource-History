import press,hashlib
from press import *
for v in csv.DictReader(open('extra.csv')):
 k=v['id'];assert hashlib.sha256(P(v['path']).read_bytes()).hexdigest()==v['sha256']
 imgs[k]=v;groups[int(v['page'])].append(k)
def caption(k,x,y,w):
 if str(k).startswith('x'):
  v=imgs[k];txt(x,y,v['credit'],9.1,'s',G,w);link(x,y-10,w,12,v['record'])
 else:credit(k,x,y,w)
def plate(k,x,y,w,h):
 if not str(k).startswith('x'):return photo(k,x,y,w,h)
 v=imgs[k];a,b=map(int,v['pixels'].split('×'));c=colors[sum(e.pg>=m for m in starts)-1]
 typ=v['kind']
 if typ=='文献原页' and a<b:
  rect(x,y,w,h,'E3E5DF');photo(k,x+4,y+8,70,98)
  u=v['key'];lo,hi={'p15':(0.705,0.91),'p150':(.166,.37),'p336':(.30,.56),'p68':(.09,.39),'p141':(.08,.34),'p160':(.10,.32)}.get(u,(.075,.282))
  tmp=fitz.open();p=tmp.new_page(width=a,height=b);p.insert_image(p.rect,filename=v['path'])
  box=fitz.Rect(a*.12,b*lo,a*.88,b*hi);r=min(98/box.width,62/box.height)
  dest=fitz.Rect(x+79,y+55-box.height*r/2,x+177,y+55+box.height*r/2)
  if u=='p15':e.p.insert_image((x+79,y+39,x+177,y+71),filename='folio/008-detail.png')
  else:e.p.show_pdf_page(dest,tmp,0,clip=box)
  line(x+79,y+24,x+177,y+24,c,.6);txt(x+79,y+18,'原页局部',9,'b',c)
  txt(x+79,y+101,'第 19 页' if u=='p15' else '第 1 页',9,'s',G);link(x+78,y,100,h,v['record'])
  return
 if k=='x040':
  rect(x,y,w,h,'FFFFFF')
  tmp=fitz.open();p=tmp.new_page(width=a,height=b);p.insert_image(p.rect,filename=v['path'])
  e.p.show_pdf_page(fitz.Rect(x+48,y+41,x+135,y+73),tmp,0,clip=fitz.Rect(0,0,390,144))
  e.photolog.append((e.pg,k,320));link(x,y,w,h,v['record']);return
 if typ=='网页转排' or a/b>3.6 or typ=='标志':
  rect(x,y,w,h,'F1F1EB');txt(x+7,y+14,'网页转排' if typ=='网页转排' else '项目标识' if typ=='标志' else '影像',8.6,'b',c)
  line(x+7,y+20,x+w-7,y+20,c,.6);photo(k,x+5,y+24,w-10,h-28)
 else:photo(k,x,y,w,h)
press.photo=plate;press.credit=caption
def band(y,i=None):
 for m,c in enumerate(colors):
  rect(36+54*m,y,50,6 if m==i else 2,c)
def prelim():
 titlepage()
 e.rows[-1][:]=[r for r in e.rows[-1]if r[1]<570]
 band(633)
def imprint():
 page(B);head('第一部　／　知识与创新','1949    —    2026',colors[0])
 txt(34,119,'关于本书的史料',26,'t');band(145)
 for j,(t,s) in enumerate([
 ('年代','词条上方的年代指故事发生的时间。图注另记拍摄、刊载或作品发表的时间。后来的展陈、回顾插画和项目标识，也为我们留下了认识这段历史的线索。'),
 ('图版','原页局部取自旁边的同一页文献。标有“网页转排”的文字按存档内容重新排印，版式与早期屏幕所见有别。图解由本书绘制，供读者比较和推演。'),
 ('出处','图下注有作者、收藏机构或发布者。PD 表示来源标注为公有领域。电子版可点击图版回查来源。正文所据的文献与访谈按词号排在书末。'),
 ('声音','播客旁的短线记录从标注时刻开始的一小段原声的相对强弱。每一段单独定标，不能用来比较两期节目的音量。')]):
  y=196+105*j;txt(36,y,t,14,'b',colors[j*2]);para(115,y,s,348,11.8,19,'r',K)
 line(36,601,464,601,gray);txt(36,633,'全球开源科技简史　　王伟 著',12,'b');rt(464,633,'二〇二七年一月',11,'r',G)
 page(K);band(96)
 txt(35,212,'一项创造传到下一双手上，',23,'t',W)
 txt(35,255,'世界因此多了哪些',23,'t',W)
 txt(35,298,'原来做不到的事？',23,'t',W)
 for i in range(8):
  for j in range(15):
   disc(47+j*28,419+19*i,4 if (i+j)%3 else 6,colors[i] if (i+j)%3 else B)
 txt(36,637,'全球开源科技简史',12,'b',W);rt(464,637,'1949   —   2026',13,'n',W)
def transition(n):
 appendix(n)
 if 44<=n<=312:
  i=min(7,sum(n>=m for m in starts)-1);band(649,i)
