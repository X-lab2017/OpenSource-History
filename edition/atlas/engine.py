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
files['u']=root/'truetype/noto/NotoSans-Regular.ttf'
ff={s:TTFont(f,fontNumber=2 if s in 'rtsb'else -1,lazy=True)for s,f in files.items()}
maps={s:f.getBestCmap()for s,f in ff.items()}
@functools.lru_cache(None)
def a(s,c):
 if c=="ć":s="u"
 f=ff[s];g=maps[s][ord(c)];return f['hmtx'][g][0]/f['head'].unitsPerEm
def wid(t,z,s):return sum(a(s,c)*z for c in t.replace(' ',' '))
def rgb(h):return tuple(bytes.fromhex(h)[j]/255 for j in range(3))
K='102336';W='FFFFFF';B='FBF8F0';G='465769';gray='CDD4D2';Y='FFD15D';R='CE482F';M='89E0C8'
colors=['006557','9D371C','493C85','154D8A','00636C','932D3F','753556','1E4770']
light=['86EAC5','FFBE67','D4B9FF','97D9F7','FFE37D','FFBDA7','FFBDD5','ABDFE7']
imgs={v['id']:v for v in csv.DictReader(open('plates.csv'))}
for v in imgs.values():assert hashlib.sha256(P(v['path']).read_bytes()).hexdigest()==v['sha256']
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
 t=str(t).replace(' ',' ')
 if w:z=min(z,z*w/max(.01,wid(t,z,s)))
 length=wid(t,z,s);x-=length*({'l':0,'r':1,'c':.5}[al])
 if x<-.1 or x+length>500.1 or y>697 or z<7.65:print('CHECK',pg,t[:16],round(z,1),x,length)
 if "ć" in t:
  for ch in t:
   rows[-1].append((x,y,ch,z,"u" if ch=="ć" else s,c));x+=a(s,ch)*z
  return length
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
   ls.append(l[:j].rstrip());l=l[j:]
  l+=v
 if l.strip():ls.append(l.rstrip())
 if len(ls)>=2 and wid(ls[-1],z,f)<z*3.5:
  x,y=ls[-2:]
  for cut in range(4,min(12,len(x)-2)):
   if x[-cut] in '。？！、，；）”》.。' or x[-cut-1] in '“《（' or x[-cut].isascii() and x[-cut-1].isascii():continue
   if wid(x[-cut:]+y,z,f)<w:
    ls[-2:]=[x[:-cut],x[-cut:]+y];break
 return ls
def para(x,y,t,w=418,z=13,lh=21,f='r',c=K):
 for l in wrap(t,z,f,w):txt(x,y,l,z,f,c);y+=lh
 return y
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
 d.set_toc(toc)
 d.save('build/raw.pdf' if file=='compact' else 'build/trim.pdf',garbage=3,deflate=True);d.close()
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
 txt(36,663,'第一部    /    知识与创新',11,'s',M);rt(465,663,'八篇　／　120 个核心词条',11,'b',M)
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
caps=[('剑桥，1948 年 6 月','EDSAC I 还在建造中。隔年五月，机房日志记下了一次特别的试印。'),('一台配上终端的牛郎星','这台 1975 年的套件机旁接有电传打字机。先看左边的开关，想象一下没有右边这台设备时，怎样输入一个数。'),('理查德·斯托曼','2008 年，法国圣艾蒂安。距离他把 GNU 的招募信发到新闻组，已过了二十五年。'),('林纳斯·托瓦兹','2014 年，德国杜塞尔多夫，LinuxCon Europe 大会。'),('带着纸笔去画地图','2013 年，菲律宾瓜瓜镇。参加开放街图培训的学员在街头调查。九年前，项目从英国起步。'),('一张制字进度表','2005 年 4 月 10 日，文泉驿的早期统计。按完成方式分组，每一格代表一个汉字分区。'),('江户的春天','歌川广重画中的赏樱人和富士山。画的是江户，本篇的花期记录来自京都。'),('山谷里的语言','瑞士格劳宾登州的特鲁普春山谷，摄于 2007 年。照片呈现地理环境，不划分语言边界。')]
