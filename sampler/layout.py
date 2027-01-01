import os,csv,json,fitz
from pathlib import Path
from weasyprint import HTML
from art import *
from text import *
data=Path('../research/review')
t=json.loads(Path('../timeline/timeline.json').read_text())
topics=list(csv.DictReader((data/'selection.csv').open()))
names=[x.split('|')[0] for x in (data/'periods.txt').read_text().splitlines()]
groups=[[a for a in topics if int(a['篇'])==k] for k in range(1,9)]
st=[int(g[0]['成书面序'])-2 for g in groups]
yrs=[f"{a['start']} — {a['end']}" for a in t['eras']]
nums='一二三四五六七八'
def n(j):return f'{j:02d}'
def pg(j):return int(topics[j-1]['成书面序'])
def pn(j):return f'{int(j):03d}'
def links(j):return 2*j+14
inks=['#143745','#073745','#422942','#102F49','#123C38','#193649','#161F37','#25304D']
lights=['#66D6C1','#86CFF9','#F6A9AB','#8DDAD4','#8EDBC5','#73D9D0','#FF7E61','#8AD1FE']
sec=[G,G,G,F,G,G,G,G]
D=['#067567','#186791','#A33141','#155997','#007263','#096F84','#A53923','#445398']
M='#4B6367'
def H(s):return s.replace('&','&amp;').replace('"','&quot;')
ref={x['id']:x['sources'][0]['url'] for x in t['items']}
ref.update({f'R{j+1:02}':z.split('|')[-1] for j,z in enumerate((data/'sources.txt').read_text().splitlines())})
ref.update({'T001b':t['items'][0]['sources'][1]['url'],'DR':'https://github.com/deepseek-ai/DeepSeek-R1#6-license','EMACS':'https://download-mirror.savannah.gnu.org/releases/blug/fsfs-zh/fsfs-zh.pdf#page=33','K':'https://github.com/X-lab2017/OpenSource-History/tree/4df185abc89093f7a472b22d3f288c140d8cebf3/research/review','ED':'https://www-users.york.ac.uk/~mjf5/stuff/Docs/EdsacTG.pdf#page=24','OSD':'https://opensource.org/osd','ARCH':'https://www.cl.cam.ac.uk/relics/database/?machine=EDSAC+I'})
chosen=[1,37,53,73,94,118]
def jump(idx):return '#e'+str(pg(idx)) if idx in chosen else ''
out=[];toc=[]
def box(x,y,width,s,fs=18,kind='',color=N,lh=1.5,extra='',url=''):
 tag='a' if url else 'div'
 return f'<{tag} '+('href="'+H(url)+'" ' if url else '')+f'class="box {kind}" style="left:{x}px;top:{y}px;width:{width}px;font-size:{fs}px;line-height:{lh};color:{color};{extra}">{s}</{tag}>'
def center(x,y,width,s,fs=18,kind='',color=N,lh=1.5,extra='',url=''):return box(x,y,width,s,fs,kind,color,lh,'text-align:center;'+extra,url)
def right(x,y,width,s,fs=18,kind='',color=N,lh=1.5,extra='',url=''):return box(x,y,width,s,fs,kind,color,lh,'text-align:right;'+extra,url)
def art(x,y,s,w=744):return box(x,y,w,s,0)
def line(x,y,width,c='#A5B4AB',ht=1):return box(x,y,width,'',0,extra=f'height:{ht}px;background:{c}')
def label(x,y,width,s,color=N,sz=14,href=''):return box(x,y,width,s,sz,'sans bold',color,1.4,'letter-spacing:1.1px',href)
def note(x,y,arr,c=M):
 return box(x,y,640,'<span style="font-weight:700">读原件</span>　 '+'　 '.join(f'<a class="ext" href="{H(ref[v])}">{z}</a>' for z,v in arr),13.3,'sans',c)
def secpage(title,content,back=W,level=1,link=None):
 i=len(out);out.append(f'<section id="p{i-1}" style="background:{back}">'+content+'</section>')
 if title:toc.append([level,title,i+1])
def foot(j,section='卷首',col=M,rule='#BCC9C3'):
 a=line(56,909,632,rule)
 f1='全书导览　／　006';f2=section
 if j==6:
  return a+box(56,922,62,pn(j),16,'latin bold',col)+label(122,924,365,section,col,13)+right(467,923,222,'写给读者　／　002',13,'sans',col,url='#p2')
 if j%2==0:
  a+=box(56,922,62,pn(j),16,'latin bold',col)+label(122,924,380,f2,col,13)+right(514,923,174,f1,13,'sans',col,url='#p6')
 else:
  a+=right(635,922,53,pn(j),16,'latin bold',col)+right(260,924,364,f2,13,'sans bold',col)+box(56,923,186,f1,13,'sans',col,url='#p6')
 return a
def head(j,k,title,eng='',col='#146A63'):
 return label(56,52,393,k,col)+right(400,50,288,eng,15,'latin bold',col,extra='letter-spacing:1.5px')+box(55,94,635,title,39,'bold',N,1.35)
def prose(x,y,width,aa,fs=20,lh=1.82,mb=17,c=N,indent=False):
 return box(x,y,width,''.join(f'<p style="margin:0 0 {mb}px;'+('text-indent:2em;' if indent else '')+f'">{z}</p>' for z in aa),fs,'body',c,lh)
def sp(lab):return '<span class="latin">'+lab+'</span>'
# Cover, then even pages left.
s=label(56,43,410,'X–LAB　　／　　试读本',B,16)+right(350,41,338,'1949   —   2026',17,'latin bold',I,extra='letter-spacing:3px')
s+=box(51,90,670,'全球开源科技简史',76,'bold',I,1.36,'letter-spacing:2px')+box(57,208,630,'A BRIEF HISTORY OF OPEN SOURCE TECHNOLOGY',17,'latin bold',I,1.3,'letter-spacing:2.8px')
s+=art(0,222,cover())
s+=center(0,895,744,'更多的人　 ·　 更高的起点　 ·　 更多的可能',21,'sans bold',I,extra='letter-spacing:2px')
secpage('封面',s,N)
# title spread
s=label(56,62,550,'试读本　　／　　六个故事',M,14)
s+=box(57,320,584,'献给把办法留下来的人，<br>也献给用它做出新东西的人。',28,'bold',N,1.95)
def tapeh(start,end,c,seed):return ribbon(start,end,lambda x:66+20*sin(x*2*pi/744),66,c,N,seed,11)
s+=art(0,532,svg(tapeh(-10,760,F,1),744,134))
s+=label(57,680,628,'从这里进入六个故事　　／　　点击题名直达',M,14)
for jj,(num0,lab) in enumerate([(18,'一卷纸带'),(116,'一封来信'),(156,'两栏署名'),(204,'一把螺丝刀'),(254,'四组成像'),(312,'六个模型')]):
 s+=box(56+208*(jj%3),723+44*(jj//3),203,pn(num0)+'　'+lab,17.3,'sans bold','#07665C',url='#e'+str(num0))
s+=box(56,842,650,'目录沿用全书拟定页码。彩色粗体题名收入本册，页末附可点击的史料索引。',14.4,'sans',M)
s+=label(56,912,635,'2027 年 1 月　　／　　代表词条试读本',M,13)
secpage('题赠与试读说明',s,I)
s=label(61,62,560,'1949     —     2026',M,17)
s+=box(54,239,650,'全球开源科技简史',62,'bold',N,1.45,'letter-spacing:3px')+box(59,364,626,'A Brief History of Open Source Technology',25,'latin',M)
s+=art(0,532,svg(tapeh(-10,760,F,1),744,134))
s+=box(57,788,606,'更多的人，更高的起点，更多的可能。',23,'bold')+label(58,909,625,'X–LAB　　开放实验室',M,15)
secpage('扉页',s,I)
# preface
s=head(2,'写给读者',intro[0][0],'CAMBRIDGE   /   1949')+foot(2,'写给读者')
s+=prose(57,182,630,intro[0][1:],20.3,1.79,17)
q=r(0,0,744,160,N)
for z in range(2):q+=ribbon(80,667,lambda x:45+71*z,47,[G,W][z],N,7,10)
s+=art(0,626,svg(q,744,160))+box(56,799,640,'上面是库里的程序，下面是复制到另一卷纸带上的同一段程序。孔位为示意。',14,'sans',M,1.7)
s+=note(56,864,[('剑桥大学 EDSAC 档案','T001'),('机房操作与照片，见图 11','ED')])
secpage('写给读者　借走一段程序',s)
s=head(3,'写给读者',intro[1][0],'PREFACE')+foot(3,'写给读者')
s+=prose(57,182,629,intro[1][1:],20,1.78,17)
s+=line(58,752,43,F,4)+box(57,781,630,'柜子里一卷纸带也没少。<br>另一个人的程序里，多了一段前人写好的办法。',24,'bold','#116C62',1.72)
secpage('后来的人，从哪里出发',s)
# Introductory concepts
s=head(4,'读前一问','怎样才算开源？','OPEN SOURCE')+foot(4,'阅读指南')
s+=prose(57,183,630,['想象一下，你从网上下载了一款免费的记事本。你想把它改成适合左手操作的样子，再送给一位左撇子朋友。下载时没花一分钱。接下来的事，你能做吗？'],20.3,1.78)
concepts=[('找得到源码吗？','程序员写下的、供人阅读和修改的指令，叫源代码。下载来的记事本能直接运行，里面却未必附有这份源码。'),('允许你改吗？','软件许可证写明权利和条件。开源软件允许人们使用、研究和修改源代码。即使作者把代码贴了出来，仍要看看他给了哪些许可。'),('能把修改版交给别人吗？','开源许可也允许再分发。转交时要遵守相应的条件，例如保留作者的版权声明。有的许可还要求为收到修改版的人提供相应源码。')]
for j,(a,b) in enumerate(concepts):
 y=329+151*j
 s+=line(56,y,632)+box(56,y+10,65,n(j+1),28,'latin bold','#B04028')+box(124,y+12,559,a,21,'sans bold')+box(124,y+54,561,b,17.7,'body',N,1.65)
s+=box(56,804,620,'这三个问题帮你入门。判断一种许可是否符合开源定义，还要读完整的条款。',15,'sans',M,1.6)+note(56,867,[('开源促进会《开源定义》','OSD'),('“开源”一词的由来','T056')])
secpage('读前一问　怎样才算开源？',s,I)
s=head(5,'贯穿全书的三条线索','打开源码以后','THREE THREADS')+foot(5,'阅读指南')
s+=box(56,187,626,'开源让更多的人，站在更高的起点上，<br>探索更多的可能。',28,'bold','#076F65',1.62)
ls=[('更多的人','谁也能进来做点事？','一套中文字库，可以拆成一个个字，分给许多人画。等这些字拼成一行，还得有人看，哪里太挤，哪里太松。'),('更高的起点','后来的人，省下了哪一步？','接手一门课，电脑里装好软件，能少做一次安装。接过老师写满批注的教案，连学生容易卡在哪里，也能提前知道。'),('更多的可能','想法不同，能各自试一试吗？','如果原来的团队不接受左手版记事本，你和朋友能各自试出不同的设计吗？往后谁来照管这两个版本？')]
for j,(k,q,d) in enumerate(ls):
 y=328+152*j
 a=''
 if j==0:
  for u in range(3):
   for v in range(3):a+=o(14+29*u,20+28*v,9,[N,F,'#198C82'][(u+v*2)%3])
 elif j==1:
  for u in range(3):a+=r(5+25*u,69-25*u,27,21+25*u,['#198C82',N,F][u])
 else:
  for m,c in zip([-1,0,1],[F,N,'#198C82']):a+=p(f'M3 51 H24 Q39 51 50 {51+20*m} T78 {51+33*m}','none',c,4)+o(77,51+33*m,7,c)
 s+=art(56,y+7,svg(a,98,100),98)+box(177,y,520,k,22,'sans bold')+box(177,y+43,517,d,17.6,'body',N,1.7)+line(176,y-12,512)
s+=box(57,805,631,'后来者把自己走过的路留给别人，\n今天的一种可能，就有机会成为明天更多人的起点。'.replace('\n','<br>'),21,'bold','#076F65',1.75)
secpage('三条线索　打开源码以后',s,I)
# Navigation
s=head(6,'全书导览','从纸带到人工智能','1949   —   2026')+foot(6,'全书导览')
s+=prose(56,172,630,['1998 年，软件界的一批倡导者选用了“开源”这个名字。本书还往前追溯了近半个世纪。早年分享程序的范围有时只限于同一间机房，这段前史能帮我们看清，后来的开放改变了什么。'],18.8,1.7)
s+=label(57,310,260,'时期',M,13)+label(256,310,270,'篇名',M,13)+right(530,310,62,'目录',13,'sans bold',M)+right(612,310,77,'篇首',13,'sans bold',M)
for j in range(8):
 y=347+60*j;url=f'#p{16+2*j}'
 s+=line(56,y-8,632)+box(56,y+2,49,n(j+1),19,'latin bold',D[j],url=url)+box(102,y+3,133,yrs[j],18,'latin',N,url=url)
 s+=box(254,y+2,272,names[j],18.4,'bold',N,url=url)+right(530,y+2,62,pn(j+8),18,'latin bold',D[j],url=f'#p{8+j}')+right(612,y+2,77,pn(st[j]),18,'latin bold',D[j],url=url)
s+=line(56,821,632)+box(56,850,635,'卷末　　文献、人物、术语与索引',16,'sans bold',M)+right(511,846,177,'320 — 351',18,'latin bold',M)
secpage('全书导览　八个时期',s)
s=head(7,'跨篇阅读','也可以从一个问题读起','READING PATHS')+foot(7,'跨篇阅读')
s+=box(56,173,633,'选一条路，跳着读。下列数字指全书页码。',18.5,'sans',M)
routes=[('不写程序，也能改变一项技术吗？',[37,53,66,96],['远方来信','软件测试','中文造字','技术选举'],'从提出一个建议，到参与决定方向，谁能多走一步？'),('怎样知道下一位真的学会了？',[2,67,73,118],['程序教材','教师手册','打印零件','模型蒸馏'],'把方法写下来，和让别人照着做成，差了哪些条件？'),('大家都在用，谁来管下一次更新？',[4,49,83,117],['用户协会','红帽服务','维护费用','开源投入'],'沿着一笔笔花销，找出这些年看不见的维护工作。'),('中国的参与，从哪里看得见？',[50,95,103,118],['中文套件','木兰许可','协作评价','模型训练'],'从适应自己的需要，到向别人提供工具、规则和方法。')]
for j,(k,items,v,tip) in enumerate(routes):
 y=249+j*158
 s+=line(56,y-11,632)+box(55,y,631,k,21.7,'bold')+box(56,y+43,636,tip,16,'sans',M)
 for m,(idx,lab) in enumerate(zip(items,v)):
  u=56+164*m
  s+=box(u,y+89,148,lab+'　'+sp(pn(pg(idx))),16.6,'sans bold','#087368',url=jump(idx) or f'#p{int(topics[idx-1]["篇"])+7}')
  if m!=3:s+=box(u+128,y+89,30,'→',16,'sans','#A6462A')
secpage('跨篇阅读　从一个问题读起',s)
# Table of contents
for j,g in enumerate(groups):
 col=D[j];e=j+8;mk=f'#p{16+2*j}'
 s=label(56,48,353,'目 录　　／　　第'+nums[j]+'篇',col,15,mk)+right(454,44,234,yrs[j],22,'latin bold',col,url=mk)+foot(e,'全书目录　／　第'+nums[j]+'篇',col)
 s+=box(54,89,645,names[j],38,'bold',N,1.4,url=mk)+box(56,164,635,chapters[j][0],18,'sans',M)
 s+=line(56,216,632,col,2)+label(56,230,450,'篇首导读　　'+chapters[j][2],col,15,mk)+right(613,226,74,pn(st[j]),20,'latin bold',col,url=mk)
 y=287
 gap=min(47,565/len(g))
 for i,a in enumerate(g):
  top=y+gap*i
  s+=box(57,top+2,48,a['新题号'][1:],14.3,'latin bold',col)+box(114,top,80,a['年份'],17.4,'latin',M)
  if a['成书页数']=='4':s+=art(179,top+9,svg(o(4,4,3.75,'#DC592F'),9,9),12)
  idx=int(a['新题号'][1:]);dest=jump(idx)
  s+=box(200,top-1,431,a['新题']+('　↗' if dest else ''),17.2 if len(g)>=18 else 18.6,'sans bold' if dest else 'sans',col if dest else N,url=dest)+right(621,top-1,67,pn(pg(idx)),18,'latin bold',col if dest else N,url=dest)
  if i<len(g)-1:s+=line(57,top+(gap+23)/2,630,'#D9DED6',.76)
 if j<2:
  a,b=[('1951　／　2016','霍珀想让人找到已有的程序。六十五年后，谁来保存整个软件世界的记忆？接读第 246 页。'),('1976　／　2025','写程序的人靠什么生活？从写给爱好者的信读到第 310 页，看看今天谁在付钱。')][j]
  y0=[698,761][j]
  s+=line(57,y0,631,col)+label(56,y0+16,170,'隔篇对读',col,14)+box(56,y0+47,175,a,15,'latin bold',col)+box(222,y0+16,464,b,16,'sans',M,1.76,url='#p14' if not j else '#p15')
 s+=box(56,867,635,'<span style="color:#CF4D27">●</span>　四页专题　　↗ 本册收录　　 年份取故事起点，页码为全书页码。',13.5,'sans',M)
 secpage(f'目录 {n(j+1)}　{names[j]}',s,[I,W][j%2],1)
for j,g in enumerate(groups):
 num=st[j];k=j+1;col=D[j];bg=inks[j];lit=lights[j]
 caption,question,title,body,anchors,reading=chapters[j]
 u=f'#p{8+j}'
 s=foot(num,'第'+nums[j]+'篇　／　篇首',I,'#6C8589')+label(56,51,331,'第'+nums[j]+'篇',lit,20,u)+right(400,47,288,yrs[j],24,'latin bold',lit)
 s+=art(0,116,chapter(k,lit,sec[j],['#527994','#31848C','#8F5B73','#458B9F','#10756D','#248F8B','#506379','#7384A8'][j]))
 s+=box(55,687,658,names[j],43 if j in (1,4) else 47,'bold',I,1.35)+box(57,796,635,question,21,'sans',I,1.64)
 secpage('第'+nums[j]+'篇　'+names[j],s,bg)
 s=label(57,50,452,'第'+nums[j]+'篇　　／　　导读',col)+right(410,50,279,'本篇目录　'+pn(8+j)+'　↗',15,'sans bold',col,url=u)
 s+=box(54,102,639,title,35.4 if j==0 else 37.6,'bold',N,1.3)
 s+=prose(57,192,630,body,20,1.72,14)
 s+=line(56,649,633,col,1.5)+label(56,668,500,'循着这三个故事读下去',col,15)
 for m,(idx,lab) in enumerate(anchors):
  top=710+m*41
  s+=box(56,top,73,topics[idx-1]['年份'],18,'latin bold',col)+box(144,top,468,lab+('　↗' if jump(idx) else ''),17.8,'sans bold' if jump(idx) else 'sans',col if jump(idx) else N,url=jump(idx))+right(610,top,78,pn(pg(idx)),18.7,'latin bold',col,url=jump(idx))
 s+=note(57,865,reading)+foot(num+1,names[j])
 secpage(title,s,W,2)
