"""知识图解。字号和颜色与卷首同源，文字在 PDF 中保留为文本。"""
from art import *
import historyart, pressart, unixart
T='#026C61'; V='#234754'; C='#5A8388'
def arrow(x,y,X,Y,c=G):
 return l(x,y,X,Y,c,2.2)+pos(p('M-10 5 L0 0 -10 -5 Z',c),X,Y,1,degrees(atan2(Y-y,X-x)))
def sheet(w=72,h=90,col=I):
 a=r(-w/2,-h/2,w,h,col,N,1.6,3)
 for i in range(7):
  a+=r(-w*.35,h*(-.36+i*.115),w*[.44,.67,.55,.59,.39,.70,.5][i],3,T if i%3 else N)
 return a
def label(x,y,w,s,fs=17,c=I):return (x-w/2,y,w,s,fs,c)
def fig(key):
 if key in ('prints','hopper','book','library'):return historyart.fig(key)
 if key in ('card','shared','batch','queue'):return pressart.fig(key)
 if key in ('tape','pipes','price','keyboard'):return unixart.fig(key)
 a='';b=[]
 if key=='scorer':
  for j,(x,t) in enumerate([(135,'已有的积分程序'),(374,'改写计算步骤'),(605,'新的函数表')]):
   if j<2:
    a+=pos(sheet(85,101),x,81)
    if j:
     a+=r(x-31,67,63,9,F)+r(x-31,92,51,8,F)
    a+=arrow(x+67,81,x+158,81)
   else:
    a+=r(x-69,32,138,98,B)
    for k in range(8):a+=l(x-65,47+11*k,x+65,47+11*k,N,1.7)
    for k in range(4):a+=l(x-43+27*k,34,x-43+27*k,128,N,1.5)
   b.append(label(x,151,212,t,17,B if not j else I))
  return 202,a,b
 if key=='move':
  for j in [0,1]:
   x=63+346*j;c=[B,G][j]
   for i in range(5):
    a+=r(x+55*i,60,50,48,c if i==3 else V)
    b.append(label(x+55*i+25,72,50,str(100+300*j+i),17,N if i==3 else I))
   a+=p(f'M{x+25} 55 V30 H{x+190} V51','none',c,2.4)+pos(p('M-6 -2 L0 6 6 -2Z',c),x+190,51)
   b.append(label(x+135,125,270,['原来指向 103','现在指向 403'][j],18,c))
  a+=arrow(347,83,392,83,I)
  return 177,a,b
 if key=='algol':
  a+=pos(sheet(),115,95)
  a+=p('M163 95 H274 V48 H341 M274 95 V145 H341','none',G,2)
  for i,(col,y,k,lab) in enumerate([(B,48,'荷兰团队编译器','X1'),(G,145,'另一套编译器','其他机型')]):
   a+=arrow(335,y,356,y,G)+r(360,y-23,170,46,col)+arrow(542,y,584,y,col)+r(594,y-24,108,48,'none',col,2,3)
   b+=[label(445,y-12,168,k,17,N),label(648,y-12,116,lab,17,col)]
  b.append(label(114,146,193,'ALGOL 60 报告',17,B))
  return 201,a,b
 if key=='basic':
  a=r(285,23,174,61,B,'none',1,3)+p('M372 83 V115 M202 139 V115 H542 V139','none',G,2.4)
  b=[label(372,40,160,'分时计算系统',19,N)]
  for x in [201,543]:
   a+=r(x-125,137,250,65,V,B,1,4)+r(x-124,137,190,65,I)+o(x+96,159,4,G)
   b+=[label(x-30,157,174,'PRINT   2 + 2',18,N),label(x+91,165,36,'4',21,G)]
  return 230,a,b
 if key=='sine':
  for j,(x,t,dd) in enumerate([(192,'需要快速作答','容许较大的误差'),(553,'需要更高精度','肯多花一些工夫')]):
   a+=l(x-117,62,x+117,62,C,1)+l(x-112,22,x-112,105,C,1)
   a+=poly([(x-112+224*i/96,62-33*sin(i*tau/96)) for i in range(97)]+[(x+112,62)],'none',C,1.25)
   q=8 if not j else 32;col=B if not j else G
   for i in range(q+1):
    pt=x-112+224*i/q,62-33*sin(i*tau/q)
    if i:a+=l(*prev,*pt,col,2)
    a+=o(*pt,3.8 if not j else 2.3,col)
    prev=pt
   b+=[label(x,117,290,t,19,col),label(x,150,300,dd,16,I)]
  return 189,a,b
 if key=='gpl':
  for i,x in enumerate([120,372,624]):
   col=[I,B,G][i]
   a+=pos(sheet(60,73,col),x-10,72)+r(x+3,65,48,52,V,col,1.5,3)
   for j in range(4):a+=l(x+13,77+j*9,x+41,77+j*9,col,1.8)
   if i:a+=arrow(x-183,72,x-61,72,col)
   b.append(label(x,135,215,['原作者授权','修改后分发','收件人仍可改'][i],17,col))
  b.extend([label(x,35,152,'随附许可',15,I) for x in [241,493]])
  return 184,a,b
 if key=='change':
  for i,x in enumerate([191,553]):
   co=[B,G][i];b+=[label(x,29,316,['Linux  0.01','Linux  0.12'][i],26,co),label(x,99,312,['连经手费也不得收','提议取消禁止收费的限制'][i],18,I)]
   a+=l(x-126,83,x+126,83,co,1.5)
  a+=arrow(342,82,401,82)
  return 156,a,b
 if key=='name':
  for x in [54,685]:a+=star(x,72,12,G)
  a+=ribbon(0,744,lambda x:140+9*cos(x/48),19,B,N,17,6)
  return 167,a,[label(372,24,620,'OPEN  SOURCE',46,I),label(372,94,320,'开　放　源　代　码',17,G)]
 raise KeyError(key)
