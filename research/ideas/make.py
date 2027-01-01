from typeface import register,pdfmetrics
from catalog import ROOT, data, timeline, E, S, B, Q, H as hyp, P, T, index, inverted, links, direct, counts, dest
import sys
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase.pdfmetrics import stringWidth as sw
from pathlib import Path
import math,re
from math import sin,cos,atan2,pi
register()
W,H=566,774
M,R=34,532
U=R-M
ink='#121D2D';sub='#283951';muted='#536378';lt='#B2BBC1';paper='#FCFBF6';white='#FFFFFF'
b='#1439BA';sky='#E4EBFF';y='#FFDC2E';o='#AC3819';hot='#F05D2B';cream='#FFE9D7'
teal='#006657';ice='#DBF4E9';mint='#8BE8BD'
dst=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/'build'/'全球开源思想史与经典文献谱系_评审稿.pdf'
dst.parent.mkdir(exist_ok=True,parents=True)
c=canvas.Canvas(str(dst),pagesize=(W,H),pageCompression=1,pdfVersion=(1,5),initialFontName='N',initialFontSize=10)
c.setTitle('全球开源思想史与经典文献谱系 · 评审稿')
c.setAuthor('OpenSource-History · 开源史研究')
c._doc.Catalog.setPageLayout('SinglePage')
def fill(col): c.setFillColor(HexColor(col))
def stroke(col): c.setStrokeColor(HexColor(col))
def rect(x,t,w,h,col,br=None,wt=1):
    if col:fill(col)
    if br:stroke(br);c.setLineWidth(wt)
    c.rect(x,H-t-h,w,h,stroke=int(bool(br)),fill=int(bool(col)))
def line(x,t,x1,t1,col=ink,wt=.6,dash=None):
    c.saveState();stroke(col);c.setLineWidth(wt)
    if dash:c.setDash(*dash)
    c.line(x,H-t,x1,H-t1);c.restoreState()
def hr(t,x=M,x1=R,col=ink,wt=.8):line(x,t,x1,t,col,wt)
def dot(x,t,r,col=None,br=None,wt=1):
    if col:fill(col)
    if br:stroke(br);c.setLineWidth(wt)
    c.circle(x,H-t,r,stroke=int(bool(br)),fill=int(bool(col)))
def txt(s,x,t,size=12,f='B',col=ink,align='l',ls=0):
    w=sw(s,f,size)+ls*max(0,len(s)-1)
    if align=='r':x-=w
    if align=='c':x-=.5*w
    if x+w>W+.5 or x<-.5:print('WIDTH',s,x,w)
    if any(ord(v) not in pdfmetrics.getFont(f).face.charWidths for v in s): print('MISSING',f,s,''.join(v for v in s if ord(v) not in pdfmetrics.getFont(f).face.charWidths))
    fill(col);z=c.beginText(x,H-t)
    z.setFont(f,size);z.setCharSpace(ls);z.textOut(s);z.setCharSpace(0);c.drawText(z)
    return x+w
def mid(s,x,t,size=12,f='B',col=ink,ls=0):return txt(s,x,t,size,f,col,'c',ls)
def rt(s,x,t,size=12,f='B',col=ink,ls=0):return txt(s,x,t,size,f,col,'r',ls)
def multi(lines,x,t,sz,lead,f='B',col=ink,ls=0,align='l'):
    for i,s in enumerate(lines):txt(s,x,t+i*lead,sz,f,col,align,ls)
    return t+len(lines)*lead
stop='，。！？：、；）》”’」．％…】　！'
def arr(x,t,a,h,col=ink,wt=1.4,tip=4.3):
    g=atan2(h-t,a-x); line(x,t,a-0.4*tip*cos(g),h-.4*tip*sin(g),col,wt)
    fill(col);p=c.beginPath();p.moveTo(a,H-h)
    for sg in [-1,1]:p.lineTo(a+tip*cos(g+pi+sg*.5)*1.65,H-h-tip*sin(g+pi+sg*.5)*1.65)
    p.close();c.drawPath(p,stroke=0,fill=1)
def external(url,x,t,w,h):
    c.linkURL(url,(x,H-t-h,x+w,H-t),relative=0,thickness=0)
def link(n,x,t,w,h):
    c.linkRect('',f'pg{n}',(x,H-t-h,x+w,H-t),relative=0,thickness=0)
def fit(s,w,sz,f='B'):
    return min(sz,w/sw(s,f,sz)*sz)
navy='#0C2132'; ink='#102536'; muted='#526472'; sub='#224257'; paper='#FBFAF4'
b='#184CC4'; sea='#02695F'; ochre='#A54621'; tangerine='#F8683F'
cy='#A4EADB'; yellow='#FFD84F'; hair='#C8D1D1';soft='#E7F2ED';rose='#FFE6D7'
pal=[b,sea,ochre,'#5B479A','#19527D',sea,ochre,b,'#5B479A',sea]
dt={'研究':b,'史料':sea,'前沿':ochre}
N=0
def number(k):return str(k).zfill(2)
def doc(s,x,t,col=b,sz=10):
    end=txt(s,x,t,sz,'D',col);link(dest(s),x-1,t-sz-2,end-x+2,sz+6)
    return end

def lines(s,w,sz,f):
    tokens=re.findall(r'[A-Za-z0-9]+(?:[-./+·][0-9a-zA-Z]+)*|.',s)
    out=[];row=''
    for token in tokens:
        if row and sw(row+token,f,sz)>w+.01:
            if token[0] in stop+'〕.,?':row+=token;token=''
            elif row[-1] in '（《“‘「〔':token=row[-1]+token;row=row[:-1]
            out.append(row.rstrip());row=token.lstrip()
        else:row+=token
    if row.strip():out.append(row.rstrip())
    return out

def para(s,x,t,w=U,sz=12.5,lead=21,f='S',col=ink,just=True,cite=True):
    a=lines(s,w,sz,f)
    for i,row in enumerate(a):
        adv=(w-sw(row,f,sz))/max(1,len(row)-1)
        tr=min(adv,sz*.095) if just and i!=len(a)-1 else min(0,adv)
        if tr<-.85:print('TRACK',N,row,tr)
        pos=0;xx=x
        if cite:
            for m in re.finditer(r'[DT]\d{3}',row):
                v=row[pos:m.start()]
                if v:xx=txt(v,xx,t,sz,f,col,ls=tr)+tr
                ky=m.group()
                end=txt(ky,xx,t,sz,f,b,ls=tr)
                link(dest(ky),xx,t-sz,end-xx,sz+4);xx=end+tr;pos=m.end()
        if pos<len(row):txt(row[pos:],xx,t,sz,f,col,ls=tr)
        t+=lead
    return t

def pack(items,x,t,w,end,sz=13.7,lead=23,gap=12,f='S',col=ink):
    while True:
        ll=sum(len(lines(z,w,sz,f)) for z in items)
        if t+(ll-1)*lead+(len(items)-1)*gap<end:break
        sz-=.12;lead-=.25
        if sz<10.5:raise ValueError((N,str(items)[:48]))
    for v in items:t=para(v,x,t,w,sz,lead,f,col)+gap
    return t

def begin(n,mark,title,co=b,section='',dark=False):
    global N
    N+=1;assert n==N,(n,N)
    c.bookmarkPage('pg'+str(n),fit='Fit')
    if section:
        c.bookmarkPage('part'+str(n),fit='Fit')
        c.addOutlineEntry(section,'part'+str(n),level=0)
    c.addOutlineEntry(f'{n:03d}   {title}','pg'+str(n),level=1 if n>1 else 0)
    rect(0,0,W,H,navy if dark else paper)
    if n==1:return
    tc=white if dark else ink;mc=cy if dark else muted
    txt(mark,M,32,9.6,'B',cy if dark else co,ls=1)
    rt('全球开源思想史与经典文献谱系',R,32,9.2,'N',mc)
    hr(44,col=mc if dark else ink,wt=.75)
    rect(M,42,48,3,cy if dark else co)
    hr(733,col=mc if dark else hair)
    txt('OPEN SOURCE   /   HISTORY',M,753,8.5,'G',mc)
    for j,(v,p) in enumerate([('目录',3),('全景',5),('争论',74),('人物',84),('年表',89)]):
        x=228+46*j;txt(v,x,753,9,'B',tc);link(p,x-4,740,32,19)
    rt(str(n).zfill(3),R,755,14.5,'G',tc)
def big(s,t=91,sz=25,col=ink,width=U):txt(s,M,t,fit(s,width,sz),'B',col)
def caption(s,t,col=muted):
    txt(s,M,t,fit(s,U,10.7,'N'),'N',col)
def refs(items,x,t,sz=11,co=b,gap=13):
    for it in items:x=doc(it,x,t,co,sz)+gap
    return x
def end():c.showPage()
def band(what,text,t=610,col=sea,h=104):
    rect(M,t,U,h,soft);rect(M,t,4,h,col)
    txt(what,M+16,t+24,11.1,'B',col)
    pack([text],M+16,t+49,U-32,t+h-10,12.1,19,0,'N',ink)
def button(v,x,t,p,col=b,w=None):
    wd=w or sw(v,'B',10)+22
    rect(x,t,wd,24,col);mid(v,x+wd/2,t+16.5,fit(v,wd-14,10),'B',white)
    link(p,x,t,wd,24);return x+wd
def graph(x,t,w,h):
    c.saveState();c.translate(x,H-t);c.scale(w/498,h/300)
    for a in range(27):
        for j in range(14):c.setFillColor(HexColor('#335267'));c.circle(7+18.6*a,-(10+21.2*j),.8,stroke=0,fill=1)
    trails=[([7,7,7,7,7,7,7,7],cy,5),([7,7,3,3,3,3,5,5],yellow,4.7),([7,7,7,10,10,10,10,12],tangerine,5),([7,7,3,3,1,1,1,1],cy,2.4),([7,7,7,10,10,12,12,12],white,2.2),([7,7,7,7,7,4,4,1],tangerine,2.3),([7,7,3,3,3,7,7,7],yellow,2.3),([7,7,7,10,7,7,10,10],cy,2.6)]
    for ii,(ys,col,wid) in enumerate(trails):
        stroke(col);c.setLineWidth(wid);c.setLineCap(1)
        for i in range(7):
            if ii>0 and not any(ys[k]!=7 for k in range(i+2)):continue
            a=9+68.3*i;l=-10-21.2*ys[i];r=-10-21.2*ys[i+1]
            c.bezier(a,l,a+33,l,a+35.3,r,a+68.3,r)
    for i in range(8):
        used=set()
        for amt,col,_ in trails:
            y0=amt[i]
            if y0 in used:continue
            used.add(y0);a=9+68.3*i;l=-10-21.2*y0
            c.setLineWidth(2.6);stroke(col);fill(navy)
            c.circle(a,l,7.5 if y0==7 or i==7 else 5,stroke=1,fill=1)
            if y0==7:fill(col);c.circle(a,l,2,stroke=0,fill=1)
    c.restoreState()
begin(1,'','全球开源思想史与经典文献谱系',dark=True)
rect(M,39,25,25,yellow)
for i in (0,1,2):line(M+5,M+11+i*6,M+20,M+11+i*6,navy,2.4)
txt('全球开源科技简史',M+37,56,12,'B',white,ls=2)
rt('RESEARCH    /    01',R,56,10.6,'G',cy)
hr(80,col='#577181')
txt('全球开源思想史',M-2,160,51.5,'B',white,ls=1)
txt('与经典文献谱系',M-2,227,51.5,'B',yellow,ls=1)
txt('A HISTORY OF OPEN SOURCE IDEAS',M,268,14,'G',white,ls=1.1)
txt('AND A GUIDE TO KEY TEXTS',M,289,14,'G',white,ls=1.1)
graph(M,320,U,252)
hr(590,col='#577181')
txt('1949',M,639,34,'G',white);line(150,627,257,627,cy,2);txt('2026',274,639,34,'G',white)
rt('联合年表配套研究',R,637,11,'B',cy,ls=1)
txt('从共用程序到共同治理，谁能接过前人的工作？',M,677,15.8,'T',white)
hr(704,col='#577181')
txt('X-lab    /    OpenSource-History',M,734,10,'G',cy)
rt('评审稿   1.0     /     2027.01',R,734,10,'B',white)
link(3,0,0,W,H);end()

begin(2,'卷首   /   阅读提要','程序怎样变成后来者的起点',section='一    阅读与全景')
big(data['intro'][0][0],96,29)
para(data['intro'][0][1],M,140,U,14.4,24,'T',sub)
for j,(name,body) in enumerate(data['intro'][1:]):
    t=246+140*j
    hr(t,col=hair);txt('0'+str(j+1),M,t+34,21,'G',pal[j])
    txt(name,M+62,t+32,17,'B')
    para(body,M+62,t+62,U-62,12.7,20)
button('读八段历史',M,680,6,b,126);button('看两个命题',M+140,680,80,sea,126)
rt('点封面进目录   /   页脚可跳转',R,697,10,'N',muted)
end()

begin(3,'卷首   /   全书导航','目录')
big('目录',90,27);rt('编选说明   /   110',R,87,10.5,'N',muted);link(110,R-122,68,122,26)
for j,(name,p) in enumerate([('研究方法',4),('演化全景',5),('八段历史',6),('十二组争论',74),('两个命题',80),('人物索引',84),('年表反查',89),('文献考证',104)]):
    x=M+(j%4)*126;t=111+(j//4)*39
    rect(x,t,119,32,soft);txt(name,x+8,t+21,10.5,'B',sea);rt(number(p),x+111,t+21,10,'G',sea);link(p,x,t,119,32)
hr(209);txt('十个学科视角',M,235,16,'B')
rt('每题左页读论证，右页查五份文献',R,234,10,'N',muted)
for i,s in enumerate(S):
    k=i//3;xx=M+(k//5)*257;tt=268+(k%5)*92;co=pal[k]
    if i%3==0:
        txt(number(k+1),xx,tt,10,'G',co);txt(s['field'],xx+24,tt,13.5,'B',co)
        link(14+2*i,xx,tt-14,217,17)
    t=tt+21+(i%3)*18
    txt(s['concept'],xx+24,t,10.4,'N');rt(number(14+2*i),xx+227,t,10,'D',muted);link(14+i*2,xx+19,t-12,213,16)
    hr(tt+81,xx,xx+232,hair,.6)
end()
begin(4,'卷首   /   研究方法','如何使用这份文献谱系')
big('怎样从事件读到文献',90,27)
for i,(k,l) in enumerate([('研究','研究著作与论文'),('史料','原件与历史记录'),('前沿','新近研究与争论')]):
    x=M+i*169
    txt(str(counts[k]),x,150,30,'G',dt[k]);txt(l,x+60,147,10.6,'B',dt[k])
for i,(title,body) in enumerate(data['method']):
    t=178+i*99;hr(t,col=hair);txt(str(i+1).zfill(2),M,t+22,10.5,'G',b);txt(title,M+32,t+23,13.4,'B')
    para(body,M+32,t+45,U-32,11.3,17.5,'N',sub)
rect(M,673,U,37,navy)
mid(f'180 条年表记录     /     {links} 处关联     /     {direct} 处同源     /     {links-direct} 处主题对读',W/2,697,11.2,'B',white)
end()
begin(5,'卷首   /   思想演化全景','五个问题，八段历史',dark=True)
big('五个问题，八段历史',93,26,white)
txt('纵读同一问题的变化，横读同一时期的不同选择。点按格内编号可查出处。',M,121,11,'N',cy)
lanes=['怎样接续','凭何使用','如何协作','谁来支持','怎样验证']
m=[
['D001 子程序','T007 会员交换','T004 用户协会','T005 企业合作','D003 语言规范'],
['D007 系统说明','D032 法律边界','D005 开放讨论','D031 开发报酬','T018 课堂评注'],
['T032 编译工具','D036 通用许可','D033 公开招募','T029 磁带收费','D122 解释代码'],
['T042 组合系统','D041 社群准则','D017 用户调试','T049 发行服务','T048 汇集补丁'],
['D123 语言本地化','T057 通用定义','D054 同行生产','D057 声誉回报','D018 开发记录'],
['D019 保存历史','D040 远程交互','D063 正式职权','T096 联合机构','D021 交往信号'],
['D135 代码存档','D045 木兰许可','D120 项目托管','D111 共同资助','D130 参与研究'],
['D074 另起版本','D144 模型定义','D150 区域共建','D112 公共预算','D028 任务试验']]
hi=[cy,yellow,'#C4CEFF','#FFAC88',white]
for j,label in enumerate(lanes):mid(label,135+j*87,161,12.3,'B',hi[j])
for i,row in enumerate(m):
    t=175+i*58;hr(t,col='#3D5662')
    txt(E[i]['span'][:4],M,t+24,12,'G',white);txt(E[i]['span'][-4:],M,t+41,10,'A',cy)
    link(6+i,M,t+4,50,50)
    for j,val in enumerate(row):
        x=135+87*j;k,name=val.split()
        if k[0]=='D':
            z=index[k];assert int(z['year'][:4])>=int(E[i]['span'][:4]) or i in [4],(k,i)
        mid(k,x,t+22,9.2,'D',hi[j])
        mid(name,x,t+41,fit(name,82,10.8),'B',white);link(dest(k),x-40,t+6,80,47)
hr(639,col='#3D5662')
txt('读图说明',M,670,11,'B',yellow)
para('格内选择能代表问题的事件或作品，位置按所述年代排列。并列表示可比较，作者是否直接承接前说，须回到有引文或修订记录的具体段落。',M+72,670,U-72,11,18,'N',white,cite=False)
end()
for i,e in enumerate(E):
    co=pal[i];n=6+i
    begin(n,'历史纵读    /    '+e['id']+'    '+e['name'],e['title'],co,'二    八段历史' if i==0 else '')
    txt(e['span'],M,99,29,'G',co)
    rt(' / '.join(a['id'] for a in T if a['era']==i+1)[0:4]+' — '+[a['id'] for a in T if a['era']==i+1][-1],R,97,10,'D',muted)
    big(e['title'],143,24.4)
    hr(193,M+13,R-8,hair,1.3)
    for j,k in enumerate(e['events']):
        x=M+130*j;v=index[k]
        dot(x+8,193,4,co)
        txt(str(v['year']),x,178,11,'G',co)
        doc(k,x+45,178,muted,9)
        para(v['title'],x,216,110,10.7,15.5,'B',ink,False)
        link(dest(k),x,199,112,48)
    pack(e['body'],M,280,U,551,13.5,22.3,12)
    txt('这一时期的四个阅读入口',M,582,10.3,'B',co)
    refs(e['readings'],272,582,11.25,co,33)
    band(e['caption'],e['boundary'],608,co,106);end()

def micro(i,s,co):
    t=153
    if i in [4,6,10]:
        v={4:[('新增代码行','88%',.88),('问题修复','66%',.66),'D018  /  Apache 前十五位贡献者的两种份额'],
           6:[('指定任务','快 55.8%',None),('成熟仓库','耗时多 19%',None),'D026、D028  /  不同试验，不作相减'],
           10:[('重建一次','41.5 亿美元',None),('各自重建','8.8 万亿美元',None),'D050  /  两种假设下的估计，不能相加']}[i]
        for z,(name,num,width) in enumerate(v[:2]):
            x=M+z*254
            txt(name,x,t+9,11,'B',sub)
            rt(num,x+226,t+10,16,'B',co)
            rect(x,t+21,227,4,hair);rect(x,t+21,227*(width or 0),4,co)
        txt(v[2],M,t+47,10.2,'N',muted)
    else:
        for z,name in enumerate(s['steps']):
            x=M+z*175
            rect(x,t-4,148,44,soft);rect(x,t-4,4,44,co)
            txt(str(z+1).zfill(2),x+12,t+22,9,'D',co)
            txt(name,x+33,t+23,fit(name,109,12),'B',ink)
            if z<2:arr(x+154,t+17,x+169,t+17,muted,.9,3)

for i,s in enumerate(S,1):
    a=14+(i-1)*2;co=pal[(i-1)//3]
    begin(a,s['id']+'    /    '+s['field'],s['concept'],co,'三 · '+number(1+(i-1)//3)+'    '+s['field'] if (i-1)%3==0 else '')
    txt(s['concept'],M,75,13.5,'B',co)
    rt('论证    /    '+s['readings'][0]+' – '+s['readings'][-1],R,74,9.6,'B',muted)
    big(s['title'],119,25.7)
    micro(i,s,co)
    pack(s['body'],M,239,U,530,13.9,23.5,14)
    band('再往前问一步',s['test'],558,co,103)
    txt('年表',M,700,10.8,'B',muted)
    refs(s['events'],M+37,701,10.7,co,13)
    txt('参读',M+190,700,10.8,'B',muted)
    refs(s['related'],M+226,701,10.7,co,16)
    button('读文献     '+number(a+1),R-116,684,a+1,co,116)
    end()
    begin(a+1,s['id']+'    /    '+s['concept'],s['readings'][0]+'–'+s['readings'][-1]+'  '+s['concept'],co)
    big('文献与原件',83,19.5,co)
    rt('点题名查来源     ● 同源     ○ 对读',R,81,10.2,'B',muted)
    for j,ref in enumerate(s['readings']):
        d=index[ref];x=M+79;t=101+121.7*j;color=dt[d['category']]
        hr(t,col=hair)
        txt(ref,M,t+24,13,'G',color)
        txt(d['year'],M,t+43,fit(d['year'],71,10.9),'B',ink)
        txt(d['category'],M,t+66,10,'B',color)
        txt(d['access'],M,t+83,9,'N',muted)
        w=U-81
        author=d['author']
        if 'ş' in author or 'ć' in author:
            author=author.replace('、',', ')
            txt(author,x,t+17,fit(author,w,10.3,'G'),'G',color)
        else:txt(author,x,t+17,fit(author,w,10.3),'B',color)
        name=d['title']
        sz=11.25
        while len(lines(name,w,sz,'B'))>2:sz-=.15
        y1=para(name,x,t+35,w,sz,14,'B',ink,False,False)
        external(d['url'],x,t+22,w,y1-t-23)
        txt(d['edition'],x,y1+1,fit(d['edition'],w,9.6,'N'),'N',muted)
        yy=para(d['note'],x,y1+19,w,11.05,15.5,'S')
        if yy>t+114:print('REF SIZE',N,ref,y1-t,yy-t)
        xx=x
        for li in d['links']:
            k=li['event']
            dot(xx+2,t+109.3,2.25,color if li['relation'].startswith('同一') else None,color,.75)
            xx=doc(k,xx+10,t+112.6,color,9.7)+19
        if xx>R+15:print('OVER',ref)
        link(a,M,t+3,67,90)
    end()
for i,group in enumerate(['报酬与动力','价值与许可','协作与资源','企业与社区','机构与自主','模型与智能体']):
    begin(74+i,'争论    /    '+number(i+1),group,ochre,'四    十二组争论' if not i else '')
    big(group,85,21)
    rt('两种主张均由编者概括',R,82,10.4,'N',muted)
    for z,q in enumerate(Q[2*i:2*i+2]):
        t=105+310*z;hr(t,col=ochre,wt=1.4)
        txt(q['id'],M,t+32,12,'G',ochre)
        txt(q['title'],M+51,t+33,fit(q['title'],U-51,17.8),'B',ink)
        for k,text in enumerate([q['first'],q['second']]):
            x=M+k*256;col=b if k==0 else sea
            rect(x,t+54,242,86,sky if k==0 else soft)
            txt('A' if k==0 else 'B',x+10,t+77,11.2,'G',col)
            pack([text],x+32,t+76,198,t+131,11.35,16.5,0,'N',ink)
        txt('怎样判断',M,t+169,11,'B',ochre)
        pack([q['test']],M+72,t+169,U-72,t+246,12.35,19.6)
        refs(q['events'],M,t+275,10.6,sea,14);refs(q['readings'],R-153,t+275,10.6,b,24)
    end()
for i,hp in enumerate(hyp):
    n=80+i;co=[b,b,sea,sea][i];lab=['待检验的判断','可能的机制','可比证据','竞争解释'] if not i%2 else ['研究单位','比较安排','观察指标','反证与偏差']
    if i==2:lab=['两个观察对象','从取得到再用','有支持的环节','竞争解释']
    begin(n,'研究命题    /    '+hp['label'],hp['title'],co,'五    两个研究命题' if i==0 else '')
    big(hp['title'],93,24.3);caption('从案例到命题   /   '+('组织边界' if i<2 else '社会创新能力')+('     ·     研究设计，尚未实施' if i%2 else ''),119)
    for j,p in enumerate(hp['body']):
        t=144+j*101;hr(t,col=hair)
        txt(str(j+1).zfill(2),M,t+24,11.5,'G',co);txt(lab[j],M,t+46,11.5,'B',co)
        pack([p],M+98,t+24,U-98,t+92,12.15,19.5,0)
    band(hp['key'],hp['text'],561,co,101)
    refs(hp['events'],M,697,11,co,17);refs(hp['readings'],R-202,697,11,b,22);end()

for j,name in enumerate(data['groups']):
    n=84+j;begin(n,'人物索引    /    '+number(j+1),name,sea,'六    五十位人物' if not j else '')
    big(name,87,22)
    rt('右栏可查对应文献与相关事件',R,84,10,'N',muted)
    for z,p in enumerate(P[j*10:j*10+10]):
        t=110+z*60.4;hr(t,col=hair)
        txt(p['id'],M,t+24,9.3,'D',sea)
        txt(p['name'],M+40,t+23,fit(p['name'],185,12.5),'B')
        txt(p['latin'],M+40,t+41,fit(p['latin'],182,9.7,'N'),'N',muted)
        pack([p['note']],M+229,t+21,202,t+54,10.9,15.4,0,'N',ink)
        doc(p['document'],R-39,t+22,b,10)
        doc(p['event'],R-39,t+41,sea,10)
    end()
for j in range(15):
    packT=T[j*12:j*12+12];n=89+j
    title=packT[0]['id']+' – '+packT[-1]['id']
    begin(n,'联合年表反查    /    '+number(j+1),title,b,'七    联合年表反查' if not j else '')
    big(title,82,20.2)
    rt('●  同一作品或事件记录     ○  主题对读',R,79,10.3,'B',muted)
    caption('点标题查年表首条来源，点 D 号读文献。旧页列原年表页码，＊ 表示首条来源仅据摘录。',106)
    for z,a in enumerate(packT):
        key=a['id'];t=123+49*z
        hr(t,col=hair)
        txt(key,M,t+22,11.4,'G',b);txt(str(a['year']),M,t+37,9.7,'D',muted)
        txt(a['title'],M+60,t+19,fit(a['title'],U-144,11.7),'B')
        external(a['sources'][0]['url'],M+60,t+3,U-146,20)
        rt('旧页  '+str(a['page'])+(' ＊' if a['sources'][0]['access']!='页面记录' else ''),R,t+19,9.8,'N',muted)
        xx=M+60
        for ref,flag in inverted[key]:
            col=b if flag else sea
            dot(xx+2,t+34.4,2.1,col if flag else None,col,.75)
            xx=doc(ref,xx+10,t+38,col,9.7)+16
        if xx>R+16:print('LONG',key)
        rt('第 '+str(a['era'])+' 篇',R,t+38,9.7,'N',muted);link(a['era']+5,R-39,t+25,44,20)
    end()

for i,unit in enumerate(data['lineage']):
    n=104+i;co=pal[i]
    begin(n,'文献谱系考证    /    '+number(i+1),unit['title'],co,'八    十八组文献关系' if i==0 else '')
    big(unit['title'],90,24)
    caption('左侧为被引用或承接的材料，右侧为后文。点编号看书目，点定位说明打开来源。',117)
    for j,item in enumerate(unit['rows']):
        t=142+192*j;hr(t,col=co,wt=1.1)
        doc(item['origin'],M,t+28,co,11.5)
        arr(M+42,t+24,M+63,t+24,co,1.1,3.5)
        doc(item['response'],M+72,t+28,co,11.5)
        txt(item['relation'],M+124,t+28,10.4,'B',co)
        rt('L'+number(i*3+j+1),R,t+28,10.6,'G',muted)
        txt(item['title'],M,t+60,fit(item['title'],U,16.6),'B',ink)
        pack([item['comment']],M,t+89,U,t+137,12.45,19.6)
        rect(M,t+146,U,29,soft)
        txt('核对位置',M+10,t+165,10.1,'B',co)
        txt(item['locator'],M+70,t+165,fit(item['locator'],U-86,10.3,'N'),'N',sub)
        external(index[item['response']]['url'],M,t+146,U,29)
    end()

begin(110,'卷末    /    编选说明','来源、限度与后续核验',sea,'九    编选说明')
big('哪些结论还需要证据',94,26)
for i,(k,v) in enumerate(data['end']):
    t=127+i*111;hr(t,col=hair)
    txt(k,M,t+25,13,'B',sea)
    pack([v],M,t+52,U,t+101,12,19.1)
rect(M,586,U,119,navy)
txt('OpenSource-History',M+18,619,15.6,'G',white)
txt('研究底稿、年表原件索引与版本修订',M+18,648,11.9,'B',cy)
txt('github.com/X-lab2017/OpenSource-History',M+18,679,11.3,'D',white)
external('https://github.com/X-lab2017/OpenSource-History',M,586,U,119)
end()
assert N==110
c.save()
print('完成',dst,N)
