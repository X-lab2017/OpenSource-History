from typeface import register,pdfmetrics
from catalog import *
from catalog import R as RR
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
dst=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/'build'/'全球开源实践史与创新组织方式的演化_评审稿.pdf'
dst.parent.mkdir(exist_ok=True,parents=True)
c=canvas.Canvas(str(dst),pagesize=(W,H),pageCompression=1,pdfVersion=(1,5),initialFontName='N',initialFontSize=10)
c.setTitle('全球开源实践史与创新组织方式的演化 · 评审稿')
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

def para(s,x,t,w=U,sz=12.5,lead=21,f='S',col=ink,just=True,cite=False):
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
    rt('全球开源实践史与创新组织方式的演化',R,32,9.2,'N',mc)
    hr(44,col=mc if dark else ink,wt=.75)
    rect(M,42,48,3,cy if dark else co)
    hr(733,col=mc if dark else hair)
    txt('OPEN SOURCE   /   HISTORY',M,753,8.5,'G',mc)
    for j,(v,p) in enumerate([("目录",3),("通史",6),("实证",58),("结论",62),("出处",68)]):
        x=228+46*j;txt(v,x,753,9,'B',tc);link(p,x-4,740,32,19)
    rt(str(n).zfill(3),R,755,14.5,'G',tc)
def big(s,t=91,sz=25,col=ink,width=U):txt(s,M,t,fit(s,width,sz),'B',col)
def caption(s,t,col=muted):
    txt(s,M,t,fit(s,U,10.7,'N'),'N',col)
def refs(items,x,t,sz=11,co=b,gap=13):
    for it in items:x=doc(it,x,t,co,sz)+gap
    return x
def end():c.showPage()
assert validate()
navy='#092B33';ink='#0D2A31';sub='#25484C';b='#1759A9';sea='#006957';ochre='#A9391D';cy='#9DEADB';yellow='#FFDB50'
pal=[sea,b,ochre,'#694295','#12657B','#994020','#245841','#414EB0']
def go(id,x,t,w,h):
    if id in C or id in RR or id in G:link(dest(id),x,t,w,h)
    else:external(src(id),x,t,w,h)
def tags(ids,x,t,col=b,sz=10.8,cid=None,gap=13):
    for s in ids:
        if cid:
            dot(x+3,t-3,2.6,col if s in C[cid]['subject_links'] else None,col,.75);x+=10
        x1=txt(s,x,t,sz,'D',col)
        go(s,x-3,t-sz-3,x1-x+6,sz+8)
        x=x1+gap
    return x
def box(label,body,t=597,ht=113,co=sea,dark=False):
    rect(M,t,U,ht,sea if dark else soft);rect(M,t,4,ht,cy if dark else co)
    txt(label,M+15,t+23,11.5,'B',yellow if dark else co)
    pack([body],M+15,t+47,U-30,t+ht-10,12.5,19,0,'N',white if dark else ink)
def ell(x,t,r,co):
    dot(x,t,r,co)
    dot(x,t,r*.38,navy)
def wave(x,t,x2,t2,col,wt=2):
    stroke(col);c.setLineWidth(wt)
    c.bezier(x,H-t,(x+x2)/2,H-t,(x+x2)/2,H-t2,x2,H-t2)
def titleBox(txt1,p,top,co=b):
    txt(txt1,M,top,13.6,'B',co);rt(number(p),R,top,13,'G',co);hr(top+10,col=hair);link(p,M,top-16,U,26)
def fillline(ids,t,co=sea):
    if isinstance(ids,str):ids=ids.split()
    tags(ids,M,t,co)
def numberbox(x,y,val,desc,col=b):
    txt(val,x,y,26,'G',col);txt(desc,x,y+24,10.9,'N',sub)
begin(1,'','全球开源实践史与创新组织方式的演化',dark=True)
rect(M,38,19,19,yellow);rect(M+7,45,5,5,navy)
txt('OPEN SOURCE     /     HISTORY',66,53,12,'G',cy,ls=1.1)
rt('研究评审稿   1.0',R,54,12,'B',cy)
hr(75,col=cy)
txt('全球开源实践史',M,162,52,'B',white,ls=2.3)
txt('与创新组织方式的演化',M,225,41.8,'B',white,ls=.55)
txt('1949',M,307,44,'G',yellow);hr(291,174,247,yellow,3);txt('2026',266,307,44,'G',yellow)
for i in range(5):
    for j in range(8):
        x=M+7+j*11;y=397+i*20
        if ((j*3+i*i)%7 in (1,2,4,6)):dot(x,y,3.8,cy)
        else:dot(x,y,3,None,'#317069',.6)
for i,(t,t2) in enumerate([(397,397),(417,397),(437,497),(457,497),(477,567)]):
    wave(133,t,214,t2,[cy,cy,yellow,yellow,white][i],2.4)
for x1,a,x2,z,col in [(214,397,356,355,cy),(214,397,356,457,cy),(214,497,356,457,yellow),(214,497,356,557,yellow),(214,567,356,557,white),(356,355,519,425,cy),(356,457,519,425,cy),(356,457,519,535,yellow),(356,557,519,535,white),(356,557,519,616,yellow)]:
    wave(x1,a,x2,z,col,3.1)
for x,ts in [(214,[397,497,567]), (356,[355,457,557]), (519,[425,535,616])]:
    for j,t in enumerate(ts):ell(x,t,11,[cy,yellow,white][j])
txt('一项成果离开原来的团队，',M,601,17.5,'B',white)
txt('还有谁能把它做下去？',M,633,17.5,'B',white)
hr(690,col=cy);txt('全球开源科技简史   /   专题研究  02',M,724,12,'B',cy)
rt('X-lab    ·    OpenSource-History',R,724,11,'G',cy);end()
begin(2,'写在前面','一项成果的第二任主人',sea,'导论与历史分期')
big('一项成果的第二任主人',96,29)
txt('从一所图书馆说起',M,132,15,'B',sea)
pack(['2000 年 1 月，新西兰一家图书馆启用了自己参与开发的软件。到 7 月，陌生人可以下载它。又过了一个月，波兰传来一个请求，希望它能适应别的语言。12 月，开发公司以外的人送来了第一份补丁。','把这几件事压成“Koha 诞生于 2000 年”，就会错过一个耐人寻味的过程。先有人愿意拿它来用，再有人带着自己的困难来，最后有人把解决办法交了回来。','本书从这些交接处观察开源。技术史可以告诉我们一项发明怎样出现，思想史追问人们为什么主张共享。实践史接着看，当另一些人想把成果接过去时，他们实际取得了什么，又被什么拦住。'],M,180,U,409,14.3,24.5,13)
hr(431,col=sea,wt=2)
txt('本书的判断',M,465,13,'B',sea)
pack(['开源给后来者留下了另行组织工作的机会。这个机会能否兑现，取决于接手者能否取得所需材料、作出自己的判断，并在原团队缺席时继续交付。','当接手者还能教会再下一批人这样做，已有知识才可能转化为更多人的创新能力。前一层已有多种历史记录，后一层仍有待更严格的检验。'],M,503,U,660,14.4,24,13,'T')
tags(['C11','R032','H01','H03'],M,700);rt('点击编号查阅出处',R,700,10,'N',muted);end()
begin(3,'阅读导航','目录')
big('目录');caption('先按年阅读，再沿任一条线索跳到具体案例。页脚可返回主要部分。',121)
for j,(v,n) in enumerate([('研究方法与关系图',4),('沿联合年表读八段历史',6)]):titleBox(v,n,164+j*36)
for j,f in enumerate(F):
    t=250+39*j;co=pal[j];txt(number(j+1),M,t,12,'G',co)
    txt(f['name'],M+37,t,12.8,'B',ink)
    txt(f['heading'],M+188,t,12.2,'N',sub);rt(str(f['page']),R,t,12.5,'G',co)
    hr(t+11,col=hair);link(f['page'],M,t-17,U,28)
for j,(v,n) in enumerate([('实证小史　九次发布中的图书馆与测试者',58),('综合讨论　创新能力怎样留在原团队以外',62),('资料索引　102 项来源与 9 份发布记录',68),('评审札记与版本说明',79)]):titleBox(v,n,580+j*38,sea)
end()
begin(4,'研究方法','怎样确认一次交接')
big('怎样确认一次交接')
caption('研究范围为 1949 至 2026 年。开源得名以前的实践，沿用当时的具体称呼。',121)
for j,(h,v) in enumerate([('取样有意偏向留下多种记录的事件','每条线索选四例，优先寻找版本、人员、规则或机构起了变化的时刻。案例来自前两项研究的线索与本次补查。史料较完整、仍在维护的项目更容易入选，数量不代表各地区或年代的真实份额。'),('把公告与做成的事分开','一份备忘录能说明计划，发布记录能说明某版已经交付，独立运行还要看接手方的记录。遇到冲突，优先为具体动作找同期原件，并列保留不能消解的差别。口述和机构自述用于解释动机。'),('给每一条关系写上动词','每例选出三条可查记录，另有两组合并与孵化材料，共一百条。日期可指事件、发布、报道或财年，依旁注判读。箭头表示写明的动作。比较相近的实践不意味着彼此传授。')]):
    t=168+j*139;txt(number(j+1),M,t,15,'G',sea);txt(h,M+39,t,14.7,'B')
    pack([v],M+39,t+27,U-39,t+120,12.6,20,0)
box('五种编号，三种读法','C 为案例，G 为关系，R 为本册来源。点 R 可到书后，再点题名查看原件。T 指向联合年表，D 指向思想史文献。实心圆表示同题，空心圆提供比较。H 指向前册提出的研究命题与检验方案。',581,129)
end()
begin(5,'研究方法   /   关系图','一份底本可以有几个继承者')
big('一份底本可以有几个继承者')
caption('三个方向不同的实例。图中每条连线均有对应记录，方框代表当事组织或交接的成果。',123)
for i,(h,a0,a1,a2,v,ids) in enumerate([
('分流　同一套件走向两处','OpenOffice.org','LibreOffice','Apache 孵化器','2010 年部分贡献者另发测试版。次年甲骨文向 Apache 提交原代码。','C22 R065 R066'),
('合并　两家组织成立一家基金会','Linux 基金会','开发实验室 OSDL','自由标准组织 FSG','2007 年两方合并。两项记录指向同一次事件。','G097 G098 R095'),
('接续　从旧版本走到独立发行','Redis 7.2.4','Valkey','稳定版 7.2.5','2024 年先确认继续开发的底本，4 月再用一次发行证明能交付。','C16 R050 R051')]):
    t=166+186*i;co=pal[i];txt(h,M,t,14.1,'B',co);tags(ids.split(),388,t,co,9.4,gap=9)
    def node(x,y,s,w=170):
        rect(x,y,w,36,co);mid(s,x+w/2,y+23,fit(s,w-12,12.2),'B',white)
    if i<2:
        node(M,t+55,a0);node(R-170,t+29,a1);node(R-170,t+81,a2)
        for y in (t+47,t+99):
            if i==0:arr(M+172,t+73,R-174,y,co,1.5)
            else:arr(R-172,y,M+174,t+73,co,1.5)
    else:
        for j,s in enumerate([a0,a1,a2]):node(M+181*j,t+54,s,136)
        for j in (0,1):arr(M+181*j+139,t+72,M+181*j+178,t+72,co)
    para(v,M,t+145,U,12.1,19,'N');hr(t+162,col=hair)
end()
for j in range(4):
    begin(6+j,'通史   /   依联合年表原分期',str(timeline['eras'][j*2]['start'])+' 至 '+str(timeline['eras'][j*2+1]['end']),sea)
    for m in range(2):
        ix=j*2+m;t=83+m*332;er=timeline['eras'][ix];e=E[ix];co=sea if not m else b
        txt(str(er['start'])+' — '+str(er['end']),M,t,18.6,'G',co)
        rt(er['title'],R,t,12.3,'B',co)
        txt(e['heading'],M,t+40,fit(e['heading'],U,20.5),'B')
        pack([e['story']],M,t+75,U,t+166,13,21,0)
        hr(t+180,col=hair)
        for u,key in enumerate(e['timeline']):
            dy=t+203+21*u
            tags([key],M,dy,co,10.6);txt(str(T[key]['year']),85,dy,10.2,'G',muted)
            txt(T[key]['title'],129,dy,fit(T[key]['title'],U-97,11.2,'N'),'N')
        txt('选读',M,t+294,10.5,'B',co);tags(e['cases'],83,t+294,co)
        if m==0:hr(394,col=sea,wt=1.2)
    end()
def casepage(obj,co,fn):
    key=obj['id'];begin(obj['page'],key+'    /    '+fn,obj['title'],co)
    txt(obj['dates'],M,80,14.1,'G',co);rt(obj['place'],R,80,11.5,'B',muted)
    big(obj['title'],120,23.3)
    txt(obj['question'],M,151,fit(obj['question'],U,13.7),'B',co)
    pack(obj['paragraphs'],M,189,U,406,13.2,21.4,10)
    hr(422,col=co,wt=1.7)
    for j,k in enumerate(obj['edges']):
        e=G[k];t=448+j*51
        txt(k,M,t,10.2,'D',co);txt(str(e['year']),78,t,10.3,'G',ink)
        z=e['subject']+'   /   '+e['action']+'   /   '+e['object']
        txt(z,125,t,fit(z,313,11.6),'B')
        tags(e['sources'],R-len(e['sources'])*39,t,co,9.5,gap=8)
        txt(e['note'],125,t+18,fit(e['note'],400,10.6,'N'),'N',muted)
        if j<2:hr(t+27,col=hair)
    rect(M,582,U,64,soft);txt('史料边界',M+10,607,10.4,'B',sea)
    pack([obj['limit']],105,606,R-118,635,11.4,18,0,'N',sub)
    for j,(h,a) in enumerate([('来源','sources'),('年表','timeline'),('文献','documents')]):
        t=669+22*j;txt(h,M,t,10,'B',muted)
        tags(obj[a],82,t,co if j==0 else b,10.1,None if j==0 else key)
    rt('●  同题    ○  对读',R,712,9.4,'N',muted)
    end()
def inset(i):
    t=530;co=pal[i];hr(t-19,col=co,wt=1.4)
    titles=['拆出部件后，要做三项检查','同一篇工作论文估计的累计增幅','早期 Apache 前 15 位贡献者所占份额','把分叉放回发行日历','同名的两个 Kylin','同一次合并的两条记录','不同单位接受检验的时刻','核对三份不同的模型说明']
    txt(titles[i],M,t+4,13.6,'B',co)
    rows=[
    [('接入','别人能否装进新环境','C01'),('分工','各方能否分别验证','C02'),('分发','能否独立交给第三人','C03')],
    [('提交','240%','R025'),('项目','80%','R025'),('发行','30%','R025')],
    [('新增行','88%','R027'),('缺陷修复','66%','R027')],
    [('3 月','确定底本','R050'),('4 月','首版交付','R051'),('次年 5 月','上游再调整','R052')],
    [('优麒麟','中英合作，首版 2013','R059'),('Apache Kylin','孵化器毕业，2015','R097')],
    [('开发实验室','OSDL','G097'),('自由标准组织','FSG','G098')],
    [('学校','实操考试','C26'),('政务','当地接入','C27'),('资助方','问题处置','C28')],
    [('OLMo','训练工具','R099'),('DeepSeek-R1','衍生版本','R100'),('Latam-GPT','上游底本','R094')]][i]
    w=(U+11)/len(rows)
    for h,(k,v,id) in enumerate(rows):
        x=M+w*h
        if i in (1,2):
            txt(k,x,t+34,10.9,'B',muted);txt(v,x,t+66,19.5,'G',co)
            rect(x,t+77,w-18,4,hair);rect(x,t+77,(w-18)*int(v[:-1])/(250 if i==1 else 100),4,co)
        else:
            txt(k,x,t+39,12.5,'B',co);txt(v,x,t+68,fit(v,w-9,13.1),'B',ink)
        if id[0]!='G':go(id,x,t+17,w-6,63)
    rr=['D006 D008 C04','R025 C08','R027 C09 C11','R050 R051 R052','R096 R097 R098 T126','G097 G098 R095 T096','C25 C26 C27 C28','R099 R100 R101 D144'][i]
    tags(rr.split(),M,644,co,10.8)
    txt('继续查证',M,683,11.2,'B',co)
    pack([F[i]['check']],106,682,R-106,713,11.8,18,0,'N')
for i,f in enumerate(F):
    no=f['page'];co=pal[i];name=f['name']
    begin(no,'专题    /    '+number(i+1),name,co,number(i+1)+'   '+name,True)
    txt(number(i+1),M,152,73,'G',yellow)
    rt(name,R,145,24,'B',cy)
    hr(178,col=cy);big(f['heading'],236,26,white)
    pack([f['intro']],M,284,U,389,14.2,24,0,'N',white)
    rows=[cc for cc in C.values() if cc['thread']==i+1]
    for j,z in enumerate(rows):
        y=430+61*j;txt(z['id'],M,y,11.4,'G',yellow)
        txt(z['title'],86,y,fit(z['title'],U-100,15.5),'B',white)
        txt(f['acts'][j],86,y+21,11,'N',cy)
        rt(str(z['page']),R,y,13,'G',white);hr(y+33,86,R,'#396268')
        link(z['page'],M,y-19,U,49)
    txt('对读',M,691,11.2,'B',yellow);txt(f['compare'],86,691,13.4,'B',cy);rt(str(no+5),R,691,12,'G',cy);link(no+5,M,671,U,35)
    end()
    for z in rows:casepage(z,co,name)
    begin(no+5,name+'    /    比较',f['compare'],co)
    big(f['compare'],95,23)
    tags(f['compare_cases'],M,129,co)
    tags(f['documents'],375,129,b)
    pack(f['essay'],M,176,U,481,13.4,22.6,14)
    inset(i);end()
begin(58,'实证小史    /    01','只数补丁，会漏掉谁',sea,'九次 Koha 发布的署名研究')
big('只数补丁，会漏掉谁？',100,29);caption('Koha 图书馆系统，2018 至 2026 年连续九个 x.05.00 主版本。',134)
txt('40.6%',M,238,71,'G',sea)
pack(['只列在测试名单中的署名，约占两份名单合并去重后记录的五分之二。'],303,185,226,248,13.4,21.5,0,'B')
a=M
for n,col in [(274,b),(368,sea),(439,ochre)]:
    w=U*n/1081;rect(a,279,w-1,44,col);mid(str(n),a+w/2,307,17.5,'G',white);a+=w
for x,v in [(96,'仅补丁'),(244,'两栏都有'),(431,'仅测试')]:mid(v,x,347,11.8,'B')
pack(['每一版里，把补丁作者与测试者的署名分别去重，再把两张名单合在一起。同一个名字在同一版出现两次只算一条，在下一版再出现则另计。九版合计 1,081 条，其中仅测试 439 条。','假如一位馆员帮忙验证了一条借阅规则，发布名单只把他列在测试栏。倘若研究者只从补丁记录认识社区，这位馆员就消失了。这是一个说明统计口径的假设，名单并未逐人标明职业。'],M,402,U,584,13.6,22.5,12)
box('统计单位是一个署名在一个版本中的出现','642 条补丁署名加 807 条测试署名，扣除两栏同时出现的 368 条。角色按该版两张表限定，不能推出跨九年的独立人数、工时或雇佣身份。',604,106);end()
begin(59,'实证小史    /    02','逐版核对署名')
big('九个版本，没有一年可以忽略测试者')
caption('每行按同一比例画出署名记录的条数。点击版本号可查当年发布说明。',123)
for j,(s,co) in enumerate([('仅补丁',b),('同时出现',sea),('仅测试',ochre)]):
    x=M+j*99;rect(x,154,10,10,co);txt(s,x+17,163,10.4,'B')
for x,h in [(414,'合计'),(469,'仅测试'),(530,'占比')]:rt(h,x,163,10.2,'B',muted)
for i,row in enumerate(K):
    t=201+41*i;v=row['version'];txt(v,M,t,10.2,'D',b);external(row['url'],M,t-13,58,20)
    x=105
    for field,col in [('patch_only',b),('both',sea),('test_only',ochre)]:
        w=int(row[field])*1.795;rect(x,t-13,w,17,col);x+=w
    rt(row['union'],414,t,10.6,'G');rt(row['test_only'],469,t,10.6,'G',ochre)
    rt('%.1f%%'%(int(row['test_only'])/int(row['union'])*100),530,t,10.6,'G',ochre)
hr(552,col=sea,wt=1.4);txt('九版合计',M,579,12,'B');rt('1,081',414,579,12,'G');rt('439',469,579,12,'G',ochre);rt('40.6%',530,579,12,'G',ochre)
box('最高占比和最多条数出现在不同年份','24.05.00 版里，仅测试署名占 46.0%。26.05.00 版有 68 条，仅测试署名数最多。当年两表合计也增至 152 条，所以这一比例略低。',609,102);end()
begin(60,'实证小史    /    03','隔年再看同一个名字')
big('次年，又见到多少相同的署名？')
caption('把每年仅列入测试栏的名字，与下一年同系列发行的两张名单相配。',124)
for i,(n,title,desc,w) in enumerate([('371','前八版只列在测试栏','最后一版没有下年观察值，故不放入分母。',1),('131','次年同系列版再见','在次年任一栏找到同样署名，约占 35.3%。',131/371),('27','次年出现在补丁栏','是上一组的子集，约占原始 371 条的 7.3%。',27/371)]):
    t=198+98*i;co=[b,sea,ochre][i]
    txt(n,M,t+9,28,'G',co);txt(title,134,t-3,14.7,'B',ink);txt(desc,134,t+20,11.8,'N',sub)
    rect(M,t+39,U,6,hair);rect(M,t+39,U*w,6,co)
pack(['这张图只描述相同名字在两次抽样中的位置。有人可能很早就写过补丁，有人只参与了中间一次发行。相同姓名也可能属于不同的人。把它读成转岗率或人员流失率都会越过证据。','更有价值的下一步，是找出具体修改的讨论，看看测试时提出的意见有没有进入下一次设计。即使一个名字始终只在测试栏出现，负责判断结果也可以是一种长期专长。'],M,498,U,669,13,21.4,12)
tags(['C11','D127','D088'],M,706,b);end()
begin(61,'实证小史    /    04','复算与误差')
big('把不能确认的身份留在统计之外')
caption('原件来自 Koha-Community/Koha 的发布说明镜像。逐版链接见第 59 页。',124)
for i,(a,v) in enumerate([('固定版本','从同一仓库快照读取九份 Markdown 发布说明。逐份核对 Git 文件标识。只抽每年 .05.00 主版，未覆盖年内其他版本、邮件名单和实际服务工时。'),('确定口径','按英文致谢栏分别抽取贡献补丁和测试补丁的名单。去掉行末次数，统一字符形式、大小写和空格。保留拼写、重音、别名与次序。每张表内同名去重，不猜测两种写法是否为同一人。'),('检验敏感性','暂时剔除只含一个词的署名，结果是 410 / 1,044，约 39.3%。比原值低约 1.4 个百分点（用未四舍五入的数计算）。单词署名同样可能是有效姓名，这项检查只用于观察口径影响。'),('不能推算的事','九份说明还列出 184 行新功能资助致谢。早期与后期的机构分类措辞有变，且同一单位可以反复出现。这里不推算资助机构总数、资助金额，也不按机构所属地归类个人。')]):
    t=171+124*i;txt(number(i+1),M,t,12.6,'G',sea);txt(a,74,t,14.3,'B')
    pack([v],74,t+26,R-74,t+104,12.4,19.7,0)
hr(652,col=sea);txt('复算文件',M,686,11.3,'B',sea)
for j,s in enumerate(['koha.py','koha.csv']):
    x=131+120*j;txt(s,x,686,11.9,'D',b);external(repo+base+s,x,670,100,24)
rt('固定快照  1ace75d7f1',R,686,10,'N',muted);end()
begin(62,'综合讨论    /    01','接手一项工作有多难',sea,'综合讨论')
big('把“能接手”拆成四个可以观察的动作',92,23)
caption('每前进一步都需要新的证据。不同项目可以从其中任意一项开始检验。',126)
for i,(key,q,v,ids) in enumerate(tests):
    t=178+134*i
    dot(M+14,t-4,13.2,pal[i]);mid(str(i+1),M+14,t,11,'G',white)
    txt(key,M+46,t+1,15.2,'B',pal[i]);tags(ids.split(),455,t,pal[i])
    pack([q,v],M+46,t+28,R-M-46,t+108,12.7,19,6)
    if i<3:hr(t+116,M+46,R,hair)
end()
for i,(title,lead,a,future,neg,ids) in enumerate(claims):
    co=pal[i];begin(63+i,'综合讨论    /    0'+str(i+2),title,co)
    big(title,94,24);tags(ids.split(),M,132,co)
    pack([lead],M,192,U,290,16,26,0,'T')
    for j,(head,txt1) in enumerate([('历史记录支持到哪一步',a),('怎样把命题交给经验检验',future)]):
        t=321+145*j;hr(t-21,col=co,wt=1);txt(head,M,t+6,13.8,'B',co)
        pack([txt1],M,t+38,U,t+111,13,21.6,0)
    box('应当收窄判断的情形',neg,603,106,co);end()
begin(65,'综合讨论    /    04','把六条路线放进同一张表')
big('能否形成新的组织能力，证据各不相同',91,23)
caption('每行只给出现有材料能支持的最强判断。未见记录的部分，仍需另查。',123)
for j,(h1,x) in enumerate([('案例',M),('已经观察到',193),('继续追问',361)]):txt(h1,x,169,11.7,'B',sea)
hr(183,col=sea,wt=1.5)
for j,(id,label,a,z) in enumerate([('C03','FreeBSD','换用新的发行底本，把已有修改重新合进来。','哪些旧版本使用者实际完成迁移？'),('C16','Valkey','有独立稳定版，可以对照原版检查兼容。','用户能否以可承受的成本长期改用？'),('C23','Kubernetes','获得服务额度，并形成跨组运维组织。','离开发起方支持，哪些设施仍能运行？'),('C24','openEuler','资产交给基金会，技术委员可经程序增选。','不同机构的技术主张如何进入发行？'),('C30','南非期刊平台','从境外试托管到本地运行，再取得独立认证。','本地团队又帮助哪些后来者接手？'),('C32','Latam-GPT','说明列出底本与区域适配的训练步骤。','第三方能否独立重建关键结果？')]):
    t=210+69*j;tags([id],M,t);txt(label,73,t,fit(label,110,11.8),'B')
    for x,s in [(193,a),(361,z)]:pack([s],x,t,152,t+46,11.7,18.5,0,'N')
    hr(t+43,col=hair)
box('怎样读这张表','独立发行、独立运维和独立决定方向各有自己的证据。把它们压成一个分数，反而会隐藏下一步最需要补的材料。',622,85);end()
begin(66,'综合讨论    /    05','谁在史料里留下名字')
big('谁在史料里留下名字？')
caption('怎样读一部取材于公开记录的全球史。',123)
for i,(s,v) in enumerate([('为什么不能按案例数给地区排名','本书从留下可核对材料的转折处选样。英语档案、长期运作的基金会和公开发布流程的项目更容易被找到。早期美国机房与欧洲研究机构的材料较多，许多地区的非正式分享仍缺本地口述与实物证据。'),('谁在解释动机','企业公告最能证明企业当时怎样说明自己的决定。维护者回忆可以解释为什么接手，实际发行记录才能证明交付。涉及服务效果时，优先查接收机构、使用者和独立评估。海地的评估给出了少数实例，不能外推全部求助。'),('什么样的失败没有被留下','有能力完成分叉的团队会留下新仓库，想过接手又放弃的人往往没有公告。没有它们，就无法估计接手成功率。后续调查应从旧项目的停维清单起步，回访用过却没有加入的单位。'),('哪一段历史最有待补写','地方志、教师手册、服务商培训合同、维护者的交班笔记和使用单位的弃用原因，更接近承接能力怎样形成。下一轮优先找拉美、非洲、南亚和中国的接收方材料，并保留原文、日期和异议。')]):
    t=169+130*i;txt(number(i+1),M,t,12.3,'G',sea);txt(s,76,t,14.4,'B')
    pack([v],76,t+29,R-76,t+108,12.4,19.8,0)
tags(['C12','C26','C27','C30','D022','R102'],M,706);end()
begin(67,'综合讨论    /    06','写给百科的四个跨页',sea)
big('四个可以独立翻读的跨页')
caption('以同一个读者问题连接两个地方，保留当事人作选择时的不确定性。',124)
for i,(s,l,z,v,ids) in enumerate([
('把工作交给陌生人','纸带放进另一段内存','补丁送到另一位维护者','在左页画出装入和重定位，在右页画出提交和审阅。两边标清后来者需要知道的那份说明。','C01 C05 C06'),
('把承诺交给下一位负责人','一张选票怎样生效','云账户怎样移交','并排放置 Debian 的职位表和 Kubernetes 的运维记录。请读者找出哪种权力能靠投票获得。','C10 C23 C24'),
('给另一条路线一个起点','旧名称归谁保管','旧版本能否接着发布','把两套办公软件与 Valkey 的发行记录画成双线，分别标品牌、底本、参与者和首次独立交付。','C22 C16'),
('把技术带到另一个地方','巴西为南非托管期刊','印度与埃塞俄比亚试点','让接收者担任叙述主角，分别标出培训、安装、认证和本地服务网络。留下第三方能否再接手的问题。','C30 C27')]):
    t=174+i*136;co=pal[i]
    txt(s,M,t,15.1,'B',co);tags(ids.split(),397,t,co,10.2)
    txt(l,M,t+33,12.7,'B');txt(z,290,t+33,12.7,'B');line(272,t+14,272,t+38,hair,1)
    pack([v],M,t+65,U,t+103,12.3,19.6,0,'N',sub);hr(t+113,col=hair)
end()
for i in range(11):
    rows=list(RR.values())[10*i:10*i+10]
    title=rows[0]['id']+' — '+rows[-1]['id']
    begin(68+i,'资料索引   /   按案例与比较主题排列',title,sea,'原件与资料索引' if i==0 else '')
    big(title,88,23)
    rt('点题名查原件    /    点右侧编号返回',R,86,10.4,'N',muted)
    for j,z in enumerate(rows):
        t=131+j*59;id=z['id'];txt(id,M,t,10.6,'G',sea)
        txt(z['title'],90,t,fit(z['title'],378,12.1),'B',ink)
        txt(z['locator'],90,t+20,fit(z['locator'],380,10.5,'N'),'N',muted)
        external(z['url'],86,t-16,387,39)
        if z['case']:tags([z['case']],493,t+6,b,10.6)
        else:
            pg=[45,39,39,39,57,57,57,66][int(id[-3:])-95]
            rt(str(pg)+' 页',R,t+5,10.1,'B',b);link(pg,486,t-14,45,34)
        hr(t+33,col=hair)
    if i==10:
        txt('另册数据    /    Koha 每年一份原始发布说明',M,260,15.1,'B',sea)
        para('点击版本或文件标识查看固定快照。文件标识仅列前十位，完整值和原始链接保存在 koha.csv。',M,289,U,11.6,18,'N')
        for j,v in enumerate(K):
            t=351+37*j;txt(v['version'],M,t,11.6,'D',b)
            txt('Koha 发布说明及致谢名单',174,t,11.7,'N')
            rt(v['blob'][:10],R,t,10.4,'D',sea)
            external(v['url'],M,t-16,U,26);hr(t+10,col=hair)
        tags(['C11','R032','R033'],M,702,b)
    end()
begin(79,'评审札记','四处请读者留意的细节',sea,'评审札记')
big('四处请读者留意的细节')
caption('有的日期看似矛盾，有的数字看似相近。先核对每份资料记录的动作。',121)
for i,(title,v,ids) in enumerate([
('FreeBSD 2.0 的十一月与十二月','手册回顾说十一月完成转换、十二月发布。同期公告日期为 1994 年 11 月 22 日，正文已经宣布发行。本册按年记事，联合年表以同期公告标十一月。实际介质到达用户的日期另查。','C03 R008 R009 T047'),
('Apache Kylin 的毕业日与公告日','孵化状态表记 2015 年 11 月 18 日毕业。基金会于 12 月 8 日对外宣布。联合年表用公告日，本文把两者分开，避免把一项决定误记成两次毕业。','G100 R096 R097 T126'),
('欧拉的技术委员增选','报道题名标作 2023 年，网页时间早于同年 12 月，正文未列具体年份。本文保留原题，按报道年索引。核对会议纪要后再给表决日定年。','C24 R072'),
('不同版本的 npm 撤回规则','紧随 left-pad 事件的调整以 24 小时为界。后来的政策页列出 72 小时以及依赖等条件。写 2016 年的现场应查归档公告。版本变化本身也是史料。','C07 R020 R021')]):
    t=167+140*i;txt(title,M,t,14.3,'B',sea)
    pack([v],M,t+28,U,t+86,12.4,19.5,0)
    tags(ids.split(),M,t+107);hr(t+122,col=hair)
end()
begin(80,'版本说明','回到下一批人手中',sea,dark=True)
big('回到下一批人手中',116,29,white)
pack(['借走一段程序，选出一位新的负责人，让一个远方的团队学会自己办刊。这些事的共同之处，要到原先的人退出之后才看得最清楚。','还有人知道为什么这样做，有人能改动它，有人愿意接着教。衡量一项成果留下了多少，除了数一数仓库里的文件，也可以去找一找这样的人。'],M,191,U,387,16.6,29,16,'T',white)
hr(423,col=cy)
txt('全球开源科技简史    /    专题研究 02',M,460,13,'B',cy)
for i,(s,u) in enumerate([('联合年表   ·   180 条记录','timeline/README.md'),('思想史与经典文献谱系   ·   150 份文献','research/ideas/README.md'),('实践史   ·   研究正文、关系记录及复算材料',base+'README.md')]):
    t=511+i*38;txt(s,M,t,12.6,'N',white);rt('查阅',R,t,11,'B',cy);external(repo+u,M,t-18,U,26)
hr(624,col=cy)
txt('X-lab    /    OpenSource-History',M,657,12,'G',yellow)
txt('研究评审稿 1.0     ·     2027 年 1 月 1 日     ·     取材至 2026 年底',M,688,11,'N',white)
txt('开放史料的出处见索引。文中判断与拟议检验供评审讨论。',M,712,10.8,'N',cy)
end()
assert N==80
c.save()
print(dst)
