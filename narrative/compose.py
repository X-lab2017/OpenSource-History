"""生成《全球开源科技简史》跨页通读本。"""
from volume import *
import sys,os
os.chdir(root)
sys.path.insert(0,str(root.parent/'origins'))
os.chdir('../origins')
import build as old
from art import *
from diagrams import fig
import fitz
os.chdir(root)
box,line,page,art,esc=old.box,old.line,old.page,old.art,old.esc
T,M,R=old.T,old.M,old.R
inks=['#143745','#073745','#422942','#102F49','#123C38','#193649','#161F37','#25304D']
lights=['#66D6C1','#86CFF9','#F6A9AB','#8DDAD4','#8EDBC5','#73D9D0','#FF7E61','#8AD1FE']
accents=['#076D63','#176292','#873958','#17606D','#06644B','#105E73','#9E3A22','#3F5295']
def tail(s):
 pos=len(s)-6
 stop='。？！；，、：”“》〉）.'
 while pos>0 and (s[pos] in stop or s[pos].isascii() or s[pos-1] in '（《“'):pos-=1
 if pos<12 or len(s)-pos>10:return esc(s)
 return esc(s[:pos])+'<span style="white-space:nowrap">'+esc(s[pos:])+'</span>'
def para(y,s,fs=20.2,lh=1.78,x=56,w=632,fc=N):
 return box(x,y,w,tail(s),fs,fc,'serif',lh=lh,extra='text-align:justify;line-break:strict')
def small(x,y,w,s,c=T,url='',fs=15,align='left'):
 return box(x,y,w,esc(s),fs,c,'sans bold',align,1.45,url)
def title(y,t,fs=36,c=N):
 return box(54,y,643,esc(t),min(fs,638/len(t)),c,'serif bold',lh=1.35)
def lint(y,s,c=M,url=''):return box(56,y,632,esc(s),14.3,c,'sans',lh=1.57,url=url)
def head(a,b,col=T,dst='intro'):
 return small(56,44,437,a,col,dst)+small(420,44,268,b,M,'intro',14.5,'right')+line(56,81,632)
def foot(k,v,label,other='返回目录',target='intro',dark=False):
 n=pages[k]+v
 c=I if dark else M
 s=line(56,911,632,'#749798'if dark else '#A1B7B3')
 if v==0:s+=small(56,925,370,f'{n:03}　　'+label,c,'intro',14)+small(430,925,258,other+'　↗',c,target,14,'right')
 else:s+=small(56,925,310,other+'　↗',c,target,14)+small(302,925,386,label+f'　　{n:03}',c,'intro',14,'right')
 return s
def tip(y,s,c=T):
 return line(56,y,48,F,4)+box(56,y+19,632,tail(s),23,c,'serif bold',lh=1.6)
def front():
 cov=old.coverpage().replace('第一篇','全书通读本').replace('1949   —   1998','1949   —   2026').replace('开源是怎样诞生的','从程序共享到人工智能').replace('#plist','#pintro')
 a=head('写给读者','1949   —   2026')+title(111,'如果你想改一改浏览器')
 a+=para(200,opening[0])+para(347,opening[1])
 a+=box(55,514,638,opening[2],25.4,T,'serif bold')
 a+=art(0,565,svg(ribbon(-6,750,lambda x:58+18*sin(x*.011),56,F,N,11,9),744,117))
 a+=para(700,opening[3])+small(56,863,460,'读原件　　开源促进会《开源定义》　↗',T,ref(34)[1],14.4)+foot('intro',0,'全球开源科技简史','序章','pro')
 b=head('目　录','八篇　／　一百二十个故事')+title(106,'从程序共享到人工智能')
 def toc(y,c,t,k,col=T):
  return small(56,y+6,177,c,col,k,16)+box(229,y,401,t,22,N,'serif bold',url=k)+box(613,y,74,fol(k),22,col,'latin bold','right',url=k)
 b+=toc(181,'序　章','开源是在哪一天诞生的？','pro')
 for i in range(8):
  k='c'+str(i);y=236+i*67
  b+=line(56,y,632)+toc(y+16,era(i),mark(i)+'　'+names[i],k,accents[i])
 b+=line(56,772,632)+toc(785,'延伸阅读','从十个学科再读这段历史','study')+toc(842,'尾　声','家乡话里的浏览器','end')
 b+=foot('intro',1,'全球开源科技简史','查阅史料','end')
 c=head('序　章　　／　　开源的来路','1998 年 2 月 3 日　·　美国')+title(110,'开源是在哪一天诞生的？')
 c+=para(186,before[0],20,1.71)+para(350,before[1],20,1.71)+tip(486,before[2])+para(583,before[3],19.6,1.75)
 c+=small(56,856,306,'开源促进会　／　命名经过　↗',T,ref(33)[1],14)
 c+=small(356,856,332,'Mozilla　／　网景公开源码始末　↗',T,ref(35)[1],14)
 c+=foot('pro',0,'全球开源科技简史')
 d=head('贯穿全书的三条线索','从一卷纸带到一份模型')+title(110,'一项发明离开原作者以后')
 d+=para(194,bridge,19.5,1.72)
 for j,s in enumerate(frontlines):
  y=332+163*j
  d+=line(56,y,632)+box(56,y+17,68,f'0{j+1}',24,R,'latin bold')+box(120,y+12,548,threads[j],24,T,'serif bold',url=storylink([61,35,80][j]))
  d+=para(y+58,s,18.3,1.61,120,568)
 d+=small(56,833,632,'叙事起点　　维基百科《自由和开源软件史》　↗',T,wiki,15)+foot('pro',1,'全球开源科技简史','进入第一篇','c0')
 return cov+page('intro',a,I)+page('toc',b)+page('pro',c,I)+page('proR',d)
def opener(i,st):
 k='c'+str(i);lit=lights[i];co=accents[i]
 q,lead,p1,p2,groups=heads[i]
 a=small(56,44,364,mark(i),lit,'intro',21)+box(381,40,307,era(i),25,lit,'latin bold','right')
 a+=art(0,116,chapter(i+1,lit,F if i==3 else G,['#527994','#31848C','#8F5B73','#458B9F','#10756D','#248F8B','#506379','#7384A8'][i]))
 a+=title(666,names[i],46,I)+para(777,q,21.4,1.7,fc=I)+foot(k,0,'全球开源科技简史',dark=True)
 b=head(mark(i)+'　　／　　导读',st[0][0]+'  —  '+st[-1][0],co)+title(112,lead,37)
 b+=para(193,p1,20.3,1.78)+para(361,p2,20.3,1.78)
 b+=line(56,545,632,co,2)+small(56,563,360,'本篇故事',co)+small(480,563,206,'点标题翻到正文',M,'',14,'right')
 for j,label in enumerate(groups+[features[i][0]]):
  feature=j==len(groups);key='f'+str(i) if feature else storylink(int(st[4*j][0]))
  y=608+j*((214 if i==4 else 254)/len(groups) if len(groups)>3 else 62)
  b+=small(56,y+3,137,'史料特写' if feature else st[4*j][0]+' — '+st[j*4+3][0],co,key,15.2)
  b+=box(191,y,416,label,18.2,N,'sans bold',url=key)+box(609,y-1,79,fol(key),19.4,co,'latin bold','right',url=key)
 if i==2:b+=small(56,861,618,'读原件　／　'+ref('jam')[0]+'　↗',co,ref('jam')[1],14.2)
 if i==4:b+=small(56,861,618,'读原件　／　'+ref('freedom')[0]+'　↗',co,ref('freedom')[1],14.2)
 b+=foot(k,1,names[i])
 return page(k,a,inks[i])+page(k+'R',b)
def pair(i,j,rows):
 k=storylink(int(rows[0][0]));co=accents[i];s=''
 for v in range(2):
  rg=rows[2*v:2*v+2]
  a=head((mark(i)+'　／　'+names[i])if not v else heads[i][4][j],rg[0][0]+'  —  '+rg[-1][0],co,'c'+str(i))
  for b,t in enumerate(rg):
   idx,yr,name,story,claim,sub,th,_,wikiurl,sr,primary=t
   y=103+b*403
   if b:a+=line(56,y-19,632,'#ABBDB5',1)
   a+=box(55,y,100,yr,28,co,'latin bold')+small(144,y+11,82,'年',co,'',15)
   a+=small(226,y+11,230,idx+'　／　'+fields[int(sub)-1],M,'study',14.1)
   a+=small(491,y+10,89,'百科 ↗',co,wikiurl,14.8,'right')+small(588,y+10,100,'史料 ↗',co,primary,14.8,'right')
   a+=title(y+42,name,28.0)
   a+=para(y+99,story,20.6,1.71)
   a+=line(56,y+325,4,F,21)+box(73,y+319,617,esc(claim),17.7,co,'sans bold',lh=1.65)
  a+=foot(k,v,names[i],'回到篇首','c'+str(i))
  s+=page(k+('R' if v else ''),a,W if v else I)
 return s
def diagram(key):
 if key not in ('fork','pad','distill'):
  h,s,lab=fig(key)
 else:
  lab=[];s=''
  def word(x,y,w,t,z=16,c=I):lab.append((x,y,w,t,z,c))
  if key=='fork':
   h=228
   s=p('M79 146H652 M312 146Q361 146 377 104T452 62H652','none',B,5)
   s+=o(82,146,11,G)+o(312,146,11,G)+o(652,62,11,F)+o(652,146,11,B)
   word(39,88,205,'OpenOffice.org',20);word(45,164,76,'2000',17,G)
   word(420,22,223,'2010　LibreOffice',18,G);word(381,164,307,'2011　Apache OpenOffice',17)
  elif key=='pad':
   h=222
   word(28,50,218,'安装工具收到的要求',16,B);word(211,47,235,'line-numbers',20,I)
   word(467,47,239,'left-pad   0.0.3',20,G)
   word(28,146,218,'临时发布的替代版本',16,B);word(211,144,235,'功能相同',17,I)
   word(467,142,239,'left-pad   1.0.0',20,G)
   s+=l(56,111,687,111,'#476575',1.5)+l(427,62,473,62,B,3)+poly([(473,56),(487,62),(473,68)],B)
   s+=l(443,148,458,163,F,3)+l(458,148,443,163,F,3)
  else:
   h=271
   word(40,17,305,'继续训练所用的原模型',15,B);word(384,17,320,'六款蒸馏模型',15,G)
   for j,(base,out) in enumerate([('Qwen2.5-Math-1.5B','Qwen-1.5B'),('Qwen2.5-Math-7B','Qwen-7B'),('Qwen2.5-14B','Qwen-14B'),('Qwen2.5-32B','Qwen-32B'),('Llama-3.1-8B','Llama-8B'),('Llama-3.3-70B-Instruct','Llama-70B')]):
    y=54+j*34
    word(39,y,305,base,16.3);word(384,y,320,out,16.3,G)
    s+=l(334,y+12,393,y+12,B,2)+poly([(392,y+7),(403,y+12),(392,y+17)],B)
 ans=art(0,326,svg(r(0,0,744,h,N)+s,744,h))
 for x,y,w,txt,fs,c in lab:
  ans+=box(x,326+y,w,esc(txt),fs,c,'sans bold','center',1.4,extra='white-space:nowrap')
 return h,ans
def feature(i):
 k='f'+str(i);co=accents[i];kt='c'+str(i)
 t,lab,d,key,one,cap,two,t2,pref,points,claim,refs=features[i]
 a=head('史料特写　　／　　'+lab,d,co,kt)+title(108,t,34.8)+para(182,one,20.1,1.69)
 h,im=diagram(key);a+=im+lint(337+h,cap)
 a+=para(418+h,two,20,1.73)
 for j,n in enumerate(refs):
  caption,url=ref(n)
  a+=small(56+322*(j%2),816+38*(j//2),315,caption+' ↗',co,url,13.35)
 a+=foot(k,0,names[i],'回到篇首',kt)
 b=head(mark(i)+'　　／　　'+names[i],'读图　·　'+lab,co,kt)+title(108,t2,34.8)+para(188,pref,20.1,1.71)
 for j,(label,content) in enumerate(points):
  y=310+j*150
  b+=line(56,y,632)+box(56,y+13,65,'0'+str(j+1),22,co,'latin bold')+small(124,y+12,564,label,co,'',20.1)
  b+=para(y+54,content,18.25,1.61,x=124,w=564)
 b+=tip(786,claim,co)
 b+=foot(k,1,names[i],'进入'+mark(i+1) if i<7 else '学科索引','c'+str(i+1)if i<7 else 'study')
 return page(k,a,I)+page(k+'R',b)
def ending():
 res=''
 for v in (0,1):
  a=head('延伸阅读　／　从十个学科再读这段历史','点题号重读故事')+title(100,['技术如何传到别人手里','谁在改变技术的去向'][v],33.8)
  for h in range(5):
   j=v*5+h;y=173+145*h
   q,ans,m1,m2=studies[j]
   a+=line(56,y,632)+small(56,y+13,201,fields[j],T,'',16.7)
   a+=box(232,y+9,474,q,19.3,N,'serif bold')
   a+=para(y+53,ans,17.6,1.56,232,456)
   for u,idx in enumerate([m1,m2]):a+=small(56,y+53+u*30,147,f'{idx:03}　↗',R,storylink(idx),15.6)
  a+=foot('study',v,'全球开源科技简史')
  res+=page('study'+('R'if v else ''),a,[I,W][v])
 a=head('尾　声','从南非到每一位读者')+title(106,'家乡话里的浏览器')
 a+=para(206,end[0])+para(371,end[1])+para(535,end[2])+tip(738,end[3])
 a+=small(56,861,503,'回看 061　　南非人给浏览器换语言　↗',T,storylink(61),14.5)+foot('end',0,'全球开源科技简史')
 b=head('阅读说明','资料与出处')+title(107,'沿着故事找原件')
 for j,(t,tx) in enumerate(sources_text):
  y=193+j*189
  b+=small(56,y,632,t,T,'',19.4)+para(y+45,tx,18.3,1.66)
 b+=line(56,772,632)
 b+=small(56,797,620,'维基百科　　History of free and open-source software　↗',T,wiki)
 b+=small(56,843,620,'项目资料库　　八篇正文、史料索引和新旧选题对照　↗',T,repo)
 b+=foot('end',1,'全球开源科技简史','回到封面','cover')
 return res+page('end',a,I)+page('endR',b)
def generate():
 body=front()
 for i,st in enumerate(stories):
  body+=opener(i,st)
  for j in range(len(st)//4):body+=pair(i,j,st[j*4:j*4+4])
  body+=feature(i)
 body+=ending()
 h=old.HTML(string='<!DOCTYPE html><html lang="zh-CN"><meta charset="utf-8"><style>'+old.css+'</style><body>'+body+'</body></html>').render()
 print(len(h.pages),flush=True)
 assert len(h.pages)==101
 for i,pag in enumerate(h.pages):
  for elem in pag._page_box.descendants():
   if type(elem).__name__=='AbsolutePlaceholder'and elem.element.text and elem.height>1:
    x,y,w,ht=elem.position_x,elem.position_y,elem.width,elem.height
    el=elem.element
    if y+ht>978 or x+w>744:print('OVER',i+1,el.text,ht,flush=True)
    if el.get('class')=='box serif' and y in [202,605] and ht>213:print('TEXT',i+1,el.text[:10],ht,flush=True)
 doc=fitz.open('pdf',h.write_pdf())
 w,H=doc[0].rect.width,doc[0].rect.height
 final=fitz.open()
 for j,desc in enumerate(plan):
  pg=final.new_page(width=w if j==0 else w*2,height=H)
  for side,ip in enumerate([0] if not j else [2*j-1,2*j]):
   pg.show_pdf_page(fitz.Rect(side*w,0,side*w+w,H),doc,ip)
 for i,pag in enumerate(doc):
  dest=final[(i+1)//2];dx=0 if not i or i%2 else w
  for q in pag.get_links():
   fr=q['from']+(dx,0,dx,0)
   if q['kind']==2:dest.insert_link(dict(kind=2,uri=q['uri'],**{'from':fr}))
   else:
    assert q['kind'] in (1,4) and q['page']>=0
    dest.insert_link(dict(kind=1,page=(q['page']+1)//2,to=fitz.Point(0,0),**{'from':fr}))
 final.set_metadata(dict(title='全球开源科技简史｜从程序共享到人工智能',subject='1949—2026　八篇一百二十题　跨页通读本',author='X-lab'))
 final.set_toc([[dep,t,j+1]for j,(k,t,dep)in enumerate(plan)])
 final.set_page_labels([dict(startpage=i,prefix=('Cover'if not i else f'{2*i:03}-{2*i+1:03}'))for i,k in enumerate(plan)])
 final.xref_set_key(final.pdf_catalog(),'PageLayout','/SinglePage')
 final.xref_set_key(final.pdf_catalog(),'Lang','(zh-CN)')
 final.save('spreads.pdf',garbage=3,deflate=True)
 print(len(final),'PDF spreads')
if __name__=='__main__': generate()
