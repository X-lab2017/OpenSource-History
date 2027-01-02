from pathlib import Path
import os,sys,csv,json,html,re,itertools,collections
from weasyprint import HTML
import fitz
os.chdir(Path(__file__).resolve().parent)
def get(f):return Path(f).read_text()
def rows(f):return list(csv.DictReader(open(f+'.csv')))
def obj(f):return json.loads(get(f+'.json'))
D={a['id']:a for a in rows('literature')};C=obj('cases');T=obj('chronology');P=rows('dialogues');notes=obj('notes');eps=rows('episodes')
R='https://github.com/X-lab2017/OpenSource-History/blob/main/'
def A(t,u):return f'<a href="{html.escape(u,quote=True)}">{html.escape(str(t))}</a>'
def dest(t,n):return A(t,'#p'+str(n))
def doc(k):return A(k,'{}research/ideas/references.md#{}'.format(R,k.lower()))
def time(i):return R+'timeline/chapters/%02d.md#%s'%(T[i-1]['era'],T[i-1]['id'].lower())
def h(t):return '<h3>'+t+'</h3>'
def para(t):return '<p>'+t+'</p>'
def note(t):return '<div class="hint">'+t+'</div>'
def quote(t):return '<blockquote>'+t+'</blockquote>'
def table(head,body,cls=''):
 return '<table class="'+cls+'"><tr>'+''.join('<th>'+s+'</th>' for s in head.split('|'))+'</tr>'+''.join('<tr>'+''.join('<td>'+str(s)+'</td>' for s in r)+'</tr>' for r in body)+'</table>'
def bar(n,m):return f'<div class="bar"><i style="width:{100*n/m}%"></i></div>'
def play(id):
 a=P[id-1];return A(a["episode"]+' 期 · '+a["time"]+' ↗',a['listen'])
pages=[];titles=[];md=['# 全球开源思想史','十大学科的理论演进、经典文献与核心命题 · 研究评审稿 1.0']
def page(t,k,b,c=''):
 n=len(pages)+1;titles.append(t)
 hd='<header><b>'+dest('全球开源思想史　／　X-LAB',3)+'</b><span>'+k+'</span></header>'
 ft='<footer>'+dest('总目  03',3)+dest('交叉索引  04',4)+dest('五年对话  49',49)+dest('研究命题  51',51)+f'<b>{n:02}　/　56</b></footer>'
 pages.append(f'<section class="{c}" id="p{n}">'+hd+'<main>'+('' if n==1 else '<h2>'+t+'</h2>')+b+'</main>'+ft+'</section>')
def parse(t):
 a=t.strip().splitlines();return a[0].split('|'),a[1:]
chap=[parse(x) for x in get('chapters.txt').split('@')[1:]];ess=[parse(x)for x in get('essays.txt').split('@')[1:]]
def essay(i,c=''):
 (t,k),z=ess[i];b='';md.append('## '+t)
 for l in z:
  b+=(h(l[1:]) if l.startswith('#') else quote(l[1:]) if l.startswith('>') else para(l));md.append(('##'+l if l.startswith('#') else l))
 page(t,k,b,c)
def graph():
 s='<svg class="art" viewBox="0 0 640 355">'
 for j in range(10):
  y=36+j*30;s+=f'<path d="M8 {y} C190 {y} 202 {306-j*30} 340 {180+(j-5)*8} S475 {y} 632 {y}" stroke="{["#68cfc0","#f6bf79","#92adb9"][j%3]}" fill="none" stroke-width="1.5"/><circle cx="8" cy="{y}" r="3" fill="#73cbbf"/><circle cx="632" cy="{y}" r="3" fill="#efb267"/>'
 return s+'</svg>'
page('全球开源思想史','RESEARCH　 /　 2027.01','<h4>开放创新研究　　思想史卷</h4><h1 class="hero">全球开源思想史</h1><div style="font-size:25px">十大学科的理论演进、经典文献与核心命题</div>'+graph()+'<h3>一个人的创造，怎样成为更多人的创新能力？</h3><p>联合年表 1949—2026　·　实践史与经典文献　·　五年播客对读</p>'+note('独立研究评审稿　／　2027 年 1 月 2 日　　'+dest('进入目录  →',3)),'dark')
essay(0)
b=note('每章四页。依次阅读思想演进、经典文献、比较与检验、学科书目。点章节进入正文。')
for j,((f,t,*_),z) in enumerate(chap):
 if j in [0,3,7]:b+=h({0:'第一篇　知识怎样越过原来的边界',3:'第二篇　共同劳动怎样组织起来',7:'第三篇　创新能力怎样积累'}[j])
 b+=f'<a class="nav" href="#p{7+4*j}"><b>{j+1:02}</b><strong>{f}</strong><span>{t}</span><i>{7+4*j:02}</i></a>'
b+=h('跨学科研究与评审')+table('起点|研究路径|起点|研究路径',[[dest('04',4),'学科交叉与 2002 年',dest('47',47),'思想传承与中国实践'],[dest('49',49),'播客与九版数据复算',dest('51',51),'两种积累与原创命题'],[dest('53',53),'研究议程与结论',dest('55',55),'回听、索引与证据说明']])
page('十条思想路径，一道共同问题','阅读导航　／　目录',b)
fields=[x[0][0] for x in chap];fields[5]='社会学与人类学';fields[7]='教育与传播'
matrix=[[sum(x in r['fields'] and y in r['fields'] for r in T) for y in fields]for x in fields]
with open('overlap.csv','w')as f:w=csv.writer(f);w.writerow(['学科']+fields);w.writerows([[x]+m for x,m in zip(fields,matrix)])
b=para('联合年表选入 180 条记录，其中 111 条带有两个及以上学科标记。将原有 304 项标记按事件编号配对，可以看出哪些问题值得跨章阅读。')
b+='<table class="matrix"><tr><th>学科</th>'+''.join(f'<th>{i:02}</th>' for i in range(1,11))+'</tr>'
for i,row in enumerate(matrix):
 b+=f'<tr><td>{dest("%02d "%(i+1)+fields[i],7+i*4)}</td>'+''.join(f'<td style="background:rgba(8,103,97,{0.87 if i==j else v*.061});color:{"white" if i==j else "#0b3541"}">{v or "·"}</td>' for j,v in enumerate(row))+'</tr>'
b+='</table>'+note('对角线为本学科涉及的记录总数。其余为同时带有两个标签的记录数，圆点表示零。三标签记录会进入三组配对。')+h('第一章为什么要连到第八章')+para('计算机科学与教育传播共现九次。1951 年的程序设计书、文学化编程、非洲语言研究都处在这个交点。教别人理解一项成果，本身能改变成果可以怎样被使用。')+h('第三章为什么要连到第十章')+para('法学与科技社会研究共现十次。从自由软件定义到开放模型争议，“有何权利”一直伴随着“拥有怎样的条件才用得上”。这张表反映编者的选材与标注，不能据此推断全球学术研究的分布。')
page('一百一十一条记录跨越学科','全景　／　联合年表复算',b)
b=para('把时间停在 2002 年。Linux 已进入企业，Mozilla 正被翻译，本克勒在追问同行怎样组织生产。七条记录在时间上相遇，给出了七个可以分别追查的思想问题。')
b+=table('编号|现场与文本|值得继续追问的事',[[A('T0'+str(i),time(i)),t,q] for i,(t,q) in enumerate([('红帽企业服务器版','软件可以复制，为什么仍会有长期合同？'),('秘鲁公共软件争论','几十年后的读者能否取回公共档案？'),('勒纳与梯若尔','谁能看懂一份公开工作所传递的能力信号？'),('Apache 与 Mozilla','按新增代码和按修复计数，核心团队一样吗？'),('南非六种语言的翻译','新读者何时也能改变软件？'),('本克勒《科斯的企鹅》','谁来发现适合自己的任务，谁来整合结果？'),('知识共享许可工具','能转载一种作品，是否也能改编它？')],72)])
b+=h('让同一个浏览器连接两个学科')+para('莫库斯等人从 Mozilla 研究分工。南非团队也在同一年给 Mozilla 浏览器和邮件程序制作不同语言的版本。把两份材料放在一起，读者会发现，改变软件命运的一项翻译劳动，可能根本没有进入一项统计程序修改的研究。')+quote('同年可以并读，传承需要证据。1998 年的代码发布分别与研究、翻译有关。这里没有把两项活动写成彼此促成。')+note('联合年表第 25—27、53 页。T073 议员回信英译在旧年表中仅据摘录定位。勒纳与梯若尔的工作论文早于期刊发表。')
page('2002 年，谁在重新解释开源','历史横截面　／　T072—T078',b)
essay(1)
def per(x):return list(map(int,x.split()))
def cite(c):
 r=D[c];return '<div class="ref"><div class="meta"><em>'+c+'　'+r['year']+'</em><span>'+r['evidence']+'</span></div><b>'+A(r['title']+' ↗',r['url'])+'</b><small>'+html.escape(r['author'])+'</small>'+para(notes[int(c[1:])-1])+'</div>'
short={int(n):v for n,v in (x.split('=') for x in '2=程序设计教材 9=可选的部件 127=软件包撤下 148=物料清单标准 16=人月神话 53=集市比喻 75=两项目实证 173=熟手试验 54=发行准则 57=开源定义 162=许可变化 163=另组团队 72=企业服务 74=职业声誉 77=同行生产 169=出资调查 59=章程表决 100=正式权威 149=欧拉捐赠 155=基金会治理 71=协同写作 99=知识公地 129=维护劳动 137=直接赞助 73=公共档案 97=南非政策 147=国家规划 154=维护试点 76=母语翻译 91=学校系统 92=教师手册 145=语言研究 44=工程需求 79=私人收益 80=企业边界 108=开放指令集 150=开放科学 166=开放定义 167=公开批评 175=区域模型'.split())}
cross=[]
for j,((f,t,k,dd,cc,tt,pp),z) in enumerate(chap,1):
 r=f'{j:02}　{f}　／　';sub,sub2=z[4].split('|');nu=D[f'N{j:02}'];ds=['D%03d'%x for x in per(dd)]
 cs=['C%02d'%i for i in per(cc)];ts=[T[i-1] for i in per(tt)]
 md+=['## %02d　%s　%s'%(j,f,t)]
 b='<div class="meta">'+''.join('<a href="'+time(i)+'"><b>'+str(u['year'])+'</b>'+u['id']+' · '+u['title'][:7]+'…</a>' for i,u in zip(per(tt),ts))+'</div>'
 for w in z[:3]:
  topic,p=w.split('|');b+=h(topic)+para(p);md+=['### '+topic,p]
 b+=quote(z[3]);md+=['> '+z[3]]
 page(t,r+'思想演进',b,'hist')
 b=''.join(cite(x) for x in ds)+h('增补对读　／　'+sub2)+note(A('N%02d　'%j+nu['author']+' · '+nu['year']+'　'+nu['title']+' ↗',nu['url']))+para(z[5])
 page(sub,r+'经典文献与争论',b,'read')
 b=h('从实践史追查')+para(z[6])+h('五年谈话中留下的问题')+para(z[7])+'<div class="pod">'+''.join(play(i) for i in per(pp))+'</div>'+quote(z[8])+h('怎样比较')+para(z[9])+h('什么证据会改变判断')+para(z[10])
 b+='<div class="links">'+'　'.join(A(c+' '+C[c],R+'research/practice/cases.md#'+c.lower()) for c in cs)+'</div>'
 page('命题 %02d　'%j+sub2,r+'实践对读与待检验主张',b,'test')
 md+=['### '+sub,z[5],z[6],z[7],'### 可检验的主张',z[8],z[9],z[10],' · '.join(ds+cs+[u['id']for u in ts])+f' · N{j:02} · 回听索引 '+pp]
 cross.append([j,f,t,dd,cc,tt,pp,z[8],z[9],z[10]])
 b=note('按原专题编号编排。题名链接指向文本、出版信息或馆藏。点编号查看原学科札记和关联年表。')
 for i in range(15*(int(k)-1)+1,15*int(k)+1):
  u=D[f'D{i:03}'];b+='<div class="refs"><b>'+doc(u['id'])+'</b><div>'+A(u['title'],u['url'])+'<small>'+html.escape(u['year']+'　'+u['author']+'　／　'+u['evidence'])+'</small></div></div>'
 page('文献与原件　／　'+f,r+'十五份延伸阅读',b,'bib')
with open('crosswalk.csv','w')as f:w=csv.writer(f);w.writerow('章 学科 标题 D C T 播客位置 命题 检验 反证'.split());w.writerows(cross)
essay(2);essay(3)
a=[]
for y in range(2022,2028):
 e=[x for x in eps if x['date'].startswith(str(y))];n=sum(int(x['hits']) for x in e)
 a.append([str(y) if y<2027 else '2027 首期',len(e),sum('开源' in x['title']for x in e),sum(int(x['hits'])>0 for x in e),n,bar(n,700)])
b=para('假如只找标题里写了“开源”的节目，五年间会找到八期。把索引中的命中段相加，这八期共有 313 段。全部 2,948 个命中段中，另有 2,635 段散落在别的标题下面，约占 89.4%。')
b+=table('年份|期数|标题命中|转写命中期数|命中段|段数分布　　',a)+note('按既有索引口径，260 期中 234 期有命中。2027 年仅计 1 月 2 日一期。每年转写长度与断句不同，数量不代表重视程度。')
b+=h('一条穿过三年的问题线')+para('2023 年第 95 期做出预判时，大家要求保存可供来年验证的数据。2024 年第 145 期重看，节目参与者承认活动多了，却对实际成效保留意见。2026 年再谈，研究对象从活动移到用助手交付的学生身上。')+para('如果每年都只统计活动数量，这段思想变化就会消失。保留原来的问题才能检验当初的预测，另加一列新的结果才能记录后来学到的东西。旧尺子和新尺子值得同时保留。')+quote('播客的研究价值，在于保留人们改变判断的经过。一次回顾可以提出更好的问题，成效仍要靠独立的追踪研究。')
page('标题之外，开源怎样进入日常讨论','五年播客　／　索引复算',b)
K=rows('koha')
b=para('以 Koha 图书馆系统连续九个五月主版本作一项测量练习。将每版补丁与测试两栏的署名分别去重。我们在既有复算上再问，只在测试栏出现的人，第二年回来时一定是在写补丁吗？')
b+=table('版本|仅测试|两栏并集|次年再见|次年列补丁|仅测试占比　　',[[A(x['release'],x['source']),x['testing_only'],x['union'],x['again'] or '—',x['patch_next'] or '—',bar(int(x['testing_only'])/int(x['union']),.5)]for x in K],'tight')+note('条形满幅为 50%。后两项从当年仅测试署名出发，核对次年同系列版本。2026 年尚无次年结果。')
b+=h('把“再出现”与“写补丁”分开')+para('前八版共 371 条仅测试的署名记录，次年再见 131 条，其中 27 条列入补丁栏。其余 104 条仍只在测试栏，占再见记录的 79.4%。如果把写补丁当作唯一成长路径，持续测试者又会消失一次。')
b+=para('分成前后两段，2018—2021 年为 50 / 63，2022—2025 年为 54 / 68，分别约 79.4%、79.4%。分段结果相近，仍不能推出个人的职业轨迹。一个人可多次进入表中，也可能在此前年份就写过补丁。')+note('来源　实践史第 58—61 页，点击版本查固定发布说明。此次按原汇总表重算，未重新匹配个人身份。')
page('回来的测试者，怎样才算成长','实践史复算　／　2018—2026',b)
essay(4);essay(5);essay(6);essay(7,'dark')
b=note('按研究路线排列。左侧为索引序号，期号后为节目内时分秒。点击跳转至节目。以下均为编者概括。')
b+='<div class="epgrid">'+''.join('<a href="'+x['listen']+'"><b>'+f'{i:02}'+'　'+x['episode']+' 期 '+x['time']+'</b><br>'+x['topic']+'</a>' for i,x in enumerate(P,1))+'</div>'
page('三十六个可以回听的时刻','播客档案　／　后互联网时代的乱弹',b,'audio')
b=h('原有研究材料')+table('代号|资料与核查方法',[[A(k,R+u),s]for k,u,s in [('T','timeline/README.md','联合年表 180 条记录。按事件、年份与当年文件追查。'),('C','research/practice/cases.md','实践史 32 个案例。查接续、采用与组织变化。'),('D','research/ideas/references.md','思想史 150 份文献与原件。具体版本见原著录。'),('L','research/ideas/lineage.md','18 组文献关系。区分术语、引用、实证和批评。'),('H','research/ideas/hypotheses.md','原有研究命题。与本册第 51—53 页对照。')]])
b+=note('编写组内部对读　《开源创新的基本原理与跨学科思想体系》第 30—35 页，《开源究竟改变了什么》160 页修订本第 9—10、119、132 页。前一份原理研究采用七类视角，本册将理论问题重新分配到十个学科。')
b+=h('新增与补充对读')+''.join('<div class="pair"><b>'+a['id']+'</b>'+A(a['author']+' · '+a['year'],a['url'])+'<span>'+a['evidence']+'</span></div>'for a in list(D.values())[150:])+note('N 为相对原 D 目录补入的材料，部分已在姊妹稿使用。研究采用目的性选材，英语出版物和可公开检索的组织记录偏多。编写使用人工智能辅助检索、整理和分析，供学术评审。')
page('资料入口与版本说明','参考资料　／　2027 年 1 月 2 日',b)
assert len(pages)==56
Path('study.md').write_text('\n\n'.join(md)+'\n')
def render(extra):
 return HTML(string='<!DOCTYPE html><html lang="zh-CN"><meta charset="utf-8"><style>'+get('style.css')+extra+'</style><body>'+''.join(pages)+'</body></html>').render()
def check(output):
 assert len(output.pages)==56,len(output.pages)
 tall=[]
 for i,p in enumerate(output.pages,1):
  m=next(b for b in p._page_box.descendants() if b.element_tag=='main')
  y=max(x.position_y+x.margin_height() for x in m.children)
  if y>1018 or y<720:tall.append((i,round(y)))
 return tall
extra=''
for loop in range(1):
 output=render(extra);tall=check(output);print(tall,flush=True)
 if not any(y>1018 for i,y in tall):break
 for i,y in tall:
  if y>1018:
   size=min(.98,875/(y-120))
   extra+=f'#p{i} main{{transform-origin:top left;transform:scale({size});width:{100/size}%}}'
   extra+=f'#p{i} main{{margin-bottom:0}}'
 if loop==0:break
if extra:
 output=render(extra);print('after',check(output),flush=True)
output.write_pdf('print.tmp.pdf')
d=fitz.open('print.tmp.pdf');assert len(d)==56
d.set_toc([[2 if 7<=i<=46 and (i-7)%4 else 1,'%02d  '%i+t,i] for i,t in enumerate(titles,1)])
d.set_metadata({'title':'全球开源思想史：十大学科的理论演进、经典文献与核心命题','subject':'思想史独立研究评审稿 1.0'})
d.save('review.pdf',garbage=4,deflate=True);Path('print.tmp.pdf').unlink()
