from math import *
import random
N='#102B36'; I='#F8F4E8'; W='#FFFCF3'; F='#FF633E'; G='#FFCE65'; B='#82D7C9'; J='#70B3E6'
def svg(a,w=744,h=510,d=''):
 return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" {d}>'+a+'</svg>'
def wrap(a,t):return '<g transform="'+t+'">'+a+'</g>'
def pos(a,x,y,s=1,r=0):return wrap(a,f'translate({x} {y}) rotate({r}) scale({s})')
def sw(c,s,w):return f'fill="{c}" stroke="{s}" stroke-width="{w}"'
def r(x,y,w,h,c,s='none',u=1,rx=0):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" {sw(c,s,u)}/>'
def o(x,y,k,c,s='none',u=1):return f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{k:.2f}" {sw(c,s,u)}/>'
def el(x,y,a,b,c,s='none',u=1):return f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{a:.2f}" ry="{b:.2f}" {sw(c,s,u)}/>'
def l(x,y,X,Y,c,u=1):return f'<path d="M{x:.2f} {y:.2f}L{X:.2f} {Y:.2f}" stroke="{c}" stroke-width="{u}"/>'
def p(d,c='none',s='none',u=1):return f'<path d="{d}" stroke-linejoin="round" {sw(c,s,u)}/>'
def xy(pts):return ' '.join('%.1f,%.1f'%tuple(z) for z in pts)
def poly(pts,c,s='none',u=1):return p('M'+xy(pts)+'Z',c,s,u)
def arc(x,y,z,d,b,c,w=1):
 return p('M'+xy([(x+z*cos(t),y+z*sin(t)) for t in (d+(b-d)*i/80 for i in range(81))]),'none',c,w)
def star(x,y,z,c):return pos(p('M0 -16 Q1 -1 16 0 Q1 1 0 16 Q-1 1 -16 0 Q-1 -1 0 -16',c),x,y,z/16)
def globe(z,c,c2,tilt=-18):
 a=o(0,0,z,c,c2,1.85)
 for i in range(1,9):a+=el(0,0,z*sin(pi*i/18),z,'none',c2,1.15)
 a+=l(0,-z,0,z,c2,1.1)
 for j in range(-8,9):
  dy=z*sin(pi*j/18);dx=z*cos(pi*j/18)
  a+=p(f'M{-dx} {dy} q {dx} {dx*.25} {dx*2} 0','none',c2,1.2)
 return wrap(a,f'rotate({tilt})')
def ribbon(x0,x1,func,w,c,holes,seed=9,step=None):
 X=list(range(x0,x1+1,3))+[x1];a=poly([(x,func(x)-w/2) for x in X]+[(x,func(x)+w/2) for x in X[::-1]],c)
 rng=random.Random(seed)
 for x in range(x0+6,x1-4,step or int(w/6.25)):
  y=func(x)
  for idx,t in enumerate([-.37,-.22,-.08,.052,.2,.35]):
   if idx==2 or rng.random()<.51:a+=o(x,y+w*t,w*(.026 if idx==2 else .051),holes)
 return a
def cover():
 a=''
 rng=random.Random(9)
 for i in range(115):
  x=rng.randint(8,740);y=rng.randint(28,653)
  a+=star(x,y,rng.random()*7+3,W) if i%9==0 else o(x,y,rng.random()*1.35+.32,['#5C8E96',G,W][i%3])
 a+=o(372,345,293,'none','#658381',.9)+o(372,345,275,'none','#658381',.6)
 for th in range(0,360,3):a+=pos(l(0,-293,0,-(303 if th%15==0 else 298),B,1.15),372,345,1,th)
 for j,c in enumerate([F,G,I]):a+=pos(el(0,0,424,122+j*22,'none',c,1),372,345,1,30+j*3)
 a+=pos(globe(242,B,N,-24),372,345)
 a+=pos(el(0,0,424,122,'none',G,1),372,345,1,30)
 a+=o(511,547,9,G)+o(511,547,16,'none',G)
 a+=star(134,157,21,I)+star(587,81,12,G)
 for j,(color,w) in enumerate([(G,16),(F,90),(I,24)]):
  fn=lambda x: 350-205*tanh((x-372)/194)+[-73,0,75][j]+(j-1)*.00038*(x-372)**2
  a+=ribbon(-8,757,fn,w,color,N,13+j,6 if j!=1 else 13)
 return svg(a,744,690)
def roll(z,c,hole):
 a=o(0,0,z,c,hole,3)
 for rad in range(32,z,6):a+=o(0,0,rad,'none',hole,1)
 a+=o(0,0,26,hole)+o(0,0,16,'none',c,2)
 return a
def chapter(k,light,a1,a2):
 a=''
 if k==1:
  a+=ribbon(-400,400,lambda x:70+93*sin(x*.0105-.3),64,a2,N,2)
  a+=pos(roll(160,a1,N),-48,-31)
  a+=pos(roll(97,I,N),116,46)
  a+=ribbon(-400,400,lambda x:-10-120*sin(x*.0084-.22),74,light,N,3)
  a+=star(158,195,13,a1)+star(-197,-155,15,I)
 elif k==2:
  for j in range(4):
   s=''
   for m in range(-4,5):
    y=m*21
    col=[a1,light,I][m%3];d=148+8*(4-abs(m))
    end=240+19*sin(m*13)
    s+=p(f'M99 {y} H{d} L{d+abs(y)*.72} {y*1.72} H{end}','none',col,2.6)+o(end,y*1.72,5,N,col,2.5)
    s+=r(88,y-6,48,12,I,N,2)
   a+=wrap(s,'rotate(%s)'%(90*j))
  a+=r(-109,-109,218,218,light,N,5,13)+r(-88,-88,176,176,N)+o(-98,-98,4,N)
  for m in range(-12,13):
   v=lambda x: 14*sin(x/10+m*.36)+m*4.7
   a+=p('M'+xy([(x,v(x)) for x in range(-75,76,2)]),'none',a1 if m<0 else I,1.7)
  a=wrap(a,'rotate(-17) scale(.88)')
 elif k==3:
  for j,c in enumerate([a2,a1,I]):
   x=-152+j*150;y=66-j*69
   a+=pos(r(-88,-116,176,232,c,N,4)+p('M-60 -78H-4M-60 -53H55M-60 -35H48M-60 -17H54M-60 1H31M-60 19H49','none',N,4)+o(33,69,23,N)+p('M21 68l8 9 16 -17','none',c,5),x,y,1,7)
  a+=p('M-183 -85 Q-165 -207 -53 -198','none',I,3)+p('M-60 -211l18 13 -19 11',I)+p('M61 115Q65 198 178 148','none',light,3)+p('M164 139l23 5 -12 21',light)
 elif k==4:
  a+=pos(globe(196,'none',a2,-17),0,0)
  for j in range(3):a+=pos(el(0,0,295,78+17*j,'none',a1,1.5),0,0,1,-32)
  a+=o(209,-177,11,a1)+o(-180,182,7,I)
  a+=pos(r(-139,-88,278,176,I,N,4)+poly([(-139,88),(0,-20),(139,88)],light,N,3)+poly([(-139,-88),(0,22),(139,-88)],I,N,4)+o(0,15,22,a1,N,3),0,0,1,-12)
  a+=star(-216,-121,17,I)+star(211,90,12,a1)
 elif k==5:
  a+=pos(r(-192,-200,385,405,I,N,3)+r(-155,-166,107,13,N)+r(21,-166,107,13,N)+l(-3,-180,-3,178,N,1),-25,-4,1,-7)
  rows=''
  for u in range(13):
   for c in range(2):
    x=-157+175*c;y=-122+23*u
    rows+=o(x,y,5,[a2,F][c])+l(x+16,y,x+40+(u*37+c*29)%86,y,N,3)
  a+=pos(rows,-25,-4,1,-7)
  a+=l(82,44,252,202,N,47)+l(82,44,252,202,a1,31)
  a+=o(65,32,117,light,N,6)+o(65,32,99,I,N,3)
  for j in range(-2,3):
   y=32+31*j;x=65-60+7*abs(j)
   a+=o(x,y,8,F)+l(x+18,y,x+105-11*abs(j),y,N,5)
  a+=arc(65,32,109,3.3,4.7,I,3)
 elif k==6:
  def pt(u,v,w):return ((u-v)*.87,(u+v)*.42-w)
  def cube(x,y,z,size,h,c,b):
   Z=[pt(x+i*size,y+j*size,z+h) for i,j in [(0,0),(1,0),(1,1),(0,1)]]
   return poly([Z[3],Z[2],pt(x+size,y+size,z),pt(x,y+size,z)],c,N,2.2)+poly([Z[2],Z[1],pt(x+size,y,z),pt(x+size,y+size,z)],b,N,2.2)+poly(Z,I,N,2)
  def join(u,v,color,wide):return l(*pt(*u),*pt(*v),color,wide)
  for x in [-129,129]:
   for y in [-129,129]:a+=join((x,y,-106),(x,y,108),light,6)
  a+=cube(-132,-132,-126,264,23,a1,light)
  for i in range(-100,101,25):
   a+=join((i,-126,-103),(i,126,-103),a2,1)+join((-126,i,-103),(126,i,-103),a2,1)
  for j in range(12):a+=cube(-51,-51,-102+6*j,102,6,a1,light)
  a+=o(0,31,14,N)
  for i in range(2):
   for j in [-1,1]:
    u=(j*129,-129,108);v=(j*129,129,108)
    a+=join(u if i else (-129,j*129,108),v if i else (129,j*129,108),a1,7)
  a+=join((-129,0,108),(129,0,108),I,8)+cube(-26,-26,58,52,55,light,a1)+p('M-18 -47H18L0 -8Z',a1)+l(0,-9,0,24,a1,2)
  for x,y in [(-129,-129),(129,129),(129,-129),(-129,129)]:a+=o(*pt(x,y,108),8,I,N,2)
 elif k==7:
  for i in range(8):a+=o(0,0,105+19*i,'none',a2,.85)
  for j in range(140):
   t=j*pi/70
   for h in range(3):
    z=112+h*30+sin(4*t+h)*7+cos(t)*19
    x=z*cos(t);y=z*sin(t)
    a+=o(x,y,(2.5+h*.8)*(1+.6*cos(t-1.1)),[I,a1,F][h])
  for i in range(4):
   a+=wrap(l(0,185,0,250,I,1.5)+l(-11,226,11,226,I,1.5)+o(0,226,5,N,I,1.5),'rotate(%d)'%(90*i))
  for j in range(65):
   t=j*.41
   a+=arc(0,0,121+(.5+sin(t))*15+j*.6,1+t,.7+t,I if j%3==2 else a1,1.3)
  a+=star(-204,131,10,I)+star(172,-158,17,I)
 elif k==8:
  for j in range(6):
   x=-230+j*92;q=(-150 if j<4 else 155);c=light if j<4 else a1
   for m in range(-3,4):
    a+=p(f'M{q+5*m} -159 C{q+5*m} -64 {x+3*m} -66 {x+3*m} 137','none',c,1.6)
   a+=p(f'M-317 14 C-254 16 {x+23} {50-17*j} {x+23} 140','none',I,2.6)
   a+=o(x+11,153,32,N,c,3)+o(x+11,153,20,c)+o(x+11,153,10,I)
  for j,col in [(-150,light),(155,a1)]:
   a+=o(j,-154,62,N,col,2)
   for i in range(4):a+=el(j,-154,51,11+i*13,'none',col,1.6)
  a+=star(-319,14,21,I)
 return svg(pos(a,372,255))
