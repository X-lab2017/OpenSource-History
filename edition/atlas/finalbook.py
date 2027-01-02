import os
os.environ['SHORT_BOOK']='1'
from press import *
from art import *
from sources_short import sources
def guide():
 page(W);head('阅读指南　／　以第 001 条为例','020    +    021',colors[0])
 txt(35,99,'怎样读一组对页',29,'t')
 para(36,130,'先问一句，为什么印出的表只到一千以内？把左页的故事和右页的数字放在一起，就能找到答案。',426,12,19,'s',G)
 rect(30,175,440,312,'EEF2F1')
 for j in range(2):link(38+214*j,183,210,294,28+j)
 for j,(tit,detail,x0,y0) in enumerate([
 ('读词条','左上角的 001 是词号。查这条的史料，翻到第 306 页。',28,216),
 ('找问题','左页问，为什么印了五十张表，还是查不到 1009？',28,317),
 ('对数字','右图的 4759 和 5711 是试算范围。看最短一行，试的是复制设备。',472,255),
 ('换道题','读右页末尾。要是你也想把表往下续，希望收到一张表还是一卷程序带？',472,440)]):
  c=colors[[0,1,3,6][j]];x=36+221*(j%2);y=518+76*(j//2)
  for u,v in [(x+8,y-4),(x0,y0)]:
   disc(u,v,10,W);disc(u,v,8.4,c);mid(u,v+3.8,str(j+1),11,'n',W)
  txt(x+24,y,tit,12,'b',c)
  para(x,y+19,detail,202,10.3,15,'s',K)
 fol()
def opening():
 for j,part in enumerate(P('opening.txt').read_text().replace('第 2 页用','第 11 页用').strip().split('\n%%\n')):
  title,*body=part.splitlines();c=colors[0 if j<4 else 3];page(B)
  head(('前言　／　给读者' if j<4 else '自序　／　写这部简史的缘起'),str(j%4+1).zfill(2)+'    /    04',c)
  txt(35,103,title,25,'t',K,430)
  typeset(body,36,148,428,645 if j!=7 else 579,13,'r',K,1.56)
  if j==7:
   rt(464,616,'王　伟',15,'t');rt(464,640,'二〇二七年一月',11,'r',G)
  for l in range(4):rect(36+109*l,57,101,3 if l==j%4 else 1,c if l==j%4 else gray)
  fol(c)
epochs=[
('机房里的纸带','借用程序',[(1949,'剑桥印制素数表',1),(1955,'用户组织 SHARE 成立',4),(1967,'企业预订 MARK IV',7)],'把步骤留下来','借一段程序，换一组条件，就能另算一张表。'),
('单独的价签','买到什么',[(1969,'IBM 宣布分项计价',10),(1976,'盖茨致信爱好者',15),(1978,'首版 BSD 寄出',17)],'使用与复制','买主能把程序交给谁，要去读随程序寄来的条款。'),
('写下的自由','约定权利',[(1983,'GNU 计划发出邀请',21),(1985,'Emacs 写明分发条件',24),(1989,'首版 GPL 发布',30)],'把权利传下去','拿到修改版的人，也有机会改动程序，再交给别人。'),
('汇合的分支','远程协作',[(1991,'Linux 内核面世',34),(1995,'网站管理员汇集补丁',40),(1997,'Debian 社会契约',48)],'谁来合并','远方的改动一同寄来，得有人审看、试用、取舍。'),
('一张公共地图','走出软件',[(1998,'《开源定义》成形',52),(1999,'Apache 基金会成立',55),(2004,'开放街图发起',64)],'让使用者参与','熟悉一条街的人，能把亲自走过的路画给陌生人。'),
('一格一格造字','分工合作',[(2005,'文泉驿精修汉字',66),(2008,'肯尼亚危机地图',70),(2010,'RISC-V 开始设计',75)],'把工作分开','有人辨认一个字，有人核实一条消息，各自做一小步。'),
('长期的维护','共同照管',[(2014,'OpenSSL 获得资助',85),(2016,'软件遗产计划亮相',90),(2021,'欧拉签署捐赠协议',103)],'明年谁来管','代码要存档，漏洞要修补，公共资产还需要托管。'),
('训练的足迹','独立验证',[(2024,'开源人工智能定义',114),(2025,'深度求索发布 R1',116),(2026,'LatamGPT 发布',120)],'怎样学会的','留下训练途中的记录，后来者才有机会追查能力的来历。')]
def mark(i,x,y,c):
 def ln(a,b,m,n,z=1):line(x+a,y+b,x+m,y+n,c,z)
 def box(a,b,m,n):e.p.draw_rect((x+a,y+b,x+a+m,y+b+n),color=rgb(c),width=1.2)
 def pt(a,b,r=3):disc(x+a,y+b,r,c)
 if i==0:
  rect(x-42,y-18,84,36,c)
  for j,k in enumerate([17,14,21,13,8,22,30,9,15,5]):
   for b in range(5):
    if k>>b&1:disc(x-36+j*8,y-13+b*6.5,2.2,K)
 elif i==1:
  path([(x-36,y-20),(x+13,y-20),(x+36,y),(x+13,y+20),(x-36,y+20),(x-36,y-20)],c,1.5);pt(20,0)
  for k in range(9):ln(k*4-28,-12,k*4-28,12,1+k%3*.6)
 elif i==2:
  box(-20,-29,40,58)
  for k in range(4):ln(-14,-20+k*7,13-k%2*7,-20+k*7)
  ln(-9,12,-3,18,2);ln(-3,18,10,6,2)
 elif i==3:
  for k in [-1,1]:
   for a,b,m,n in [(-34,0,-14,k*17),(-14,k*17,12,k*17),(12,k*17,34,0)]:ln(a,b,m,n);pt(a,b,4)
  pt(34,0,5)
 elif i==4:
  for j in range(3):
   a=-34+j*23;b=-19-8*(j%2);h=8 if j%2 else -8
   ln(a,b,a+23,b+h);ln(a,b+46,a+23,b+h+46);ln(a,b,a,b+46)
  ln(35,-27,35,19);pt(-19,9);pt(18,-10);ln(-19,9,18,-10,2)
 elif i==5:
  for j in range(11):
   for k in range(9):
    if j in [0,5,10] or k in [0,8]:rect(x-22+k*5,y-27+j*5,4,4,c)
 elif i==6:
  for j in range(3):
   b=j*18-26;box(-31,b,62,15);pt(-23,b+7,2);ln(-13,b+7,21,b+7)
 else:
  for j in range(4):
   for k in range(3):
    if j<3:
     for m in range(3):ln(j*22-33,k*19-19,j*22-11,m*19-19,.38)
    pt(j*22-33,k*19-19,3.7)
def timeline(side):
 page(K);h='C9D8E2'
 head(['全书时间线　／　技术怎样传到下一双手','全书时间线　／　开源怎样走进社会'][side],['1949   -   1997','1998   -   2026'][side],M)
 txt(35,101,['一段程序，许多人接手','许多人，走出不同的路'][side],29,'t',W)
 txt(36,133,['从左向右看八个时期，沿每一列读三件事。下方写的是后来者多了怎样的选择。','年份标出事件发生的时间。各时期等宽，交界年有重叠。数字指向正文页码。'][side],11,'s',h,428)
 line(0 if side else 29,286,471 if side else 500,286,'748EA3',1.1)
 for k in range(4):
  i=k+side*4;x=36+110*k;u=x+49;c=light[i];t,b,events,q,a=epochs[i]
  mid(u,177,'0'+str(i+1)+'   '+b,11,'b',c)
  mark(i,u,222,c);mid(u,268,t,13,'t',W)
  disc(u,286,7,K);disc(u,286,4,c)
  mid(u,313,seq(starts[i])[0][-1].replace('—','  -  '),12,'n',c,98);link(x,150,98,165,starts[i])
  for z,(yr,name,no) in enumerate(events):
   y=350+55*z;p=int(A[no-1][3]);txt(x,y,yr,17,'n',c);rt(x+96,y-1,'%03d'%(p-8),10.2,'n',h)
   txt(x,y+17,name,10.2,'s',W,98);link(x,y-16,98,41,p)
  line(x,502,x+96,502,c,1.2);txt(x,529,q,12.4,'b',c)
  para(x,552,a,95,10.8,17.5,'s',B)
 line(36,621,464,621,'597587')
 txt(36,648,['一个人留下的步骤，怎样成为许多人可以沿用的办法？','当机器也能给出答案，谁还有能力检查、修改和重新试验？'][side],13.5,'t',W)
 fol(W)
def refpage(j):return 314+j//10
shows={int(tid):(ep,stamp,url) for tid,ep,_,_,stamp,url,_ in list(csv.reader(open('../revision/listen.csv')))[1:]}
english={}
for idx in range(392,400):
 for x,y,_,_,v in seq(idx):
  if y<750 and x<50 and v.isdigit() and len(v)==3:
   english[v]=next(a for u,b,k,m,a in seq(idx) if 94<u<99 and y<b<y+16)
assert len(english)==120
def notes(m):
 page(W);head('史料选读　／　中英文词条索引','%03d    -    %03d'%(10*m+1,10*m+10),colors[0])
 txt(36,72,'按词号查阅，右栏为正文页码。点资料名可查原件，节目时间为建议起听位置。',10.3,'s',G,428)
 for k in range(10):
  j=m*10+k;i=j+1;key,word,_,n,_=A[j];n=int(n);c=colors[sum(n>=h for h in starts)-1];y=99+56.5*k
  line(36,y-15,464,y-15,gray,.55)
  txt(36,y,key,13,'n',c);w=txt(65,y,word,11.6,'b',K,175)
  en=english[key]
  if en==word:en=""
  if en:txt(75+w,y,en,9.5,'s',G,354-w)
  rt(464,y,'%03d'%(n-8),13,'n',c);link(35,y-14,429,16,n)
  v=[(s.replace('Owen 谈早年在维基百科','')if i!=58 else s,u)for s,u in sources[i] if '节目对读'not in s][:3]
  if i==9:v=[sources[i][q]for q in [1,3,4]]
  if i in shows:
   ep,stamp,url=shows[i];v.append(('《乱弹》  '+ep+'  /  '+stamp,url))
  for z,(label,url) in enumerate(v):
   x=65+z%2*203;b=y+16+z//2*14
   disc(x+1,b-3,1.5,c);txt(x+7,b,label,9.6,'s',c if '乱弹'in label else K,191);link(x,b-10,198,13,url)
 fol()
def people(m):
 page(B);head('人物索引　／　按正文出现次序','0%d   /   02'%(m+1))
 for h in range(2):
  a=seq(388+2*m+h)
  names=[v for x,y,k,b,v in a if x<49 and 165<y<751]
  nums=[(y,int(v))for x,y,k,b,v in a if x>470 and 165<y<751 and v.isdigit()]
  assert len(nums)==12
  for j,(yc,n)in enumerate(nums):
   y=81+24*(j+12*h);line(36,y-15,464,y-15,gray,.5)
   pair=[v for x,r,k,b,v in a if x<49 and abs(r-yc)<22]
   if n==5:pair=['理查德·斯科勒','Richard Scorer'];n=28
   txt(36,y-4 if len(pair)>1 else y,pair[0],10,'b',K,131)
   if len(pair)>1:txt(36,y+6,pair[1],8.6,'s',G,131)
   role=''.join(v for x,r,k,b,v in a if 200<x<240 and abs(r-yc)<22).strip('。')
   if m==0 and h==0 and j==0:role='借用改写的程序，计算大气波动研究所需的函数表'
   txt(179,y,role,9.7,'s',G,251)
   rt(464,y,'%03d'%(n-8 if n>19 else n),12,'n',colors[0]);link(36,y-13,428,20,n)
 fol()
def physical(n):
 if n<=13:return {1:1,2:11,3:1,12:2,13:320}.get(n,n-1)
 if 20<=n<=327:return n-8
 if n==400:return 320
 raise ValueError(n)
def run():
 cover();link(20,70,460,550,2);guide();prelim();opening();imprint()
 for _ in range(6):page()
 appendix(20);appendix(21);timeline(0);timeline(1)
 E[73][-1]=E[73][-1].replace('311页','303页')
 for m in [205,245]:
  for row in T[str(m)]:
   row[-1]=row[-1].replace('311页','303页').replace('带着这个问题读第320页，看看','再看上图，想想')
 for n in range(24,314):
  i=sum(n>=j for j in starts)-1
  if n in starts:
   opener(i,n)
   p=e.d[n-1]
   for j in range(8):
    x=36+54*j;p.draw_rect((x,119 if j==i else 121,x+50,125),color=None,fill=rgb(Y if j==i else colors[i]))
    p.draw_rect((x,122 if j!=i else 119,x+50,124 if j!=i else 126),color=None,fill=rgb(Y if j==i else light[i]))
   for j in range(8):
    x=36+54*j;rect(x,46,50,4 if j==i else 1,colors[i] if j==i else gray)
  elif n-1 in starts:continue
  elif n==313:returnvisit()
  elif n in D:left(D[n],i)
  elif n-1 in D:right(D[n-1],i)
  else:transition(n)
 for j in range(12):notes(j)
 people(0);people(1);back()
 assert e.pg==328
 for n in [2]+list(range(4,12)):
  m=physical(n)
  e.rows[n-1][:]=[(444 if m%2 else 36,y,'%03d'%m,z,f,c) if y==675 else (x,y,t,z,f,c) for x,y,t,z,f,c in e.rows[n-1]]
 ls=[]
 for n,x,y,w,h,u in e.links:
  if n in [1,328]:continue
  if type(u)==int:
   if n in D or n-1 in D:
    if u>=326:u=refpage(D[n if n in D else n-1])
   if u>=328 and u!=400:continue
   u=physical(u)
  ls.append([physical(n)if n!=328 else 320,x,y,w,h,u])
 toc=[[1,'全球开源科技简史',1],[2,'关于本书的史料',2],[1,'前言　给读者',3],[1,'自序　写这部简史的缘起',7],[1,'怎样读一组对页',11],[1,'全书目录',12],[1,'开源技术与协作的演进',14]]+[[a,v,n-8]for a,v,n in C if 24<=n<=313]+[[1,'史料选读与中英文词条索引',306]]+[[2,'%03d—%03d'%(i*10+1,i*10+10),306+i]for i in range(12)]+[[1,'人物索引',318],[1,'尾页',320]]
 pics=[[physical(n),k,r]for n,k,r in e.photolog]
 print(stats[:8],flush=True)
 print('small',[(i+1,v[2],round(v[3],1))for i,r in enumerate(e.rows)for v in r if v[3]<8.4][:60])
 P('build/master.json').write_text(json.dumps([ls,pics,toc],ensure_ascii=False))
 e.toc=[];output('compact')
 src=fitz.open('build/raw.pdf');d=fitz.open('build/raw.pdf');d.select([2,11]+list(range(3,11))+[1]+list(range(19,327))+[12])
 for j in range(2):
  x=38+214*j;d[10].show_pdf_page(fitz.Rect(x,183,x+210,477),src,27+j,overlay=True)
 p=d[10];q=p.get_contents();assert b'440 312 re' in d.xref_stream(q[3]);d.xref_set_key(p.xref,"Contents","["+" ".join(str(z)+" 0 R" for z in q[:4]+q[-2:]+q[4:-2])+"]")
 d.set_toc(toc);d.save('build/master.pdf',garbage=3,deflate=True)
if __name__=='__main__':run()
