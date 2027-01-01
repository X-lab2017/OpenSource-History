"""四幅跨篇图版。用正文排版器叠印图中文字。"""
from art import *


def _arrow(x1, x2, y, hue):
    return l(x1,y,x2-6,y,hue,2.6)+pos(p('M0 0 -12 -6 -12 6Z',hue),x2,y)


def _reel(c):
    # 磁带卷盘俯视。六块镂空露出内层的带卷。
    a=o(0,0,99,c)+o(0,0,94,'none',N,1.8)+o(0,0,88,'none',N,1.1)
    sector=p('M36 -9 Q36 -12 40 -14 L72 -29 Q80 -32 81 -24 Q88 0 81 24 Q80 32 72 29 L40 14 Q36 12 36 9 Z',N)
    for radius in range(46,80,4):
        x,y=radius*cos(.318),radius*sin(.318)
        sector+=p(f'M{x:.2f} {-y:.2f} A{radius} {radius} 0 0 1 {x:.2f} {y:.2f}','none',c,1.2)
    for k in range(6):
        a+=pos(sector,0,0,1,60*k+15)
        a+=pos(o(62,0,2.1,N),0,0,1,60*k+45)
    a+=o(0,0,31,N)+o(0,0,26,c)+o(0,0,19,N)
    for k in range(3):
        a+=pos(r(-4,16,8,7,N),0,0,1,120*k)
    return a


def _tape():
    a=r(0,0,744,248,N)
    a+=pos(_reel(B),151,124)
    labels=[]
    for j,(heading,desc,hue) in enumerate([
        ('第一张标签　怎样取出程序','列出取出文件的命令',G),
        ('第二张标签　谁能收到磁带','限已获 UNIX 许可者',B)]):
        y=28+j*108
        a+=l(231,y+41,333,y+41,hue,2)+o(231,y+41,5,hue,N,1.5)
        a+=pos(p('M0 41 37 0H363V82H37Z',I)+p('M0 41 37 0H62V82H37Z',hue)+o(36,41,9,N)+o(36,41,13,'none',N,1.5),315,y)
        a+=l(315,y+41,351,y+41,N,2)
        a+=l(398,y+41,657,y+41,N,.8)
        labels.extend([(392,y+7,270,heading,18,N),(392,y+48,270,desc,16,N)])
    return 248,a,labels


def _pipes():
    a=r(0,0,744,224,N)
    # 同一批六条记录从左到右依次排列、分页、交给打印机。
    bars=[(17,B),(25,B),(33,B),(41,G),(49,G),(57,G)]
    def records(x,y,numbers,step=14,scale=1):
        marks=''
        for j,k in enumerate(numbers):
            width,hue=bars[k]
            marks+=r(0,j*step,width,7,hue)
        return pos(marks,x,y,scale)
    a+=r(58,34,96,120,'none',I,2)+records(78,56,[4,1,3,5,0,2])
    a+=r(223,34,96,120,'none',I,2)+records(243,56,range(6))
    for k in range(2):
        y=34+k*65
        a+=r(392,y,96,55,'none',I,2)+records(412,y+10,range(3*k,3*k+3))
    for left,right in [(169,208),(336,375),(504,543)]:
        a+=_arrow(left,right,94,F)
    # 连续纸上保留两组记录与页间虚线。
    a+=r(555,73,142,54,B,N,2,5)+r(563,83,126,33,N,rx=3)
    a+=r(578,26,96,139,I,N,2)+r(590,31,72,128,N)
    for j in range(13):
        for x in (584,668):
            a+=o(x,35+j*10,1.9,N)
    a+=records(597,41,[0,1,2])+records(597,111,[3,4,5])
    for i in range(9):
        a+=l(592+8*i,95,596+8*i,95,I,1.4)
    a+=r(566,77,120,13,I,N,2,2)+r(570,99,112,7,I,N,1.2,1)
    return 224,a,[(x-73,174,146,lab,17,I) for x,lab in [(106,'原始记录'),(271,'排序'),(440,'分页'),(626,'打印')]]


def _keyboard():
    a=r(0,0,744,242,N)
    labels=[]
    for j,(x,hue,top,bottom) in enumerate([
        (50,B,'芬兰键盘','已有按键对照表'),
        (448,G,'美式键盘','请熟悉这种键盘的人帮忙')]):
        # 仅绘示意键区，强调要适配的键位，不标作原型键盘复原。
        a+=r(x,68,246,104,hue,'none',1,6)
        a+=r(x+5,73,236,94,N,rx=4)
        rows=[[1]*12+[1.75],[1.5]+[1]*11+[1.25],[1.75]+[1]*10+[2],[2.25]+[1]*9+[2.5],[1.5,1.25,8.25,1.25,1.5]]
        for m,row in enumerate(rows):
            h=x+11
            for k,u in enumerate(row):
                accent=(m,k) in {(0,2),(1,11),(2,10),(2,11),(3,9)}
                a+=r(h,79+17*m,u*16.5-2,14,hue if accent or u>1 else I,rx=1.6)
                if u==1 and not accent:
                    a+=l(h+4,85+17*m,h+9,85+17*m,N,1.2)
                h+=16.5*u
        labels.extend([(x,22,246,top,19,hue),(x-18,188,282,bottom,16,I)])
    # 公开求助随发布说明传向拥有另一种设备的读者。
    a+=l(296,120,327,120,B,2)+_arrow(416,448,120,G)
    envelope=r(-44,-28,88,56,I,N,2)+poly([(-44,28),(0,-7),(44,28)],G,N,2)
    envelope+=poly([(-44,-28),(0,6),(44,-28)],I,N,2)+o(0,6,7,F,N,1.8)
    a+=pos(envelope,372,120,1,-9)
    return 242,a,labels


def _price():
    a=r(0,0,744,242,N)
    # 大学校舍只表示机构，不摹写具体楼宇。
    roof=p('M-64 -20 0 -54 64 -20Z',I)+p('M-45 -25 0 -47 45 -25Z',N)+o(0,-34,5,G)
    hall=roof+r(-56,-17,112,6,I)+r(-56,42,112,6,I)+r(-64,51,128,6,I)
    for x in [-46,-23,0,23,46]:
        hall+=r(x-5,-5,10,42,B)+r(x-8,-8,16,5,I)+r(x-8,35,16,5,I)
    a+=pos(hall,114,115)
    for x,c in [(372,G),(630,B)]:
        a+=pos(_reel(c),x,115,.585)
    a+=_arrow(186,304,115,G)+_arrow(440,562,115,B)
    return 242,a,[(35,186,158,'伯克利',18,I),(276,186,192,'购带者',18,I),(550,186,160,'其他接收者',18,I),
                  (148,53,194,'每盘 1,000 美元',17,G),(408,53,188,'可按许可再分发',17,B)]


def fig(key):
    return {'tape':_tape,'pipes':_pipes,'keyboard':_keyboard,'price':_price}[key]()
