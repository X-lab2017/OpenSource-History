from engine import *
import engine as e
def photo(key,x,y,w,h):
 v=imgs[str(key)];a,b=map(int,v['pixels'].split('×'));r=min(w/a,h/b,72/315)
 w0,h0=a*r,b*r
 x+=(w-w0)/2;y+=(h-h0)/2
 e.p.insert_image((x,y,x+w0,y+h0),filename=v['path'])
 e.photolog.append((e.pg,str(key),round(72/r)))
 assert e.pg==int(v['page']),(key,e.pg,v['page'])
 link(x,y,w0,h0,v['record'])
def small(spec,c,h):
 kind,*a=spec.split()
 def text(x,y,t,z=11,col=K,w=70,f='b'):mid(36+x,151+y,t,z,f,col,w)
 def box(x,y,w,b,cc):rect(36+x,151+y,w,b,cc)
 def rule(x,y,X,Y,cc=c,z=1.5):line(36+x,151+y,36+X,151+Y,cc,z)
 def dot(x,y,r,cc=c):disc(36+x,151+y,r,cc)
 def arrow(x,y,X,Y):
  rule(x,y,X,Y);u=math.atan2(Y-y,X-x)
  for ang in [u-.58,u+.58]:rule(X,Y,X-5*cos(ang),Y-5*sin(ang))
 if kind=='pic':
  key=a[0].strip('v') if a[0][0]=='v' else 'p'+a[0]
  photo(key,36,151,101,76);text(145,31,a[1],11,c,82);text(145,50,a[2],9,K,82,'s')
 elif kind=='grid':
  count,n,m=map(int,a[:3]);dx=min(90/n,62/math.ceil(count/n),25)
  for j in range(count):
   x=47+dx*(j%n-(n-1)/2);y=38+dx*(j//n-(math.ceil(count/n)-1)/2)
   dot(x,y,dx*.41,c if j<m else 'CED6D7')
   if j>=m:dot(x,y,dx*.22,W)
  text(143,34,a[3],16,c,80);text(143,54,a[4],10,G,80)
 elif kind in ('merge','fork'):
  fork=kind=='fork'
  for j in range(2):
   y=18+40*j
   x,X=(68,102)if fork else(80,112)
   if fork:arrow(x,38,X,y)
   else:arrow(x,y,X,38)
   dot(X if fork else x,y,3)
   text(148 if fork else 38,y+4,a[1+j if fork else j],11,K,73)
  box(0 if fork else 116,23,65 if fork else 69,30,c)
  text(33 if fork else 150,42,a[0]if fork else a[2],11,W,60)
 elif kind in ('relay','gate'):
  for j in range(3 if kind=='relay' else 2):
   x=(27+j*66)if kind=='relay' else (27+j*132)
   dot(x,29,14,c if j==0 else K);text(x,34,j+1,15,W,20,'n')
   text(x,63,a[j],10.5,K,57)
   if kind=='relay' and j<2:arrow(x+18,29,x+48,29)
  if kind=='gate':
   rule(45,29,88,29);rule(92,18,92,40,R,4)
   for x in range(99,140,8):rule(x,29,x+4,29,gray)
   text(92,10,a[2],9.5,R)
 elif kind=='pair':
  rule(92,8,92,67,gray)
  for j,x in enumerate([44,140]):
   text(x,22,a[j*2],10,G,82);text(x,53,a[j*2+1],17,c if j else K,85,'t')
 elif kind=='sheets':
  for j,x in enumerate([18,106]):
   box(x+3,4,60,46,gray);box(x,1,60,46,c if j else K)
   text(x+30,21,a[j],12,W,54)
   for i in range(2):rule(x+10,29+6*i,x+49-9*i,29+6*i,h,.9)
  text(92,69,a[2],11,c,170)
 elif kind=='build':
  for j in range(3):
   x=11+j*24;box(x,52-j*24,108,20,[K,c,h][j]);text(x+54,66-j*24,a[j],10.8,K if j==2 else W,99)
 elif kind in ['bars','money']:
  for i in range(2):
   y=12+i*30;v=float(a[i]);x=121*v/max(map(float,a[:2]))
   box(3,y,x,11,K if not i else c);text(x+27,y+10,a[i],12,c,40)
   if kind=='money':text(40,y-2,a[2+i],9,G)
  if kind=='bars':text(92,73,a[2]+'  /  '+a[3],10,G,173)
 elif kind=='timing':
  for i in range(2):
   x=3+i*53;y=9+28*i;box(x,y,105,19,K if not i else c);text(x+52,y+14,a[i],10,W,99)
  arrow(3,67,182,67)
 elif kind=='cells':
  for j in range(2):
   for i in range(6):
    x=5+i*30;y=16+37*j;box(x,y,26,20,c if i==2 else 'DFE6E5')
    if i==2:text(x+13,y+14,a[2],12,W);text(x+13,y-3,a[j],10,c)
 elif kind=='batches':
  for j in range(2):
   for i in range(12):box(3+i*14.9,4+38*j,13,16,c if j or i//4!=1 else K)
   text(92,33+j*38,['每批四个月，共三批','全年十二个月，一批'][j],10,G,170)
 elif kind=='split':
  box(6,3,170,22,K);text(91,18,a[0],11,W)
  for j in range(2):
   x=6+j*88;arrow(x+40,27,x+40,43);box(x,47,82,22,c);text(x+41,62,a[j+1],11,W)
 elif kind=='circuit':
  rule(11,20,62,20);rule(122,20,173,20);rule(173,20,173,56);rule(11,20,11,56)
  for j in range(6):rule(62+10*j,20,67+10*j,13);rule(67+10*j,13,72+10*j,20)
  rule(11,56,88,56);rule(96,56,173,56);rule(88,44,88,68);rule(96,50,96,62)
  text(92,41,'电路示意',9,G)
 elif kind=='keys':
  for j in range(2):
   x=7+j*104;box(x,14,68,48,K);box(x+3,17,62,40,c);text(x+34,44,a[j],17,W)
  text(92,44,'+',19,c)
 elif kind=='math':
  for j in range(2):text(92,29+j*34,a[2*j]+'  =  '+a[2*j+1],19,K if not j else c,178,'m')
 elif kind=='glyph':
  for j in range(2):text(46+j*92,46,a[j],41,c if j else K,69,'t')
  text(92,68,a[2],12,G)
 elif kind=='pixel':
  for j in range(2):
   for x in range(10):
    for y in range(10):
     cc=c if 1<=x<=8 and y in [0,9] or x in [1,2,7,8] else R if 3<=x<=6 and y==1+2*j else 'E3E8E8'
     box(10+j*101+x*6.8,4+y*6.8,6,6,cc)
  arrow(82,38,107,38)
 elif kind=='road':
  for j in range(2):
   x=41+102*j;box(x-8,2,16,50,c);box(x-35,19,70,16,c)
   if j:
    rule(x-35,19,x+35,19,B,2);rule(x-35,35,x+35,35,B,2)
   else:dot(x,27,5,Y)
   text(x,69,a[j],11,c)
 elif kind=='clock':
  dot(44,38,34,c);dot(44,38,31,B)
  for j in range(12):dot(44+27*cos(j*pi/6),38+27*sin(j*pi/6),1.3)
  rule(44,15,44,38,K,2);rule(44,38,67,38,R,2)
  text(133,35,'15 分钟',17,c,88);text(133,56,'延误门槛',10,G)
 elif kind=='pins':
  for j in range(2):
   x=6+j*105;box(x,3,69,48,c)
   for i in range(5):dot(x+10+i*12,11,2,B)
   box(x+8+j*25,33,24,19,K);text(x+35,70,'插座'+['原位','右移'][j],10,c)
  arrow(79,28,104,28)
 elif kind=='ruler':
  box(5,27,174,34,c)
  for j in range(25):box(8+j*7,27,.7,13 if j%4==0 else 6,B)
  for j in range(0,25,4):text(8+j*7,55,j,9,W)
  text(92,18,'24 毫米',12,c)
 elif kind=='half':
  for j in range(3):
   x=33+j*59;dot(x,29,20,c);box(x,8,21,42,B)
   for k in range(25):dot(x+20*cos(k*pi/24-pi/2),29+20*sin(k*pi/24-pi/2),.85)
  text(92,69,'三个人，各半份工',11,c,177)
 elif kind=='times':
  text(92,28,'16 × 154',19,K,180,'m');text(92,61,'2,464 份存档',18,c,179)
 elif kind=='funnel':
  path([(43,155),(214,155),(156,195),(156,221),(101,221),(101,195)],c,1,c)
  text(92,24,'约九万份申请',11,W,125);text(92,57,2294,18,W,48,'n')
 elif kind=='diverge':
  rule(92,4,92,73,K,1);box(20,10,72,17,c);box(92,45,57,17,R)
  text(56,23,'−24%',12,W);text(121,58,'+19%',12,W)
  text(133,23,'开工前预计',10,G);text(49,58,'试验估计',10,G)
 elif kind=='rights':
  for j,label in enumerate(['运行','研究和修改','分享原版','分享修改版']):
   x=12+95*(j%2);y=19+38*(j//2);dot(x,y,11,c)
   text(x,y+4,j,12,W,16,'n');text(x+43,y+4,label,10,K,61)
 elif kind=='both':
  for x,t in [(24,'计算'),(160,'显示')]:
   box(x-22,21,44,32,c);text(x,41,t,11,W)
  arrow(50,26,134,26);arrow(134,48,50,48)
  text(92,18,'绘图请求',10,K);text(92,64,'点击位置',10,K)
 elif kind=='ubuntu':
  rule(15,36,171,36)
  for j,t in enumerate(['4.10','5.04','5.10','到期']):
   x=15+52*j;dot(x,36,5,R if j==3 else c);text(x,20,t,10,K,35)
  text(92,64,'首版安全更新约十八个月',10,c,179)
 elif kind=='web':
  for j in range(5):
   x=20+36*j;text(x,43,j+1,19,K,27,'m')
  rule(42,13,104,13,c,3);text(128,17,'粗体',10,c)
  rule(78,59,140,59,R,3);text(54,63,'斜体',10,R)
 elif kind=='units':
  dot(29,21,10,c);box(13,35,32,27,c)
  for j,t in enumerate(['登记','随访','随访']):
   y=13+j*25;rule(49,38,94,y);box(95,y-10,70,20,c if not j else K);text(130,y+4,t,10,W)
 elif kind=='seq':
  for j,(t,col) in enumerate([('先读字幕',G),('原声强弱',K),('核对公告',c)]):
   y=14+j*25;text(39,y+3,t,10,col,76)
   if j==1:
    for m in range(24):
     bins=json.load(open("levels.json"))["107"][3];size=.5+9*bins[m*64//24]/max(bins);rule(90+3.5*m,y-size,90+3.5*m,y+size,col,1.8)
   else:text(130,y+3,['Walker','','Valkey'][j],12,col,91,'m')
 elif kind=='duo':
  for j,t in enumerate(['德语译入','译成德语']):
   y=21+j*34;text(34,y+4,t,10,K,64)
   for m in range(6):
    x=79+19*m
    if j:box(x-6,y-6,12,12,R)
    else:dot(x,y,6,c)
 elif kind=='fraction':
  for j in range(4):box(10+42*j,9,38,36,c if j!=3 else 'D2D9DC')
  text(92,67,'等分成四份，取其中三份',10,K,178)
 elif kind=='response':
  for j in range(2):
   y=18+38*j;box(4,y-11,36,22,K);text(22,y+4,['初版','新版'][j],10,W)
   arrow(43,y,71,y);text(125,y+4,['对应原始代码','还须包括改动'][j],11,c,106)
 elif kind=='delay':
  for i,t in enumerate(['核对版本','完成安装','切换服务']):
   text(37,15+i*24,t,10,K);box(75,6+i*24,105,11,'D9DEDE')
   for j in range(i+1):box(75+j*35,6+i*24,32,11,c)
 else:raise ValueError(kind)
