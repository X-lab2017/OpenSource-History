"""Apply the editorial layer before typesetting. All coordinates use the original page."""
import csv,os,json,re,functools
from pathlib import Path
from fontTools.ttLib import TTFont
R=Path('revision')
ink='102b36';green='076b60';light='98e0d4';paper='fff9e9';gold='ffce65';red='a44029'
@functools.lru_cache(None)
def metric(face):
    family='Serif' if face in ('song','title') else 'Sans'
    wt='Bold' if face in ('bold','title') else 'Regular'
    tt=TTFont(Path(os.environ.get('BOOK_FONTS','/usr/share/fonts'))/f'opentype/noto/Noto{family}CJK-{wt}.ttc',fontNumber=2,lazy=True)
    m=tt['hmtx'].metrics
    return {chr(k):m[v][0]/tt['head'].unitsPerEm for k,v in tt.getBestCmap().items()}
def width(s,f='song'):
    a=metric(f)
    return sum(a.get(c,1) for c in s)
def wrap(t,w,f,first=0):
    lines=[];a=''
    for tok in re.findall(r'[a-zA-Z0-9]+(?:[.\-][a-zA-Z0-9]+)*|.',t):
        if a and width(a+tok,f)>w-(first if not lines else 0):
            if tok[0] in '，。；、！？”’》）％：…？,.%':
                lines.append(a+tok);a='';continue
            if a[-1] in '《（“‘':lines.append(a[:-1]);a=a[-1]
            else:lines.append(a.rstrip());a=''
        a+=tok.lstrip() if not a else tok
    if a:lines.append(a)
    return lines
def apply(text,styles,links,toc):
    def put(n,x,y,t,z=12,f='song',c=ink,w=480):
        z1=round(min(z,w/width(t,f)),3)
        if z1<z*.89: print('FIT',n,t[:12],z,z1)
        st=[f,z1,c]
        if st not in styles:styles.append(st)
        text[n].append((x,y,styles.index(st),'',t))
    def cut(n,y,b):
        text[n][:]=[l for l in text[n] if not y<=l[1]<b]
    def block(n,y,s,count=3,lead=21.8,z=13.4,w=480,x=39,f='song',c=ink,indent=2,even=False):
        while True:
            ls=wrap(s,w/z,f,indent)
            if len(ls)<=count:break
            z-=.15
            assert z>10,(n,s)
        if even and len(ls)==2:
            ix=min([u for u in range(2,len(s)-1) if s[u] not in '，。；、！？”’》）％：' and s[u-1] not in '《（“' and not (s[u].isascii() and s[u-1].isascii())],key=lambda u:abs(width(s[:u],f)-width(s[u:],f))+(0 if s[u-1] in '，。？！' else 8))
            if max(width(s[:ix],f),width(s[ix:],f))<w/z:ls=[s[:ix],s[ix:]]
        for j,l in enumerate(ls):
            a=z*indent if j==0 else 0
            put(n,x+a,y+j*lead,l,z,f,c,w-a)
    def replace(n,find,s,w=480):
        i=next(i for i,r in enumerate(text[n]) if find in r[4])
        x,y,k,d,t=text[n].pop(i);f,z,c=styles[k];put(n,x,y,s,z,f,c,w)
    def prose(n,start,stop,s,ct,dy=22,z=13.45):
        cut(n,start-3,stop);block(n,start,s,ct,dy,z,c='1c2b3f' if n>=144 else ink)
    ts=list(csv.reader(open('topics.csv')))[1:]
    entries=[s.strip().split('|') for s in (R/'entries.txt').read_text().splitlines()]
    assert len(entries)==len(ts)==120
    for (tid,word,title,a,ref),(tag,example,end1,end2) in zip(ts,entries):
        n=int(a);l=text[n];r=text[n+1];assert l[8][-1]=='实例'
        color=styles[l[9][2]][2];replace(n,'实例',tag,38)
        cut(n,187,214) # includes the old example label
        put(n,55.5,190.0,tag,11.7,'bold',styles[l[5][2]][2],37)
        block(n,190.1,example,2,20.2,12.9,402,99.75,'song',color,0,True)
        col=next(styles[k][2] for x,y,k,d,t in r if 620<y<640 and styles[k][0]=='title')
        cut(n+1,618,675)
        for j,t in enumerate([end1,end2]):put(n+1,52,632.5+24*j,t,14.85,'title',col,462)
        links.append([n+1,351,8,529,38,int(ref)])
    def side(n,head,s,voice=False):
        g=next(y for x,y,k,d,t in text[n] if 510<y<600 and styles[k][0]=='bold')
        cut(n,g-1,616)
        y=max(g,543)
        c=styles[text[n][0][2]][2]
        tone=styles[next(k for x0,y0,k,d,t in text[n] if 626<y0<638)][2]
        if voice:head='节目对读　／　'+head
        put(n,39,y,head,12.25,'bold',tone,475)
        block(n,y+20,s,3 if y<550 else 2,17.5,11.75,480,39,'sans','294554',0)
        return y
    voices=list(csv.reader(open(R/'listen.csv')))[1:]
    for l,v in zip((R/'voices.txt').read_text().splitlines(),voices):
        tid,ep,t,head,body=l.split('|');_,_,_,a,ref=ts[int(tid)-1];n=int(a)+1
        assert tid==v[0] and t==v[4]
        y=side(n,head,body,True)
        k='番外01' if ep=='X01' else '第'+ep+'期'
        put(n,411,y,k+'  ·  '+t,10.4,'bold','526670',108)
        links.append([n,39,y-13,521,y+4,v[5]])
        rn=int(ref)
        ry=731 if tid=='071' else 751
        label=f'节目对读　{tid}　《后互联网时代的乱弹》{k}〈{v[2]}〉　{t}'
        put(rn,39,ry,label,10.3,'sans',green)
        links.append([rn,39,ry-11,518,ry+3,v[5]])
    for ln in (R/'captions.txt').read_text().splitlines():
        tid,cap=ln.split('|')
        rn=int(ts[int(tid)-1][3])+1
        lines=[t for x,y,k,d,t in text[rn] if 280<y<290]
        assert len(lines)==1,(rn,lines)
        replace(rn,lines[0],cap)
    replace(19,'供同行阅读','供同行阅读和修改的程序文本。再请读者想想，除了报告计算结果有误，',428)
    replace(19,'“释义”和','谢尔的同事为什么还能把改法一起寄过去？这种读法，就这样',428)
    replace(22,'点阵字原理示意','此处画十二行，横画下移三格。第189页改用十行的小字，试试挪两格。')
    replace(23,'每个词条占','每条占一跨页。节目对读标出《后互联网时代的乱弹》的期号和回听时间。',448)
    replace(319,'第二部第','五种地区字形取自 Noto Sans CJK 2.004 常规体。点阵练习另见本书第188—189页。')
    replace(195,'示例假定','依GNU AGPL第三版第13节，本例中的邻居通过网络使用店主改过的程序。')
    replace(259,'上图以调光','调光为原理示意。版本沿革据陈海波回顾，设备能否互通仍须分别测试。')
    replace(276,'老人没说过','一段话里冒出一个生疏的名字，怎样核对当时说的是谁？',414)
    replace(276,'一座博物馆','把原来的数值留下，另添一小批数值，显卡的负担会怎样变？',414)
    for n,old,new in [(282,'一份口述史','一段录音，该从哪一秒听起？'),(286,'昨天还能写','显卡装得下模型，为何教不动它？')]:
        replace(n,old,new);replace(276,old,new,418)
    prose(28,313,397,'假如有人把五十份一模一样的素数表叠在你面前，请你查一查1009是不是素数。你翻过第一张，便可以把其余四十九张搁在一旁了。每份表都只算到一千以内，最后一个素数是997。',3,21,12.85)
    prose(28,391,470,'1949年5月10日，剑桥大学数学实验室印了这批表。一个大于一的整数，如果只能被一和它自己整除，就叫素数。表上没印到1009，是因为那台机器还算不到这么远吗？',3,21,12.85)
    prose(28,475,560,'日志里有个出人意料的答案。7日，算素数的程序出了错。改正后，机器在9日用四十分钟算到了4759。10日换个算法，一小时算到5711。后来把范围缩到一千以内，工作人员想试的是另一件东西，打字机上那套复制设备。',4,20.8,12.8)
    prose(210,315,412,'审一份还没有写完的程序，有什么好处？把一段日历程序交给同行，日历已经能按月翻页，也会在节日前一天提醒人。作者还在想，提醒的小窗该放在哪里。同事的目光却落在了另一个地方。',4)
    prose(210,419,494,'先试十月一日。日历把提醒放在九月三十日，月份换对了。再试一月一日。屏幕上果然出现了十二月三十一日。还漏了什么？',3)
    prose(258,315,385,'先把两件家用电器画在纸上。一盏灯，配一块装在墙上的面板。手指沿着面板上的刻度滑下一小段，屋里的灯就暗了一点。这两个动作之间，发生了什么？',3)
    prose(282,315,389,'2025年8月，《后互联网时代的乱弹》第175期播到46分06秒，话题转到Redis。十几秒后，存档字幕写出了一个英文名字，Walker。照着这几个字母去找，能找到他们正在说的项目吗？',3)
    prose(282,395,470,'先把这几秒钟圈起来。要替长篇谈话找一件转写工具，我们可以打开Hugging Face的模型库，选语音识别，再选语言。可下载次数再多，也回答不了一个小问题，中文里突然夹进一个英文项目名，它听得怎样？',3)
    replace(283,'转写稿里多出','哪几秒值得回去听？')
    prose(283,459,546,'听到46分19秒前后，有个名字一晃而过。结合前面说的 Redis 分叉，去查2024年4月16日的发布公告，题头写的是 Valkey。公告能核定项目的拼写。要知道说话的人怎样念这个名字，仍得听录音。',4,21.5)
    prose(286,314,407,'给一段话续写几行，模型要把已经学到的数值取出来用。要让它从新的例子里学习，事情就不同了。做完一道题，机器还得往回走，查一查每一步对答错这道题有多大影响。刚才能写出一段话的显卡，到了这里，也许就装不下了。',4)
    prose(286,414,487,'显卡上有一块让计算部件能很快取用的存储空间，叫作显存。接着训练时，除了模型原有的数值，还要为调整它们存下许多中间结果。能不能把要调整的部分缩小一些？',3)
    prose(286,492,561,'2021年，研究者提出了LoRA。让大批原有的数值保持不动，另添一小批可以调的数值。换一项任务，仍旧可以从同一个模型起步，替新任务另练一小份。',3)
    prose(287,374,450,'团队还比较了不同教法。在一项对话测试中，用约九千条示例练出的模型，胜过了用另一批约四十五万条示例练出的模型。两批材料的内容不同，只比数目，分不清究竟是哪一个因素起了作用。',4,20.4)
    side(287,'展品换了展厅呢','拿一摞旧展签教模型，能让它学一学讲解员的笔调。至于瓷瓶今天放在哪间展厅，写之前查查最新目录就好。搬一次展柜，用不着再练一次模型。')
    prose(288,395,470,'一家公司把同一份材料送到网站上，请模型先后写了两次说明。写法变了。是网站悄悄换过模型，还是同一套模型本来就可能写出两个答案？',3)
    prose(288,476,548,'如果能把权重取回来，试验就多了一种做法。把输入、运行程序和抽取答案的条件尽量固定，分别装上新旧两份权重，多试几次，看看哪些差别总会出现。',3)
    prose(302,314,385,'2022年，《后互联网时代的乱弹》第18期讨论 Copilot，问机器写的代码归谁。还有个问题也不好答。它替人省了多少工夫？同一个人把同一道题做两回，第二回已经知道答案了。',3)
    replace(365,'一张卡和','对读　／　模型卡上没有写的一句话')
    cut(365,601,669);block(365,607,'《后互联网时代的乱弹》第175期，46分06秒附近。把存档字幕第969条中的 Walker 同 Valkey 首个稳定版公告对读。公告能核拼写，原声能核说法。模型卡列出常见偏差，不能由此认定节目采用了哪套工具。',3,20,12.3,449,52,'song',ink,0)
    applyfig(text,links,put,cut,block,replace,prose)
    for n in text:text[n].sort(key=lambda r:r[1])

SHAPES={}
def applyfig(text,links,put,cut,block,replace,prose):
    def rect(n,x,y,w,h,col):
        SHAPES.setdefault(n,[]).append(((x,y,x+w,y+h),col))
    def tag(n,x,y,t,z=12,c=paper,w=480,f='bold'):
        put(n,x,y,t,z,f,c,w)
    def start(n,title,foot):
        cut(n,38,303);rect(n,0,0,558,306,ink)
        tag(n,39,68,title,19.3)
        tag(n,39,285,foot,11.1,'e1efeb',481,'sans')
    start(29,'五十份数表，为什么都停在997？','横条按计算范围的上限绘制。最后一次为试复制设备，表内最大的素数是997。')
    for j,(day,lab,amount,v) in enumerate([('5 月 9 日','改正程序，下午再算四十分钟',4759,'4759'),('5 月 10 日','换用另一种算法，算了一小时',5711,'5711'),('同一天','为试复制设备，另算一张短表',1000,'1000 以内')]):
        y=104+52*j;tag(29,39,y,day,12,light);tag(29,141,y,lab,11.6)
        rect(29,141,y+10,316,10,'284855');r=316*amount/5711
        rect(29,141,y+10,r,10,gold if j==2 else light);tag(29,150+r,y+21,v,12,gold)
    start(253,'一笔赞助，能替谁付到哪一年？','据2019年勒梅尔访谈。线段表示订阅须逐年安排，长度不表示金额。')
    rect(253,58,153,439,2,'67948f')
    for j,(t,u,v) in enumerate([('2018','已有公司付费','测试服务'),('2019','维护者提出需求','一年数千美元'),('下一年','订阅还要续','费用由谁承担？')]):
        x=47+j*162;tag(253,x,131,t,18,light if j!=2 else gold);rect(253,x+4,148,12,12,light if j!=2 else gold)
        tag(253,x,191,u,13);tag(253,x,214,v,11.8,light)
    tag(253,47,251,'每次提交改动，都要在数据库上跑数千项测试。',12.3,gold)
    start(283,'同一个名字，三份材料各能证明什么？','节目给出检索线索。Walker 见存档字幕第969条。项目名据发布公告，转写工具不详。')
    for j,(t,u,v) in enumerate([('转写文本','第175期    00:46:06','定位话题，圈出疑字'),('节目原声','回到说话的那一刻','核听发音、停顿和语境'),('项目公告','Valkey  7.2.5','核项目拼写和发布版本')]):
        y=109+54*j;rect(283,40,y-15,5,27,gold if j==2 else light)
        tag(283,57,y+3,t,13,light);tag(283,147,y+3,u,13,paper,166);tag(283,323,y+3,v,12,paper,193)
    tag(283,40,254,'一处拼写可以查正。一句听不清的话，仍然要留待查证。',12,gold)
    start(285,'十六个模型，怎样留下两千多份存档？','据Pythia论文。每一格代表一个模型，同一组按相同顺序读材料。')
    for j,t in enumerate(['原始材料','去重材料']):
        y=110+j*44;tag(285,40,y+8,t,12)
        for l in range(8):
            x=125+l*28;rect(285,x,y-10,23,24,light if j==0 else gold);tag(285,x+8,y+7,str(l+1),11,ink)
    tag(285,375,117,'每个模型',12,light);tag(285,375,154,'154 份',24)
    tag(285,39,203,'起点及每隔一千步  144 份     ＋     训练之初另存  10 份',12)
    tag(285,39,248,'16  ×  154   ＝   2,464 份',20,gold)
    start(303,'觉得省了两成，计时结果呢？','据METR 2025年7月报告。前两行来自开发者，末行是考虑任务难度差异后的估计。')
    tag(303,38,100,'16名开发者，246项任务',11,light)
    for x,t in [(222,'用时减少'),(340,'0'),(443,'用时增加')]:tag(303,x,100,t,10.6,light)
    for j,(t,v) in enumerate([('开工前预计',-24),('收工后估计',-20),('试验估计',19)]):
        y=132+j*40;tag(303,39,y+5,t,13)
        rect(303,343+min(v,0)*5.45,y-8,abs(v)*5.45,16,light if v<0 else gold)
        tag(303,343+v*5.45+(-47 if v<0 else 9),y+5,('%+d'%v).replace('-','−')+'%',13,light if v<0 else gold)
    rect(303,342.5,111,1,120,'ffffff')
    tag(303,39,255,'参照组不用助手。这里计的是开发者完成任务的时间。',11.7,gold)
    cut(311,0,750);rect(311,0,0,558,746,'ffffff')
    tag(311,39,37,'第八篇　／　篇末回望',11.7,'49448e')
    tag(311,397,37,'目录实算　／　2026 年',10.7,'49448e',122)
    tag(311,39,96,'只搜标题，漏掉了十九期',25,ink,480,'title')
    block(311,136,'花期表里，同一年有两个日期。换一份资料试试，连表都不换，只换一列来查，答案能差多少？',2,22,13.5)
    block(311,196,'翻开《后互联网时代的乱弹》2026年的节目目录，连同特别篇共五十一条。只找题名里有“开源”两字的节目，找到第201期。再翻每一段的小标题，竟能找到二十期。',3,22,13.5)
    rows=list(csv.reader(open(R/'catalogue.csv')))[1:]
    assert len(rows)==51 and sum(int(r[2]) for r in rows)==1 and sum(int(r[3]) for r in rows)==20
    for j,(no,title,a,b) in enumerate(rows):
        x=39+54*(j%9);y=271+j//9*31
        rect(311,x,y,47,25,red if int(a) else green if int(b) else 'edf1f3')
        tag(311,x+11,y+17,no,11.8,paper if int(b) else '3c5563')
        links.append([311,x,y,x+47,y+25,'https://www.x-lab.info/Tech-Human-Future/listen.html?ep='+no+'&t=0'])
    for x,c,t in [(39,red,'两处都有　1'),(184,green,'只在章节里　19'),(355,'edf1f3','两处都没有　31')]:
        rect(311,x,475,12,12,c);tag(311,x+18,486,t,10.8,ink)
    tag(311,39,517,'每格为一期，按播出日排列。章节里出现几次都只算一期。格内是节目编号。',11,'536571',480,'sans')
    block(311,558,'第231期叫《Anthropic 求监管》。只读题名，谁会想到里面有一节叫“开源捐助”？目录把起点标在1小时15分12秒。拨到1小时18分28秒，可以听到关于捐助的一道难题。',3,22,13.3)
    block(311,642,'第198期在图里是浅灰色。把录音拨到1小时38分15秒，却能听到关于开源鸿蒙的讨论。只查两列，终究还会漏。要是让你替下一班同学编这份目录，你会再添哪一列？',4,22,13.3)
    links.extend([[311,39,539,518,605,'https://www.x-lab.info/Tech-Human-Future/listen.html?ep=231&t=4708'],[311,39,624,518,712,'https://www.x-lab.info/Tech-Human-Future/listen.html?ep=198&t=5895']])
    replace(310,'下一班学生会','一版。要是连版本都没换，怎么还会查出两个答案？')
    replace(353,'复制以后','对读　／　两条路上的三个日期')
    cut(353,601,670)
    for j,txt in enumerate(['2024年3月20日　Redis 宣布从 7.4 版起改用两种许可，供使用者择一。','2024年4月16日　Valkey 发布首个稳定版 7.2.5。两条路已有各自的版本号。','2025年5月1日　Redis 宣布第 8 版增加 AGPLv3 选项。查旧版仍要看当年的许可。']):
        put(353,52,607+20*j,txt,11.8,'song',ink,449)
    for j,url in enumerate(['https://redis.io/blog/redis-adopts-dual-source-available-licensing/','https://valkey.io/blog/valkey-7-2-5-out/','https://redis.io/blog/agplv3/']):
        links.append([353,52,594+j*20,504,613+j*20,url])
    links.append([365,52,591,505,656,'https://valkey.io/blog/valkey-7-2-5-out/'])
def paint(page,n):
    for r,c in SHAPES.get(n,[]):
        page.draw_rect(r,color=None,fill=tuple(k/255 for k in bytes.fromhex(c)))
