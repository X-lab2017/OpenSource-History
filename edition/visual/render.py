import math,fitz,io,json,csv,functools,os,hashlib,random,re
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools import subset
from PIL import Image
from math import sin,cos,pi
P=Path
OUT=P('build');OUT.mkdir(exist_ok=True)
root=P(os.getenv('BOOK_FONTS','/usr/share/fonts'))
files={s:root/'opentype/noto'/('Noto'+('Serif' if s in ['r','t'] else 'Sans')+'CJK-'+('Bold' if s in ['b','t']else 'Regular')+'.ttc') for s in 'rtsb'}
files.update({'n':root/'truetype/artifacts/barlow-condensed/BarlowCondensed_700Bold.ttf','m':root/'truetype/artifacts/dm-mono/DMMono_400Regular.ttf'})
ff={s:TTFont(f,fontNumber=2 if s in 'rtsb'else -1,lazy=True)for s,f in files.items()}
maps={s:f.getBestCmap()for s,f in ff.items()}
@functools.lru_cache(None)
def a(s,c):
 f=ff[s];g=maps[s][ord(c)];return f['hmtx'][g][0]/f['head'].unitsPerEm
def wid(t,z,s):return sum(a(s,c)*z for c in t)
def rgb(h):return tuple(bytes.fromhex(h)[j]/255 for j in range(3))
K='102336';W='FFFFFF';B='FBF8F0';G='465769';gray='CDD4D2';Y='FFD15D';R='CE482F';M='89E0C8'
colors=['006557','9D371C','493C85','154D8A','00636C','932D3F','753556','1E4770']
light=['86EAC5','FFBE67','D4B9FF','97D9F7','FFE37D','FFBDA7','FFBDD5','ABDFE7']
imgs={v['id']:v for v in csv.DictReader(open('images.csv'))}
for v in imgs.values():assert hashlib.sha256(P('assets/'+v['id']+'.jpg').read_bytes()).hexdigest()==v['sha256']
data=P('stories.txt').read_text().splitlines()
S=[data[i].split('|')+[data[i+1:i+5]] for i in range(0,40,5)]
def begin():
 global d,rows,toc,links,photolog
 d=fitz.open();rows=[];toc=[];links=[];photolog=[]
def page(bg=B,name=None):
 global p,pg
 p=d.new_page(width=500,height=700);pg=len(d);rows.append([])
 rect(0,0,500,700,bg)
 if name:toc.append([1,name,pg])
def rect(x,y,w,h,c):
 p.draw_rect((x,y,x+w,y+h),color=None,fill=rgb(c))
def path(pts,c,z=1,fill=None):
 p.draw_polyline(pts,color=rgb(c) if z else None,width=z,closePath=bool(fill),fill=rgb(fill) if fill else None)
def line(x,y,u,v,c=K,z=.8):path([(x,y),(u,v)],c,z)
def disc(x,y,r,c):p.draw_circle((x,y),r,color=None,fill=rgb(c))
def dots(vals):
 sh=p.new_shape()
 for x,y,r,c in vals:
  sh.draw_circle((x,y),r);sh.finish(color=None,fill=rgb(c))
 sh.commit()
def txt(x,y,t,z=12,s='s',c=K,w=None,al='l'):
 t=str(t)
 if w:z=min(z,z*w/max(.01,wid(t,z,s)))
 length=wid(t,z,s);x-=length*({'l':0,'r':1,'c':.5}[al])
 if x<-.1 or x+length>500.1 or y>697 or z<7.65:print('CHECK',pg,t[:16],round(z,1),x,length)
 rows[-1].append((x,y,t,z,s,c))
 return length
def mid(x,y,t,z=12,s='s',c=K,w=None):txt(x,y,t,z,s,c,w,'c')
def rt(x,y,t,z=12,s='s',c=K,w=None):txt(x,y,t,z,s,c,w,'r')
def wrap(t,z,f,w):
 ls=[];l=''
 for v in re.findall('[a-zA-Z0-9]+(?:[./–-][a-zA-Z0-9]+)*|.',t):
  if wid(l+v,z,f)>w and v not in '、，。？！；”）》）％：’.,':
   j=len(l)
   if l[-1]in '“（《‘':j-=1
   ls.append(l[:j].strip());l=l[j:]
  l+=v
 if l.strip():ls.append(l.strip())
 return ls
def para(x,y,t,w=418,z=13,lh=21,f='r',c=K):
 for l in wrap(t,z,f,w):txt(x,y,l,z,f,c);y+=lh
 return y
def photo(k,x,y,w):
 k=str(k);img='assets/'+k+'.jpg';u,v=Image.open(img).size;h=w*v/u
 p.insert_image((x,y,x+w,y+h),filename=img)
 photolog.append((pg,k,round(u*72/w),round(y+h)))
 return y+h
def link(x,y,w,h,url):links.append([pg,x,y,w,h,url])
def head(a,b,col=K):
 txt(36,36,a,10,'b',col,300);rt(464,36,b,10,'m',col,160);line(36,49,464,49,col,.75)
def foot(c=K):
 if pg%2:rt(465,673,'%02d'%pg,14,'n',c)
 else:txt(35,673,'%02d'%pg,14,'n',c)
def output(file):
 fx={}
 for s,f in ff.items():
  cs=''.join(sorted(set(''.join(t for rs in rows for _,_,t,_,ss,_ in rs if s==ss))))
  if not cs:continue
  src=files[s];raw=src
  if src.suffix=='.ttc':
   raw=OUT/(s+hashlib.sha1(cs.encode()).hexdigest()[:10]+'.otf')
   if not raw.exists():
    ft=TTFont(src,fontNumber=2);o=subset.Options();o.retain_gids=True;o.recalc_timestamp=False
    sub=subset.Subsetter(options=o);sub.populate(text=cs);sub.subset(ft);ft.save(raw)
  fx[s]=raw
 prefix='guide' if file=='plan' else 'design'
 refs={}
 for q,rs in zip(d,rows):
  cmd=['BT'];used=set()
  for x,y,t,z,s,c in rs:
   if s not in used:
    if s not in refs:refs[s]=q.insert_font(fontname=prefix+s,fontfile=str(fx[s]))
    else:d.xref_set_key(int(d.xref_get_key(q.xref,'Resources')[1].split()[0]),'Font/'+prefix+s,str(refs[s])+' 0 R')
    used.add(s)
   cmd.append('/%s %.3f Tf %.4f %.4f %.4f rg'%(prefix+s,z,*rgb(c)))
   for ch in t:
    gi=ff[s].getGlyphID(maps[s][ord(ch)])
    cmd.append('1 0 0 1 %.3f %.3f Tm <%04X> Tj'%(x,700-y,gi));x+=a(s,ch)*z
  ref=d.get_new_xref();d.update_object(ref,'<<>>');d.update_stream(ref,('\n'.join(cmd)+'\nET').encode())
  d.xref_set_key(q.xref,'Contents','['+' '.join(f'{i} 0 R' for i in q.get_contents()+[ref])+']')
 print(file,len(d),photolog,flush=True)
 for sp in [True,False]:
  if file=='plan' and sp:continue
  out=fitz.open() if sp else d
  def num(n):return n//2 if sp else n-1
  def offset(n):return 500 if sp and n%2 and n>1 else 0
  if sp:
   for n,q in enumerate(d,1):
    x=offset(n)
    if not x:sheet=out.new_page(width=500 if n in [1,len(d)] else 1000,height=700)
    sheet.show_pdf_page(fitz.Rect(x,0,x+500,700),d,n-1)
  for n,x,y,w,h,url in links:
   x+=offset(n);args=dict(kind=1,page=num(url),to=fitz.Point(offset(url),0))if type(url)==int else dict(kind=2,uri=url)
   out[num(n)].insert_link(dict(args,**{'from':fitz.Rect(x,y,x+w,y+h)}))
  out.set_toc([[l,t,num(n)+1] for l,t,n in toc])
  out.set_metadata({'title':'全球开源科技简史 · '+('视觉样书' if file=='book' else '全书视觉设计方案'),'author':'王伟 · X-lab'})
  out.save(OUT/(file+('spread'if sp else '')+'.pdf'),garbage=3,deflate=True)
  if sp:out.close()
 d.close()
def ribbon(cx,cy,s=1):
 # Crossing paths form a continuously varying paper tape.
 for i,col in enumerate(['184B70','237F9C','58C3B8','C6EACD','F5BD4F','EC6342']):
  pts=[]
  for j in range(201):
   t=j/200;u=600*t-300
   v=(i-2.5)*39+(-.38*u+70*sin(t*2*pi+.52*i))
   pts.append((cx+s*u,cy+s*v*.76))
  path(pts,col,s*25)
  dots([(x,y,s*3.1,K)for j,(x,y) in enumerate(pts)if j%5==0 and (j+i*7)%13<8])
def cover():
 page(K,'封面')
 ribbon(250,430)
 txt(35,47,'X–LAB    /    HISTORY OF TECHNOLOGY',10,'m',M)
 rt(465,48,'1949 — 2026',15,'n',W)
 line(35,62,465,62,M)
 txt(32,155,'全球开源',76,'t',B)
 txt(32,241,'科技简史',76,'t',B)
 txt(365,145,'A BRIEF',16,'n',Y);txt(365,164,'HISTORY OF',16,'n',Y);txt(365,183,'OPEN SOURCE',16,'n',Y);txt(365,202,'TECHNOLOGY',16,'n',Y)
 txt(365,236,'王 伟   著',13,'b',B)
 rect(0,593,500,107,K)
 txt(36,631,'更多的人，更高的起点，更多的可能',17,'t',B)
 txt(36,663,'视觉样书     /     八篇选读',11,'s',M);rt(465,663,'01     ·     2027',11,'m',M)
 page(B,'读这本书')
 head('写在前面','READER’S GUIDE'.replace('’',"'"))
 txt(36,126,'同一卷纸带，',34,'t');txt(36,174,'可以交到谁的手里？',34,'t')
 y=233
 for st in ['一部计算机的照片，能让人看见它曾占去多大一间屋子。可要弄清哪一部分工作能带出这间屋子，得把目光移到桌边的那卷纸带上。','几十年以后，换成一套中文字体、一处路口的资料、一张盛花日期表，问题又回来了。后来的人接到了什么？凭着手里这一份，他还能替大家做些什么？','从全书八篇里各挑一个词条，依年代排在一起。你可以先读故事，也可以先去看图。遇到一个不大相信的数字，试着照图算一遍。']:
  y=para(37,y,st,420,14,24)+12
 line(36,566,464,566)
 txt(36,600,'读图时，留意三种提示',14,'b')
 for i,(t,u)in enumerate([('实物','认清物件和年代'),('示意','试着换一个条件'),('数据','查单位与出处')]):
  x=36+146*i;txt(x,629,t,11,'b',colors[0]);txt(x+30,629,u,10,'s')
 foot()
 page(W,'样书目录')
 head('样书目录','CONTENTS   /   08')
 txt(36,102,'八次交接',30,'t');rt(464,101,'篇首    词条',10,'b')
 for i,v in enumerate(S):
  y=139+61*i;rect(36,y-13,5,43,colors[i]);txt(55,y+11,'%02d'%(i+1),26,'n',colors[i])
  txt(99,y+2,v[5],14,'b');txt(99,y+24,v[0]+'　'+v[1],11,'s',G)
  for j in range(2):
   num=4+i*4+2*j;rt(423+j*40,y+11,'%02d'%num,16,'n',colors[i]);link(386+j*40,y-17,40,50,num)
  link(40,y-17,346,50,4+i*4)
 line(36,625,464,625);txt(36,648,'36   播客里的开源　　　　38   史料与图版',11,'b');link(36,629,147,27,36);link(195,629,175,27,38);foot()
def emblem(i,c,h):
 if i==0:
  for j in range(6):
   y=395+j*42;rect(0,y,500,34,h if j!=3 else Y)
   dots([(x*18+5,y+8.5+8.5*k,2 if k==1 else 3.35,c) for x in range(28)for k in range(3)if k==1 or ((x+7)*(k+5)+j*4)%17<10])
 if i==1:
  for j in range(4):
   for l in range(8):
    x=57+l*55;y=392+j*69
    disc(x,y,18,h if (l+j)%5!=1 else B);disc(x,y,13,c)
    y1=y+(12 if (l*j+3*l+j)%7<4 else -12);line(x,y,x,y1,B,4);disc(x,y1,5,Y)
    line(x-8,y+29,x+8,y+29,h,2)
 if i==2:
  for j in range(10):
   x=263-12*j;y=346+22*j;col=h if j%3 else Y
   path([(x,y),(x+189,y),(x+189,y+100),(x,y+100)],c,1.6,col)
   path([(x,y),(x+95,y+67),(x+189,y)],c,1.6)
   line(x,y+100,x+66,y+47,c,1.4);line(x+189,y+100,x+123,y+47,c,1.4)
 if i==3:
  for j in range(4):
   for l in range(7):
    x=-35+l*83+12*j;y=341+j*76
    if x<0 or x>427:continue
    rect(x,y,73,68,h if (j,l)not in [(0,1)]else Y)
    rect(x+5,y+4,63,56,c)
    mid(x+37,y+45,['1234567','QWERTYU','ASDFGHJ','ZXCVBNM'][j][l],31,'n',W)
 if i==4:
  for l in range(-2,10):line(l*60,362,l*60+134,640,'39838B',1.4)
  for l in range(6):line(0,440+l*39,500,361+l*39,'39838B',1.3)
  for j in range(5):path([(x,500+44*sin(x/77)+6*j) for x in range(0,502,5)],h,2.6)
  pts=[(0,603),(96,586),(130,533),(221,520),(272,408),(372,391),(437,447),(500,438)]
  path(pts,Y,4)
  for x,y in pts[1:-1]:disc(x,y,8,Y);disc(x,y,4,c)
 if i==5:
  for j in range(12):
   for l in range(20):
    if (4<=l<=15 and (j in [0,5,11]or l in [4,15])):rect(l*25+1,354+j*25,22,22,Y if j==5 else B)
    else:rect(l*25+10,363+j*25,4,4,h)
 if i==6:
  for x,y,r in [(102,406,50),(378,502,140),(151,593,77),(247,402,29),(29,520,21),(256,625,27)]:
   for j in range(5):
    u=j*pi*2/5
    def at(a,b):return (x+r*(a*cos(u)-b*sin(u)),y+r*(a*sin(u)+b*cos(u)))
    pts=[at(0,0),at(.14,-.22),at(.5,-.345),at(.77,-.32),at(1,-.15),at(.89,0),at(1,.15),at(.77,.32),at(.5,.345),at(.14,.22)]
    path(pts,c,1,h if r>35 else Y);line(x,y,*at(.65,0),c,.8);disc(*at(.65,0),r*.031,c)
   disc(x,y,r*.13,Y)
 if i==7:
  for j in range(24):
   path([(x,419+8*j+31*sin(x/103+j/13)+42*cos(x/47-j*.045)+10*sin(x/14+j/9))for x in range(0,502,3)],h if j not in [3,12,21] else Y,1.4 if j%3 else 2.5)
caps=[('剑桥，1948 年 6 月','EDSAC I 还在建造中。隔年五月，机房日志记下了一次特别的试印。'),('一台配上终端的牛郎星','这台 1975 年的套件机旁接有电传打字机。先看左边的开关，想象一下没有右边这台设备时，怎样输入一个数。'),('理查德·斯托曼','2008 年，法国圣艾蒂安。距离他把 GNU 的招募信发到新闻组，已过了二十五年。'),('林纳斯·托瓦兹','2014 年，德国杜塞尔多夫，LinuxCon Europe 大会。'),('带着纸笔去画地图','2013 年，菲律宾瓜瓜镇。参加开放街图培训的学员在街头调查。九年前，项目从英国起步。'),('一张制字进度表','2005 年 4 月 10 日，文泉驿的早期统计。下图按完成方式分组，每一格代表一个汉字分区。'),('江户的春天','歌川广重画中的赏樱人和富士山。画的是江户，下一页讲的花期记录来自京都。'),('山谷里的语言','瑞士格劳宾登州的特鲁普春山谷，摄于 2007 年。照片呈现地理环境，不划分语言边界。')]
def opener(i,v):
 c,h=colors[i],light[i]
 def title():
  page(c,v[5] if pg%2 else None)
  txt(33,128,'%02d'%(i+1),128,'n',h);rt(462,64,v[4],23,'n',B)
  rt(462,114,'第'+'一二三四五六七八'[i]+'篇',15,'b',B)
  line(37,153,463,153,h);txt(34,220,v[5],35,'t',W,433)
  txt(37,265,v[6],18,'b',h,430)
  emblem(i,c,h);foot(B)
 def plate():
  page(B,v[5] if pg%2 else None)
  head('时代切片　／　'+v[4],'0%d    FIELD NOTES'%(i+1),c)
  k=[0,9,16,20,28,None,145,171][i];title,desc=caps[i]
  if i in [3,6]:
   end=photo(k,36,75,230);txt(296,109,title,16,'t',c,170);para(296,146,desc,163,12.4,21,'s')
   line(296,265,464,265,c)
   para(296,293,v[7],166,12.2,20)
   y=458
  else:
   if k is not None:
    end=photo(k,58 if i==0 else (53 if i in [1,4] else 36),70,383 if i==0 else (393 if i in [1,4] else 428))
    txt(36,end+25,title,15,'b',c)
    end=para(36,end+48,desc,420,11.2,17,'s',G)
   else:
    txt(36,104,title,21,'t',c);para(36,137,desc,420,12,19,'s')
    for k0 in range(207):
     x=37+(k0%23)*18.7;y=192+(k0//23)*18.7
     rect(x,y,15,15,c if k0<53 else 'DFC7BD')
     if k0>=53:line(x+2,y+13,x+13,y+2,c,.65)
    txt(36,393,'53 区在线编辑',14,'b',c);rt(463,393,'154 区离线编辑',14,'b')
    end=415
   z=14 if end<399 else 12.4
   y=para(36,end+22,v[7],424,z,z*1.6)
   if y>541:print('PLATE',pg,y)
  for j,t in enumerate(v[8:11]):
   year,t=t.split(' ',1);y=534+39*j
   line(36,y,464,y,gray);txt(36,y+26,year,19,'n',c);txt(110,y+25,t,12,'s',K,354)
  foot(c)
 if i%2==0 or i==6:title();plate()
 else:plate();title()
def article(i,v):
 c=colors[i];page(W,v[0]+'  '+v[1])
 head(v[5],v[3],c)
 txt(35,102,v[0],46,'n',c);txt(115,97,v[1],26,'t',K,350)
 txt(116,119,v[2],10,'m',c)
 y=para(37,155,v[13],423,12,18,'s',G)
 txt(36,229,v[11],24,'t',K,430)
 ps=v[18];z=14.2
 while True:
  z-=.05;lh=z*1.61;count=sum(len(wrap(l,z,'r',425)) for l in ps)
  if count*lh<=307:break
 y=268
 for l in ps:y=para(37,y,l,425,z,lh)+9
 print('TYPE',pg,round(z,1),round(y))
 line(36,604,464,604,c,1.4)
 txt(36,631,v[16],14.2,'b',c,426);txt(36,653,v[17],14.2,'b',c,426);foot()
 page(B);head('图解　／　'+v[0]+'　'+v[1],'0%d   /   FIGURE'%(i+1),c)
 txt(36,108,v[12],23,'t',K,428)
 draw(i,c,light[i]);foot()
def draw(i,c,h):
 if i==0:
  txt(36,151,'1949 年 5 月　／　日志记下的计算范围',12,'b',c)
  for j,(t,u,val) in enumerate([('09','用时 40 分钟',4759),('10','换用另一种算法，用时 60 分钟',5711),('10','试印 50 份，范围缩至一千以内',1000)]):
   y=194+64*j;txt(36,y,t,22,'n',c);txt(67,y,'日',11);txt(99,y-5,u,11,'s');rect(99,y+7,319,11,'DEDCD0');x=319*val/5711;rect(99,y+7,x,11,c if j<2 else R);txt(103+x,y+18,str(val),14,'n',K)
  line(36,376,464,376,c)
  end=photo(2,36,399,213)
  txt(270,416,'桌边的纸带',16,'b',c)
  para(270,447,'1948 年，伦威克俯身操作五孔纸带阅读器。纸上的孔位可以表示指令。换一条纸带，同一台机器就能做另一种计算。',190,12.4,20)
  para(36,607,'试着在短表后面接着算。998 到 1000 都能被 2 或 3 整除，最大的素数停在 997。图中横条表示算到哪里，不表示用了多久。',422,11.5,18,'s',G)
 if i==1:
  txt(36,149,'1975 年 3 月 5 日　／　首次聚会',12,'b',c)
  for j in range(32):
   x=53+j%8*38;y=191+j//8*38
   disc(x,y,13.5,c if j<6 else 'D9D4C7')
   if j<6:mid(x,y+4,j+1,10,'b',W)
  txt(357,227,'6',56,'n',c);txt(390,227,'/ 32',27,'n',K)
  txt(349,258,'已有系统运转',12,'b',c)
  para(36,351,'一圆代表一名到会者。深色六人已让自己的系统运转。其余二十六人中，谁正在等零件，谁还在画图纸，会讯没有逐一说明。',420,12.2,20)
  end=photo(11,36,408,428)
  txt(36,end+22,'开关与指示灯　／　计算机历史博物馆藏牛郎星 8800',11,'b',c)
  txt(36,end+42,'今天看一眼键盘就能找到的数字，当时得靠一排开关来表示。',11.3,'s',G)
 if i==2:
  txt(36,149,'招募信的三次转折　／　按原信内容重排',12,'b',c)
  rect(36,172,428,92,c)
  txt(52,202,'27 SEP 1983',18,'n',W);txt(52,228,'net.unix-wizards     /     net.usoft',12,'m',h)
  line(62,284,62,501,c,1.7)
  for j,(t,u)in enumerate([('先给自己出道题','能不能继续使用电脑，也保留把好程序分给朋友的自由？'),('再把工具凑成一套','只有一件工具，仍要依赖别人的系统。把操作系统和常用工具也写出来，朋友才有完整的一套可用。'),('最后给读信人留个位置','会写程序的人可以认领一部分工作。其他人也可以提供机器，或是资助开发。')]):
   y=303+j*94;disc(62,y-6,14,c);mid(62,y-2,str(j+1),12,'b',W)
   txt(94,y,t,15,'b',c);para(94,y+23,u,355,12.2,19)
  line(36,568,464,568,c)
  para(36,599,'信里写的是打算。斯托曼到 1984 年才正式动手。读一封早年的公开信，先把作者希望发生的事，和后来真正发生的事分开。',425,12,19,'s',G)
 if i==3:
  txt(36,148,'Linux 0.11　／　键盘表节选',12,'b',c)
  for j,(t,u)in enumerate([('芬兰式','!"#$%'),('美式','!@#$%')]):
   y=180+j*156;txt(36,y+15,t,14,'b',c)
   for l in range(5):
    x=36+66*l
    rect(x,y+36,60,69,'B6B9BC');rect(x,y+32,60,67,Y if l==1 else 'E3E5E1')
    mid(x+30,y+65,u[l],25,'m');mid(x+30,y+89,l+1,13,'m',G)
   line(365,y+68,388,y+68,c,1.4);mid(429,y+82,u[1],44,'m',c)
   mid(429,y+112,['双引号','邮件地址符号'][j],10,'s',G)
  rect(36,483,428,56,c);mid(250,518,'Shift   +   2',21,'m',W)
  para(36,576,'两排只看第二格。数字键的位置没有动，换挡时查的表换了。这里画的是当年的两张表，今天你的电脑还可以在设置中切换键盘布局。',420,13,21)
 if i==4:
  txt(36,149,'路口示意　／　从 A 出发，能不能直接转到 B？',12,'b',c)
  for j in [0,1]:
   x=36+220*j;y=182;rect(x,y,208,240,'E0E8D9')
   for a0 in [16,63,145,173]:
    for b0 in [18,57,178,205]:rect(x+a0,y+b0,18 if a0>100 else 23,16,'C7D3BD')
   rect(x+81,y,46,240,W)
   if j:rect(x,y+91,208,65,'B7C8B7')
   rect(x,y+94,208,52,W)
   for a0 in range(7):line(x+a0*30,y+120,x+11+a0*30,y+120,'C8C9C7',1.3)
   if j:
    for b0 in [94,146]:line(x,y+b0,x+208,y+b0,G,2.6)
    line(x+104,y+214,x+104,y+161,c,4)
    line(x+92,y+161,x+116,y+161,R,5)
   else:
    path([(x+104,y+214),(x+104,y+120),(x+176,y+120)],c,4)
    path([(x+158,y+111),(x+169,y+120),(x+158,y+129)],c,3)
    disc(x+104,y+120,8,c)
   for u,v,l in [(104,214,'A'),(183,120,'B')]:disc(x+u,y+v,12,c);mid(x+u,y+v+4,l,12,'b',W)
   txt(x,456,('平交路口','立交桥')[j],16,'b',c)
   para(x,485,('两条路共用一个路口。假定允许转弯，从 A 可以转向 B。','横向的路在桥上。桥边没有匝道，走到桥下也上不去。')[j],198,12.6,20)
  line(36,566,464,566,c)
  para(36,598,'画路的人还要多做一步，把两条路在哪里相接记录下来。下一次有人请地图指路，软件才能判断，这个十字能不能走通。',416,12,19,'s',G)
 if i==5:
  txt(36,151,'十行十列的点阵　／　教学示意',12,'b',c)
  for j in [0,1]:
   x=36+j*225
   for a0 in range(10):
    for b0 in range(10):
     on=(1<=a0<=8 and b0 in [0,9])or (a0 in [1,2,7,8])
     change=a0 in [3,4,5,6] and b0==1+j*2
     rect(x+a0*20,192+b0*20,18.5,18.5,R if change else K if on else 'E8E4D9')
   txt(x,422,['中横挨着上横','中横向下移两格'][j],14,'b',c)
   mid(x+95,511,'星期',33,'t',K)
   for a0 in range(10):
    for b0 in range(10):
     if (1<=a0<=8 and b0 in [0,9])or a0 in [1,2,7,8]or a0 in [3,4,5,6]and b0==1+j*2:rect(x+131+3*a0,485+3*b0,3.01,3.01,K)
  line(36,556,464,556,c)
  para(36,589,'红色四格是同一笔。把图缩到一行字那么小，再看看哪边像“日”。这里特意把笔画画粗，供你试读。真实字库还须为不同字号分别校字。',422,12.4,20,'s',G)
 if i==6:
  txt(36,148,'京都山樱　／　三种证据，三种处理',12,'b',c)
  for j,(t,u,v0)in enumerate([('明记盛花','保留日期','按记载换算，注明出处。'),('只记花宴','另作标记','保留线索，单独检查它对结果的影响。'),('未见记录','留空','这一年缺的是记录，不能算作没有开花。')]):
   y=208+j*79
   if j==0:disc(58,y,13,c)
   elif j==1:path([(58,y-14),(72,y),(58,y+14),(44,y),(58,y-14)],c,2)
   else:line(45,y,71,y,c,2)
   txt(89,y+6,t,15,'b',c);txt(200,y-3,u,13,'b')
   txt(200,y+20,v0,11.6,'s',G,262)
  rect(36,422,428,123,c)
  txt(51,450,'1923 年的盛花日　／　2026 年 11 月修订',11.6,'b',W)
  txt(54,508,'4 月 7 日',29,'t',W);line(210,496,269,496,h,2);path([(259,487),(269,496),(259,505)],h,2);txt(309,508,'4 月 8 日',29,'t',h)
  para(36,581,'坚田元喜等人重查旧报纸和早期报告，把表上的一天往后挪了。旧日期仍留在修订说明里。两个人若画出不同的曲线，先问问各自拿的是哪一版。',423,12.1,20)
 if i==7:
  txt(36,145,'Apertus-70B-Instruct　／　BLEU 分数',12,'b',c)
  disc(42,180,4.8,c);txt(56,184,'德语译入罗曼什语',11.6,'s')
  rect(258,175,10,10,R);txt(278,184,'罗曼什语译成德语',11.6,'s')
  for l in range(6):
   x=178+55*l;line(x,228,x,516,gray,.65);mid(x,218,10*l,10,'m',G)
  for j,(t,v0,v1)in enumerate([('Rumantsch Grischun',27.8,44.7),('Sursilvan',15.2,37.3),('Sutsilvan',8.2,27.9),('Surmiran',10.5,34.3),('Puter',9.9,33.7),('Vallader',12.2,38.6)]):
   y=247+50*j;x=178+5.5*v0;u=178+5.5*v1
   txt(36,y+4,t,11.2,'b',K,130);line(x,y,u,y,'97A8B5',2);disc(x,y,5.2,c);rect(u-5,y-5,10,10,R)
   rt(x-10,y+4,v0,10,'m',c);txt(u+10,y+4,v1,10,'m',R)
  line(36,542,464,542,c)
  para(36,575,'先沿蓝点从上往下看。同样从德语译入，通用写法得 27.8 分，Sutsilvan 得 8.2 分。BLEU 衡量译文与参考译文的匹配程度。分数不是答对的百分比，也不能替代当地人的判断。',422,12.3,19)
