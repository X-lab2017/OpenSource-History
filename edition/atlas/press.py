import engine as e
from drawings import *
from collections import Counter
T,F,L,C=json.load(open('build/text.json'))
short=bool(os.getenv('SHORT_BOOK'))
layer=fitz.open('build/short.pdf' if short else 'build/layer.pdf')
import paper
paper.apply(layer)
groups={n:[k for k,v in imgs.items() if int(v['page'])==n] for n in range(1,401)}
levels=json.load(open('levels.json'))
def credit(key,x,y,w):
 v=imgs[str(key)]
 txt(x,y,v['credit']+'  /  '+v['license'],9.1,'s',G,w)
 link(x,y-10,w,12,v['terms']if v['terms'].startswith('https')else v['record'])
A=list(csv.reader(open('../topics.csv')))[1:]
E=[r.strip().split('|') for r in open('../revision/entries.txt')]
lens=P('lens.txt').read_text().splitlines()
starts=[24,46,76,106,144,182,228,274]
seen=set()
def go(n,x,y,w,h,to):
 k=(n,x,y,w,h,to)
 if k not in seen:seen.add(k);e.links.append(list(k))
def seq(n):return sorted(T[str(n)],key=lambda v:(round(v[1],1),v[0]))
def prose(n,lo,hi):
 result=[]
 for x,y,k,d,v in seq(n):
  if not lo<y<hi:continue
  if not result or 55<x<79:result.append('')
  result[-1]+=v
 return result
def typeset(ss,x,lo,w,hi,z=12.9,f='r',color=K,air=1.62,indent=True):
 while True:
  pars=[wrap(('　　' if indent else '')+v,z,f,w-6) for v in ss]
  ct=sum(map(len,pars));sp=len(pars)-1
  if (ct-1)*z*air+sp*5<=hi-lo:break
  z-=.15
  if z<9.3:raise ValueError((e.pg,ss,ct))
 y=lo;dy=min(z*1.8,(hi-lo-5*sp)/max(1,ct-1))
 for a0 in pars:
  for st in a0:
   txt(x,y,st,z,f,color,w);y+=dy
  y+=5
 stats.append((e.pg,round(z,2),ct,round(y-dy-5,1)))
def fol(c=K):
 n=e.pg
 if 24<=n<312 and n not in starts:
  idx=sum(n>=m for m in starts)-1;rect(494 if n%2 else 0,51+idx*66,6,52,colors[idx])
 (rt if n%2 else txt)(464 if n%2 else 36,675,'%03d'%(n-8 if short and 20<=n<=327 else n),13,'n',c)
def opener(i,n):
 c,h=colors[i],light[i];v=seq(n);year,sect=[r[-1]for r in v[:2]]
 title,q=[r[-1]for r in v if 490<r[1]<570]
 page(c);txt(32,103,'0'+str(i+1),103,'n',h);rt(464,59,year,23,'n',B);rt(464,94,sect,12,'b',B)
 line(36,123,464,123,h);txt(34,171,title,32,'t',W,433);txt(36,207,q,16,'b',h,430)
 typeset(prose(n,571,748),36,242,428,320,12.6,'r',W,1.45,False)
 emblem(i,c,h);fol(W);link(32,130,440,75,n+2)
 page(B);head('时代切片　／　'+year,'0%d    FIELD NOTES'%(i+1),c)
 key=[0,9,16,20,28,None,145,171][i];t,desc=caps[i]
 if key!=None:
  photo(key,36,61,222,159)
  txt(278,89,t,15,'t',c,185);para(278,116,desc,179,11.4,18,'s',K)
  txt(278,193,imgs[str(key)]['credit'],9.3,'s',G,187);txt(278,211,imgs[str(key)]['license'],10,'b',c);link(278,198,155,17,imgs[str(key)]['terms']if imgs[str(key)]['terms'].startswith('https')else imgs[str(key)]['record'])
 else:
  for j in range(207):
   x=37+j%23*9.5;y=84+j//23*10
   rect(x,y,8,8,c if j<53 else 'DECABF')
   if j>=53:line(x+1,y+7,x+7,y+1,c,.6)
  txt(36,195,'在线 53 区',11,'b',c);rt(251,195,'离线 154 区',11,'b')
  txt(275,100,t,16,'t',c);para(275,129,desc,178,11.6,19,'s')
  link(36,63,425,149,json.load(open('../visual/references.json'))[5][0])
 line(36,232,464,232,c)
 txt(36,265,next(v[-1] for v in seq(n+1)if 90<v[1]<130),21,'t',K,429)
 typeset(prose(n+1,130,749),36,294,428,648,12.6,'r',K,1.53)
 fol(c)
def left(j,i):
 k,word,title,num,ref=A[j];n=int(num);a=T[num];c,h=colors[i],light[i];v=seq(n)
 page(B);txt(36,32,a[1][4],10.2,'b',c,245);rt(464,32,a[0][4],10.6,'b',c,179);line(36,43,464,43,c)
 txt(35,84,k,34,'n',c)
 en=next(r[-1] for r in a[2:5] if F[r[2]][0] in ('sans','italic'))
 w=txt(101,82,word,25,'t',K,max(154,min(255,350-wid(en,9,'s'))));rt(464,81,en,11,'s',G,350-w)
 detail=''.join(r[-1]for r in v if 122<r[1]<177 and r[0]>85)
 tag,eg,_,_=E[j]
 keys=groups[n]
 if len(keys)>1:
  typeset([detail],36,104,224,146,11,'s',K,1.27,False)
  typeset([tag+'　'+eg],271,104,193,146,10.8,'s',c,1.27,False)
  line(261,94,261,146,gray)
  w=440/len(keys)-12
  for a,key in enumerate(keys):
   x=36+a*(w+12);v=imgs[key]
   rect(x,155,w,91,'E8E8E2');photo(key,x,155,w,91)
   label={'11':'Altair 8800，2009 年展陈','n145':'BASIC 清单，2007 年展陈','nd189':'上恩加丁正字法，1857 年'}.get(key,v['subject'])
   txt(x,259,label,9.6,'b',K,w)
   if n==28:
    if a==0:credit(key,x,272,428)
   elif key=='nd188':txt(x,272,'S. Gabriel / Adrian Michael  /  PD',8.6,'s',G,w)
   elif key=='nr187':txt(x,272,'José Antonio González Nieto  /  CC BY 4.0',9.1,'s',G,w);link(x,261,w,13,v['terms'])
   else:credit(key,x,272,w)
  base=284
 elif keys:
  key=keys[0];v=imgs[key]
  rect(36,99,183,114,'E8E8E2');photo(key,36,99,183,114)
  txt(36,227,'Raven1，说明 2012，文件 2020'if n==206 else v['subject'],9.8,'b',K,183)
  if n==32:
   txt(36,241,'Smithsonian SI 83-14878  /  CC BY 2.0',9,'s',G,183);link(36,231,183,13,v['terms'])
  else:credit(key,36,241,183)
  typeset([detail],236,111,228,164,11.7,'s',K,1.34,False)
  line(236,173,464,173,gray)
  typeset([tag+'　'+eg],236,191,228,241,11.6,'r',c,1.34,False)
  base=252
 else:
  typeset([detail],36,108,428,135,11.8,'s',K,1.36,False)
  line(36,140,464,140,gray)
  if n==238:
   data=json.load(open('fashion.json'))
   for j0,hx in enumerate(data['samples']):
    x=42+44*(j0%4);y=145+32*(j0//4)
    e.p.insert_image((x,y,x+30,y+30),pixmap=fitz.Pixmap(fitz.csGRAY,28,28,bytes.fromhex(hx),False))
   txt(36,219,'Fashion-MNIST 测试集前八张',9.4,'b',c)
   txt(36,231,'28 × 28 像素   /   Zalando SE 2017   MIT',9,'s',G,187)
   link(36,143,187,90,data['source'])
  else:small(lens[j],c,h)
  line(233,153,233,226,gray)
  txt(249,161,tag,10.5,'b',c);typeset([eg],249,182,215,226,11.4,'r',K,1.36,False)
  base=238
 line(36,base,464,base,c)
 txt(35,base+35,title,21.4,'t',K,430)
 typeset(prose(n,296,745),36,base+65,428,644,13,'r',K,1.49)
 fol(c);link(31,45,438,47,int(ref))
def score():
 rect(0,0,500,263,K);txt(36,25,'图解　／　118',10,'b',M);rt(464,25,'更多的人',10,'b',M)
 txt(36,55,'同一个模型，六种写法，十二个成绩',17,'t',W)
 dotcol='90D5FF';disc(41,78,3.7,dotcol);txt(52,82,'从德语译入',10,'b',W)
 rect(147,74,7,7,Y);txt(163,82,'译成德语',10,'b',W);rt(464,82,'BLEU  /  Apertus-70B-Instruct',10,'s',W)
 for j in range(6):
  x=167+56*j;line(x,105,x,231,G,.6);mid(x,101,j*10,9,'m',B)
 for j,(t,v,u) in enumerate([('Rumantsch Grischun',27.8,44.7),('Sursilvan',15.2,37.3),('Sutsilvan',8.2,27.9),('Surmiran',10.5,34.3),('Puter',9.9,33.7),('Vallader',12.2,38.6)]):
  y=115+21.5*j;x=167+v*5.6;X=167+u*5.6
  txt(36,y+4,t,10.6,'b',W,124);line(x,y,X,y,'8697A7',1);disc(x,y,3.7,dotcol);rect(X-3.5,y-3.5,7,7,Y)
  rt(x-7,y+3.2,v,9.7,'m',dotcol);txt(X+7,y+3.2,u,9.7,'m',Y)
 txt(36,250,'据论文表 24。第一行是通用写法。BLEU 衡量译文与参考译文的匹配程度，分数并非正确率。',9.5,'s',B,428)
def right(j,i):
 k,word,title,num,ref=A[j];n=int(num)+1;v=seq(n);c=colors[i];page(W)
 if n==305:score()
 else:e.p.show_pdf_page(fitz.Rect(0,0,500,500*301/558),layer,n-1,clip=fitz.Rect(0,0,558,301))
 rect(0,266,500,6,W);rect(0,262,500,4,c)
 txt(36,297,next(r[-1]for r in v if 320<r[1]<350),18.5,'t',c,427)
 sy=next(y for x,y,k0,d,b in v if 515<y<618 and F[k0][0]=='bold' and x<50)
 typeset(prose(n,350,sy-.7),36,324,428,457,12.4,'r',K,1.44)
 rows=[(x,y,F[f][0],b)for x,y,f,d,b in v if sy-.6<y<618]
 title=rows[0][3].strip();tm=next((b for x,y,f,b in rows if f=='bold' and x>400),'')
 detail=''.join(b for x,y,f,b in rows if f!='bold')
 line(36,476,464,476,gray)
 txt(36,495,title,11.9,'b',c,206 if tm else 428)
 if tm:
  rt(464,495,tm,10,'b',c,108)
  if k in levels:
   _,_,duration,vals=levels[k]
   for pos,amp in enumerate(vals):
    height=max(.4,9*amp/max(vals));x=250+pos*1.17
    line(x,491-height,x,491+height,c,.87)
   txt(329,495,str(duration)+'s',9,'m',G)
 typeset([detail],36,515,428,563,11.5,'s',G,1.35,False)
 rect(0,586,500,62,B);rect(35,596,3,42,c)
 for q,b in enumerate(E[j][2:]):txt(49,612+q*21,b,13.4,'t',K,418)
 fol(c);link(30,6,443,33,int(ref))
 for m,x,y,X,Y,u in linksby[n]:
  if type(u)==str:go(n,34,478,430,88,u)
def overview():
 page(W);head('全球开源科技简史','1949   -   2026')
 txt(36,103,'篇目总览',29,'t');rt(464,100,'八篇　／　一百二十个词条',11,'b',G)
 for j,(label,pg) in enumerate([('前言',4),('自序',10),('全书目录',20),('阅读指南',22),('全书结语',312),('八篇对读',314),('联合年表',322),('三条主线对读',324),('史料选读',326),('从原件读历史',372),('人物索引',388),('中英文词条索引',392)]):
  x=36+j%2*225;y=135+28*(j//2) if j<4 else 553+29*((j-4)//2)
  txt(x,y,label,11.5,'b');rt(x+202,y,str(pg).zfill(3),14,'n',G);link(x,y-17,202,24,pg)
 for i,n in enumerate(starts):
  v=seq(n);y=178+44*i;cc=colors[i];rect(36,y,37,39,cc)
  mid(54.5,y+26,'0'+str(i+1),19,'n',W);txt(87,y+25,next(r[-1]for r in v if 490<r[1]<510),14.2,'t',K,213)
  rt(405,y+25,v[0][-1],12,'b',cc);rt(463,y+26,'%03d'%n,17,'n',cc);link(33,y,432,40,n)
 fol()
def document(n):
 i=(n-372)//2;c,h=colors[i],light[i]
 v=seq(n);page(K);head('从原件读历史　／　0'+str(i+1),'1949    -    2026',h)
 txt(36,84,v[2][-1],12,'b',h);txt(35,129,v[3][-1],29,'t',W)
 w=txt(34,240,v[4][-1],104,'n',Y);txt(40+w,239,v[5][-1],13,'b',h,134)
 if i==0:
  for j in range(50):
   x=268+19.5*(j%10);y=157+21*(j//10)
   rect(x,y,15,18,B);line(x+3,y+5,x+12,y+5,c);line(x+3,y+9,x+12,y+9,c);line(x+3,y+13,x+9,y+13,c)
 if i==1:
  rect(260,165,203,78,h);path([(277,243),(277,263),(301,243)],h,0,h)
  txt(278,215,'?',54,'n',K);txt(318,211,'RFC 3',27,'m',K)
 if i==2:
  line(246,216,452,216,h,2)
  for k in range(4):
   x=246+k*66;disc(x,216,5,Y);mid(x,192,['交付','一年','两年','三年'][k],11,'b',B)
  path([(446,211),(454,216),(446,221)],h,2)
  mid(348,246,'至少三年',11,'b',Y)
 if i==3:
  for j,vv in enumerate(['客户端','服务器','公共代码库']):
   x=264+(j%2)*108;y=162 if j<2 else 224;ww=91 if j<2 else 199
   rect(x,y,ww,36,h if j<2 else Y);mid(x+ww/2,y+23,vv,12,'b',K)
   if j<2:line(x+45,198,x+45,224,h,2)
 if i==4:
  disc(308,210,55,h);disc(308,210,18,K);disc(308,210,11,Y);disc(308,210,8,K)
  rect(374,182,86,58,Y);mid(417,216,'绘图程序',12,'b',K);line(341,210,374,210,Y,3)
 if i==5:
  for j in range(2):
   y=177+j*64;line(262,209,330,y,h,2);disc(330,y,6,Y)
   txt(348,y+5,['甲改闭馆日','乙改开馆时间'][j],12,'b',B)
  disc(262,209,8,Y);txt(216,213,'旧稿',11,'b',B)
 if i==6:
  line(248,208,432,208,h,2)
  for x,u,w0 in [(258,'2019','代码公开'),(423,'2021','资产捐赠')]:
   disc(x,208,6,Y);mid(x,187,u,21,'n',B);mid(x,242,w0,12,'b',h)
 if i==7:
  for j in range(6):rect(259+j*35,183,29,38,h if j<4 else Y)
  mid(326,249,'Qwen  × 4',12,'b',h);mid(430,249,'Llama  × 2',11,'b',Y)
 line(36,287,464,287,h)
 txt(36,328,v[6][-1],16.6,'t',Y,428)
 paras=[]
 for x,y,k,d,st in v:
  if 395<y<740:
   if not paras or y-prev>32:paras.append('')
   paras[-1]+=st;prev=y
 typeset(paras,36,364,428,624,13.6,'r',B,1.54,False)
 i0=[1,9,30,36,52,65,103,116][i];dst=int(A[i0-1][3])
 line(36,644,464,644,G);rt(464,672,'对读　%03d　%s　／　%03d'%(i0,A[i0-1][1],dst),10,'b',h);link(176,646,290,37,dst)
 fol(B)

def appendix(n):
 i=sum(n>=j for j in starts)-1
 c=colors[i] if 24<=n<312 else K
 dark=n in range(372,388,2)
 page(K if dark else W)
 scale=500/558;dy=-4
 if 326<=n<=371:scale=.875;dy=-2
 off=(500-scale*558)/2
 e.p.show_pdf_page(fitz.Rect(off,dy,500-off,dy+scale*760),layer,n-1,clip=fitz.Rect(0,0,558,760))
 if not dark:
  if 326<=n<=371:
   ix=max([ii for ii,r in enumerate(A) if int(r[-1])<=n]);i=sum(int(A[ix][3])>=j for j in starts)-1
   rect(494 if n%2 else 0,51+i*66,6,52,colors[i])
 ends=[44,74,104,142,180,226,272,310]
 if not short and (n in ends or 314<=n<=321):
  end=n in ends
  ix=ends.index(n) if end else n-314
  dest=([28,68,102,112,188,178,270,308] if end else [30,64,86,130,170,186,244,308])[ix]
  cc=colors[ix];line(36,620,464,620,cc,.7)
  for z,(label,target) in enumerate([(A[D[dest]][1],dest),('八篇对读' if end else '篇末回望',314+ix if end else ends[ix]),('从原件读历史',372+2*ix)]):
   x=36+149*z
   txt(x,642,str(target).zfill(3),13,'n',cc);txt(x+24,642,label,10.7,'b',cc,105);link(x,625,128,25,target)
 fol(B if dark else c)
 for m,x,y,X,H,u in linksby[n]:go(n,off+x*scale,dy+y*scale,(X-x)*scale,(H-y)*scale,u)
def titlepage():
 page(B);head('第一部　／　知识与创新','1949   -   2026',colors[0])
 txt(34,127,'全球开源科技简史',43,'t',K);txt(36,159,'A BRIEF HISTORY OF OPEN SOURCE TECHNOLOGY',15,'n',colors[0]);txt(36,213,'王  伟　著',15,'t');link(30,66,439,150,4)
 photo('nd203',36,243,428,221)
 txt(36,489,'五孔和八孔穿孔纸带，2010 年摄',12,'b',colors[0])
 credit('nd203',362,489,103)
 line(36,505,464,505,gray)
 para(36,531,'封面上，孔眼是一幅图案。在纸带上，孔眼是一串指令或数据。翻到第 %s 页，可以看到当年读纸带的机器。'%('20' if short else '28'),422,12.3,20,'r',K)
 link(36,510,428,48,28)
 para(36,587,'图注中的年份指拍摄或作品年代。PD 表示来源标注为公有领域。图像取自维基共享资源，点图可查原件。未署名的图解为本书绘制。',426,10.5,16,'s',G)
 para(36,629,'播客旁的短线记录从标注时刻起一小段原声的相对强弱。每段单独定标，不能用来比较两期节目的音量。',426,10.5,16,'s',G)
 fol()
def returnvisit():
 page(B);head('全书结语　／　从知识到本领','1949   -   2026')
 txt(36,91,'下一位创造者是谁？',26,'t')
 typeset(prose(313,120,635),36,120,428,448,12.8,'r',K,1.5)
 txt(36,484,seq(313)[-2][-1],18,'t',colors[0])
 for j,key in enumerate(groups[313]):
  x=36+147*j;photo(key,x,507,134,90)
  txt(x,612,imgs[key]['subject'],9.8,'b',K,134)
 txt(36,637,'再访剑桥机房',10,'b',colors[0]);credit(groups[313][0],180,637,284)
 fol()
def back():
 page(K);ribbon(246,325,.95);txt(36,54,'全球开源科技简史',16,'b',W);rt(464,54,'1949 — 2026',17,'n',M)
 txt(36,533,'一张数表留下答案，',26,'t',W)
 txt(36,576,'一段程序还能帮后来的人解新题。',26,'t',W,425)
 line(36,620,464,620,M);txt(36,654,'王 伟　／　知识与创新',11,'b',B);rt(464,654,'八篇　／　120 个核心词条　　2027 年 1 月',10,'b',M)
begin();stats=[];linksby={n:[r for r in L if r[0]==n]for n in range(1,401)}
if __name__=='__main__':
 cover();link(20,70,460,550,2);overview();titlepage()
D={int(v[3]):j for j,v in enumerate(A)}
if __name__=='__main__':
 for n in range(4,400):
  i=sum(n>=j for j in starts)-1
  if n in starts:opener(i,n)
  elif n-1 in starts:continue
  elif n in range(372,388,2):document(n)
  elif n==313:returnvisit()
  elif n in D:left(D[n],i)
  elif n-1 in D:right(D[n-1],i)
  else:appendix(n)
  assert e.pg==n+int(n in starts),n
 back();e.toc=C
 print('typeset',sorted(stats,key=lambda a0:a0[1])[:8])
 P('build/metrics.json').write_text(json.dumps([e.links,e.photolog,stats,e.rows],ensure_ascii=False))
 output('atlas')
