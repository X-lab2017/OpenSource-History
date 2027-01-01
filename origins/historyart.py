"""第一篇的四幅矢量示意。图中文字单独排版，便于随书稿校订。"""
from art import *

STEEL = '#274957'
LINE = '#537580'
LIGHT = '#B0CFC7'
INK = '#091D28'
TEAL = '#11685F'
MUTE = '#C8C7B6'


def _arrow(x0, x1, y, color=G):
    return l(x0, y, x1-8, y, color, 2.4)+pos(p('M0 0L-11 -6V6Z', color), x1, y)


def _prints():
    """左端为程序，中间为电传打字机，右端五排各十张相同的结果。"""
    h = 234
    a = r(0,0,744,h,N)
    a += pos(roll(56,G,N),93,89)
    a += ribbon(-9,205,lambda x:130+18*cos((x-45)/32),37,I,N,9,6)
    a += _arrow(151,193,79,B)
    # 纸张下沿藏在印字辊内。图形只说明输出位置，不推定复制装置的形状。
    a += r(190,74,136,72,STEEL,B,2,8)
    a += r(198,85,122,26,INK)+r(198,99,122,5,B)
    a += p('M219 96V37 Q219 20 204 20H280Q299 20 299 37V96Z',I)
    a += p('M204 20Q188 20 188 36H219Q219 20 204 20Z',MUTE)
    a += l(232,64,286,64,F,2.6)
    for row in range(3):
        for col in range(4):
            x=232+col*14
            a+=r(x,70+row*7,9,2.4,STEEL)
    a += r(211,94,96,7,LINE,INK,2,2)
    a += r(182,115,152,54,B,INK,2,6)+r(182,157,152,13,TEAL,INK,2,3)
    a += r(195,122,126,30,STEEL,INK,1,3)
    for row in range(3):
        for col in range(11-row):
            a += o(203+col*11+row*5,128+row*9,3.2,G if col==7 and row==1 else I)
    a += r(320,86,17,9,LIGHT,INK,1,2)+r(331,78,7,22,G,INK,1,2)
    a += _arrow(347,385,100,G)
    # 5 行 × 10 列。折角和印记始终相同，表现同一张表的复制。
    sheet = p('M0 0H14L20 6V25H0Z',W)+p('M14 0V6H20Z',G)
    sheet += r(3,5,8,2,F)
    for row in range(4):
        for col in range(3):
            sheet+=r(3+col*5,10+row*3.5,3.5,1.6,STEEL)
    for row in range(5):
        for col in range(10):
            a+=pos(sheet,402+31*col,24+33*row)
    ls=[(33,190,123,'程序纸带',16,B),(222,38,75,'2  3  5  7',15,N),
        (178,190,160,'打印素数表',16,B),(389,190,330,'复制了 50 份计算结果',16,G)]
    return h,a,ls


def _book():
    """书脊处压低，页边分层。以两组短句意译书名及其副题。"""
    h=252
    a=r(0,0,744,h,N)
    for x,y,size,c in [(54,76,10,G),(693,152,12,B),(679,44,5,I),(65,188,5,I)]:
        a+=star(x,y,size,c)
    a+=el(374,226,315,10,INK)
    a+=p('M78 58H666V226H402Q372 248 342 226H78Z',F,INK,2)
    a+=p('M84 56H660V218H396Q372 240 348 218H84Z',TEAL,INK,2)
    # 每张纸沿装订线向两侧展开。
    def leaf(face,edge,off=0):
        return pos(p('M99 42Q224 5 372 50Q510 5 645 42V201Q507 166 372 214Q232 166 99 201Z',face,edge,1.25),0,off)
    for off in (14,10,6,3):
        a+=leaf(I,LINE,off)
    a+=leaf(W,MUTE)
    a+=p('M99 42Q224 5 372 50V214Q232 166 99 201Z',I)
    a+=p('M351 44L372 50L391 44L372 67Z',MUTE)
    a+=p('M347 43Q368 92 353 208L372 214V50Z','#DDDCCD')
    a+=p('M372 50L383 47Q372 108 383 210L372 214Z','#EDE6D5')
    a+=p('M372 50V214','none',LINE,1.4)
    a+=p('M550 188L572 190V232L561 224L550 232Z',G,N,1.2)
    a+=p('M119 57Q224 29 330 54M410 54Q514 29 625 57M119 177Q224 149 330 179M410 179Q513 149 625 177','none',LIGHT,1.15)
    for x in [225,518]:
        a+=l(x-82,71,x-42,71,TEAL,1)+l(x+42,71,x+82,71,TEAL,1)
        a+=star(x,153,6,F)
    a+=r(412,121,212,18,G)
    ls=[(185,58,80,'1951',17,TEAL),(111,87,228,'电子数字计算机的',22,N),
        (126,118,198,'程序编制',22,N),(466,58,104,'副题',16,TEAL),
        (401,87,234,'以 EDSAC 为例',21,N),(397,115,242,'如何使用子程序库',24,N)]
    return h,a,ls


def _spool(x,y,size,c):
    a=o(0,0,49,c,INK,2)+o(0,0,44,'none',N)
    for k in range(6):
        a+=wrap(el(0,-29,9,12,N),'rotate('+str(60*k)+')')
    a+=o(0,0,13,N)+o(0,0,8,'none',c,1.5)+o(0,0,3,c)
    return pos(a,x,y,size)


def _hopper():
    """左页比照霍珀口述的两种误认，右图示意从磁带库取用。"""
    h=232
    a=r(0,0,744,h,N)
    a+=l(371,25,371,208,LINE,1)
    a+=pos(r(-115,-65,230,130,TEAL),187,99,1,-4)
    a+=r(69,23,241,142,I)
    for x in range(82,310,12):
        a+=l(x,23,x,165,'#DAE2D7',.8)
    for y in range(34,163,12):
        a+=l(69,y,310,y,'#DAE2D7',.8)
    a+=l(99,23,99,165,'#E7A690',1.5)
    for y in (44,76,108,140):a+=o(83,y,4,N)
    for y in (64,124):
        a+=_arrow(172,220,y,TEAL)
        a+=el(257,y,27,23,'none',F,2)
        a+=arc(257,y,29,pi*.76,pi*1.52,F,1.2)
    # 铅笔靠在纸边，和右边的读带装置形成对照。
    pencil = r(-8,-72,16,104,G,INK,1.5)+r(-7,-71,5,103,I)
    pencil+=r(-8,-88,16,18,F,INK,1.5,3)+r(-9,-80,18,12,LIGHT,N,1.5)
    pencil+=l(-8,-76,8,-76,N,1)+l(-8,-72,8,-72,N,1)
    pencil+=poly([(-8,32),(8,32),(0,57)],I,INK,1.5)+p('M-3 47H3L0 57Z',N)
    a+=pos(pencil,318,110,1,16)
    # 读带与拼装的概念图。磁带沿着导轮经过读头。
    a+=r(414,25,166,145,STEEL,LIGHT,1.5,5)+r(422,34,150,96,INK,LINE,1,3)
    a+=p('M429 65V103Q429 116 442 116H552Q565 116 565 103V65','none',G,3)
    for x in (439,555):a+=o(x,104,9,N,B,2)+o(x,104,3,B)
    a+=r(482,99,30,17,I,N,1.3,2)+r(487,109,20,6,F)
    a+=_spool(461,66,.66,B)+_spool(533,66,.66,B)
    for i in range(5):a+=r(426+i*14,144,8,11,[G,G,B,I,I][i])
    for i in range(10):a+=l(518+i*5,144,518+i*5,156,B,1)
    a+=_arrow(592,624,96,B)
    a+=r(633,30,58,132,'none',LIGHT,1.5,2)
    for i in range(9):
        a+=r(639,36+i*14,46,9,G if i in (3,4,5) else LINE)
    ls=[]
    for y,z,v in [(64,'Δ','4'),(124,'B','13')]:
        ls.extend([(114,y-21,50,z,29,N),(231,y-21,52,v,29,N)])
    ls.extend([(45,186,272,'手抄时可能看错',17,I),(394,186,320,'机器从磁带调入子程序',17,B)])
    return h,a,ls


def _library():
    """展开钢柜的一扇门，框出被选中的一盒。两段纸带共用同一组孔。"""
    h=250
    a=r(0,0,744,h,N)
    a+=p('M73 24L29 40V183L73 194Z',STEEL,LIGHT,1.5)
    a+=p('M68 31L36 44V178L68 186Z','none',LINE,1)
    for i in range(5):a+=l(42,54+i*5,62,48+i*5,B,1.25)
    a+=r(38,104,6,27,INK,B,1,2)
    a+=r(73,22,224,174,STEEL,LIGHT,1.8)+r(81,29,208,159,INK)
    for row in range(4):
        y=33+39*row
        a+=r(81,y+33,208,3,LINE)
        for col in range(4):
            x=85+col*50
            selected=(row,col)==(1,3)
            bg=G if selected else (STEEL if (row+col)%3 else LINE)
            a+=r(x,y+2,46,30,bg,INK,1)
            a+=r(x-1,y,48,6,bg,INK,1)
            a+=r(x+7,y+10,32,10,I,INK,1)
            a+=r(x+14,y+24,18,3,N)
            a+=r(x+12,y+14,21 if selected else 14,1.8,N)
    a+=p('M282 87H304L335 56H377','none',G,1.8)
    a+=o(282,87,3.5,G)+pos(roll(66,G,N),396,115)
    # 同一段代码的两个物理拷贝。孔位和带长相同。
    for y,c in [(84,I),(171,B)]:
        a+=ribbon(416,756,lambda x:y+12*sin((x-416)*.031),44,c,N,7,8)
    a+=p('M505 113V148','none',G,2)+p('M499 141L505 151L511 141Z',G)
    ls=[(33,206,260,'钢柜里的纸盒',16,I),(309,206,176,'取出一卷',16,G),
        (500,24,182,'库里的纸带',16,I),(507,206,182,'复制的纸带',16,B)]
    return h,a,ls


def fig(key):
    return {'prints':_prints,'book':_book,'hopper':_hopper,'library':_library}[key]()
