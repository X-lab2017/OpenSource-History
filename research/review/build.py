import csv,sys,json,fitz,html
from collections import Counter
from pathlib import Path
from weasyprint import HTML
def read(f):return Path(f+'.txt').read_text().strip().splitlines()
def csvread(f):return list(csv.DictReader(open(f)))
old=csvread('../plan/crosswalk.csv')
d=json.loads(Path('../../timeline/timeline.json').read_text())
T={i+1:x for i,x in enumerate(d['items'])}
R=[s.split('|') for s in read('sources')]
B=[s.split('|') for s in read('periods')]
facts={int(i):(int(y),r,t) for i,y,r,t in [a.split('|') for a in read('evidence')]}
U='https://github.com/X-lab2017/OpenSource-History/blob/main/'
def src(z):
 i=int(z[1:] or '0')
 if z[0]=='T':return U+f'timeline/chapters/{T[i]["era"]:02}.md#t{i:03}'
 if z[0]=='R':return R[i-1][2]
 if z[0]=='C':return U+'research/practice/cases.md#'+z.lower()
 if z=='K':return U+'research/review/replication.py'
 return '#'+A[i]['id']
def link(u,t):return f'<a href="{html.escape(u)}">{t}</a>'
def lref(z):return link(src(z),A[int(z[1:])]['id'] if z.startswith('E') else z)
def refs(rr):return '　'.join(lref(z) for z in rr)
L={'人':'更多的人','起':'更高的起点','可':'更多的可能'}
A={};extra={4:[7],20:[23],22:[27],49:[94],51:[136],59:[68,69],81:[117],89:[134],91:[89,116],101:[151],117:[137],97:[179]}
changes={7:[8],8:[9],18:[],21:[],44:[],53:[],66:[],69:[],78:[106],87:[126,123],92:[],94:[],103:[],108:[156,171,178]}
for s,r in zip(read('verdicts'),old,strict=True):
 a,v,*rest=s.split('|');i,l,j,why=a.split(' ',3);i=int(i);e=r['词条'];assert e==f'E{i:03}'
 ts=changes.get(i,[int(t[1:]) for t in r['年表'].split()])+extra.get(i,[])
 y,rr,fact=facts[i] if i in facts else (T[ts[0]]['year'],'',T[ts[0]]['account'])
 if i in [68,79,80,76,91,118,120]:rr+=' '+r['实践对读']
 sources=list(dict.fromkeys(rr.split()+[f'T{t:03}' for t in ts]))
 title=rest[1] if len(rest)>1 else r['题名'];thesis=rest[0] if rest else r['命题']
 w=4 if i in [18,53,69,94] else 2 if i in [10,48,74,83] else int(r['篇幅'])
 A[i]=dict(old=e,prior=r['题名'],era=int(r['篇']),year=y,title=title,axis=L[l],action={'留':'保留','改':'改写','换':'换题'}[j],thesis=thesis,reason=why,visual=v,evidence=fact,refs=sources,width=w)
assert set(z for x in A.values() for z in x['refs'] if z.startswith('T'))=={f'T{n:03}' for n in range(1,181)}
assert len(set(x['thesis'] for x in A.values()))==120
seq=sorted(A.values(),key=lambda x:(x['era'],x['year'],x['old']))
book=16;page=17;groups=[]
for n in range(1,9):
 g=[x for x in seq if x['era']==n];groups.append((page,g));page+=1;book+=2
 for j,x in enumerate(g):
  x.update(id=f'V{seq.index(x)+1:03}',page=page+j//2,book=book);book+=x['width']
 page+=len(g)//2
assert book==320 and page==85
print(Counter(x['action'] for x in seq),Counter(x['axis'] for x in seq))
with open('selection.csv','w') as f:
 keys='id old era year title prior action axis thesis reason visual evidence refs width book page'.split()
 w=csv.writer(f);w.writerow('新题号 原题号 篇 年份 新题 原题 裁决 主线 命题 裁决理由 画面设计 史据 来源 成书页数 成书面序 评审页'.split())
 for x in seq:w.writerow([' '.join(x[k]) if k=='refs' else x[k] for k in keys])
out=[];toc=[];md=['# 全球开源科技简史：全书选题独立评审与思想体系优化','2027-01-01 · 评审建议稿 3.0 · [120 题新旧对照](selection.csv) · [逐题审读](topics.md) · [重点来源](references.md) · [Koha 复算](replication.py)','基线为 4145f07 的 [v2.0 方案](../plan/README.md)。独立评审指重新判断先前方案，并未委托外部专家或开展读者实测。三条主线是研究问题，判断有适用条件。']
def add(title,body,dark=False,bookmark=None):
 p=len(out)+1
 if bookmark:toc.append([1,bookmark,p])
 out.append(f'<section id="p{p}" class="{"dark" if dark else ""}"><header><span>全球开源科技简史　 /　 {title}</span><span>评审建议稿　3.0</span></header><main>{body}</main><footer>'+''.join(link('#p'+str(i),v) for i,v in [(2,'总目'),(5,'机制'),(85,'对照'),(91,'出处')])+f'<span>1949 — 2026　　 /　 {p:03}</span></footer></section>')
def b(t):return '<div class="b">'+t+'</div>'
def h(t):return '<h1>'+t+'</h1>'
def panel(t):return '<div class="panel">'+t+'</div>'
def tab(head,rows,css=''):
 return '<table class="'+css+'"><thead><tr>'+''.join('<th>'+t+'</th>' for t in head.split())+'</tr></thead><tbody>'+''.join('<tr class="'+('alt' if '换题' in row else '')+'">'+''.join('<td>'+str(t)+'</td>' for t in row)+'</tr>' for row in rows)+'</tbody></table>'
def blocks(items):return ''.join('<div class="row"><b>'+s.split('|')[0]+'</b>　'+s.split('|')[1]+'</div>' for s in items)
cover='<div class="tag" style="margin-top:68px">X-LAB　 /　 OPEN SOURCE HISTORY　　　 04</div>'+h('全球开源科技简史')+'<div style="font-size:28px">全书选题独立评审与思想体系优化</div><div style="margin:68px 0 38px;font-size:25px;color:#a7e6d6">更多的人　　更高的起点　　更多的可能</div>'
cover+=panel('前人留下的办法，能不能在另一群人手里，再长出一条新路？')
for k,v in [('保留原命题',48),('改写命题',62),('替换选题',10)]:cover+=f'<div class="row flex">{k}<span><i class="bar" style="width:{v*5}px"></i>　{v:02}</span></div>'
add('全书研究',cover+'<p style="margin-top:67px">八个时期　 /　 120 个词条　 /　 2027 年 1 月</p>',True,'封面')
rows=[]
for n,(p,g) in enumerate(groups):
 e=d['eras'][n];rows.append([str(n+1),str(e['start'])+'—'+str(e['end']),link('#p'+str(p),B[n][0]),len(g),p])
add('阅读导航',h('先看判断，再回到每一个选题')+panel('建议保留三条主线，把“谁能把工作继续交下去”作为全书反复检验的问题。')+b('03—04　审读结论与换题理由<br>05—12　三者怎样相互影响，在哪些条件下失效<br>13—16　Koha 九版复算、对照研究与机制结论')+tab('篇 时期 选题篇目 题数 页',rows)+b('85—90　按原编号 E 查新编号 V　 /　91—95　补充来源<br>96　优先审议的三项决定')+'<div class="note">点击篇名、题号和来源编号跳转。E 保留原版定位，V 按各篇入史年份重排。版本之间的对应指编辑位置，换题不表示两个事件存在历史联系。</div>',False,'阅读导航')
issues=['历史完整性|原稿把分时上机藏在目录题里。让 BASIC 独立成题，补上设备准入。以 SPICE 和 RepRap 把试错史延伸到工程现场。','思想独特性|同一份 Debian 文件原占两题，合为一题。保留许可、组织与用户三种角度，但每题只承担一个主要判断。','学理深度|把“开放带来好处”改成能被事实推翻的判断。增加受限访问研究、随机激励试验和独立成像三个比较。','全球代表性|补入日本、新西兰与瑞士、中国的主动实践。非洲案例保留本地评判与接手。早期仍偏英美，未以题数冒充世界份额。','通识可读性|让读者先看终端、磁带、手册、选票，再读分时、许可、治理。可读性来自编辑判断，未做高中生读者测试。','视觉表现力|每题指定一个可画的动作或一份可对读的材料。没有历史照片时用明确标示的复原图，不把计划图当原始史料。']
add('总体评审',h('六项判断，哪些值得动刀')+blocks(issues)+b('评审以原稿 120 题为单位。保留指沿用原命题，改写指保留问题并改变论证或措辞，换题指主对象改变。优先保留有具体行动、有独特机制、能指出证据边界的题。')+'<div class="note">本报告是对既有方案的独立重审。未组织外部专家投票，也未以词频或主观总分代替史学判断。</div>',False,'六项评审')
md+=['## 六项评审']+[s.replace('|','　') for s in issues]
dest={7:'并入 E004',18:'并入 E020',21:'作 E022 背景',44:'并入 E043',53:'并入 E059',66:'作 E091 方法',69:'并入 E049',92:'并入 E089',94:'分入 E051、117',103:'并入 E101'}
rows=[[A[i]['old'],A[i]['prior'],to,lref(A[i]['old'])+' '+A[i]['title']] for i,to in dest.items()]
add('结构调整',h('换十题，原材料仍有去处')+tab('旧号 原选题 材料去向 新选题',rows)+b('四个专题改为双页。IBM 拆分计价、Apache 基金会、Debian 职位与维护资助各自能用一组关键文件讲清。节省的八页移给 SPICE、公共数据库、RepRap 和 M87 成像，容纳工具对照、研究设计和实物过程。')+panel('保留 96 个双页与 24 个四页专题。正文 288 页，卷首 16 页、篇首 16 页、卷末 32 页，计划成书仍为 352 页。')+'<div class="note">原材料去向使用旧号，完整对照见第 85—90 页。旧年表的 180 条记录均保留索引，部分只作背景。</div>',False,'十项替换')
md+=['## 换题去向']+[f'- {A[i]["old"]} {A[i]["prior"]} {to}，原位置改为 {A[i]["id"]} {A[i]["title"]}' for i,to in dest.items()]
ka=csvread('koha-transitions.csv');kb=csvread('koha-history.csv')
def checkkoha():
 def counts(role):
  a=[r for r in ka if r['filter']=='all' and r['role']==role]
  return tuple(sum(int(r[k]) for r in a) for k in ['n','seen_next'])
 assert [counts(x) for x in ['test','patch','both']]==[(371,131),(231,96),(327,273)]
 def fmt(t):return f'{t[1]}/{t[0]}　{t[1]/t[0]:.1%}'
 rows=[['全部八组',*[fmt(counts(x)) for x in ['test','patch','both']]]]
 for j,t in enumerate(['此前见过','此前未见']):rows.append([t,*[fmt((int(x['n']),int(x['seen_next']))) for x in kb[j*3:j*3+3]]])
 md.extend(['| 观察 | 仅测试 | 仅补丁 | 两栏 |','|---|---|---|---|']+['| '+' | '.join(r)+' |' for r in rows])
 return tab('次年再见 仅测试 仅补丁 两栏均有',rows)
for row in read('essays'):
 no,title,lead,*pp,rr=row.split('|');p=int(no);assert p==len(out)+1
 md+=['## '+title,'**'+lead+'**',*pp,'参看　'+' '.join(A[int(z[1:])]['id'] if z.startswith('E') else z for z in rr.split())]
 body=h(title)+panel(lead)+b(pp[0])
 if p==14:body+=checkkoha()
 if p==13:body+=tab('九版内出现 不同署名 仅见测试栏 所占比例',[[str(x)+' 版及以上',v,w,f'<i class="bar" style="width:{w/v*225}px"></i>　{w/v:.1%}'] for x,v,w in [(int(z['min_versions']),int(z['signatures']),int(z['test_alone'])) for z in csvread('koha-repeat.csv') if z['filter']=='all']])
 body+=''.join(b(u) for u in pp[1:])
 if p==13:body+='<div class="note">按 NFC、大小写及空白规范化。保守筛选只保留含空格的署名，这会排除部分正常姓名，仅作敏感性检查。</div>'
 body+='<div class="tag">对读　'+refs(rr.split())+'</div>'
 add('开源创新怎样延续　 /　'+no,body,False,title)
chap=['# 八个时期，120 个选题','V 为新序，E 为上版比较位置。T 为年表，C 为前期实践史，R 为本次补充核读，K 为 Koha 复算。']
for k,(p,g) in enumerate(groups):
 assert len(out)==p-1
 t,intro,change,limit,prompt=B[k];era=d['eras'][k]
 chap+=['## '+t,intro,change,limit,prompt]
 counts='　　'.join(f'{l}　{sum(x["axis"]==l for x in g)}' for l in L.values())
 body=f'<div class="tag" style="margin-top:30px">{era["start"]} — {era["end"]}　　　 {len(g)} 个选题</div>'+h(t)+panel(intro)+b('<b>编排取舍　</b>'+change)+b('<b>证据边界　</b>'+limit)+b('<b>读者试题　</b>'+prompt)+'<div class="tag">'+counts+'</div>'
 for x in g:
  if x['width']==4:body+='<div class="row sm">'+link('#'+x['id'],x['id']+'　'+x['title'])+'　　 四页专题</div>'
 add('第 '+str(k+1)+' 篇　 /　'+era['title'],body,True,t)
 for j in range(0,len(g),2):
  body=''
  for x in g[j:j+2]:
   i=x['id'];o=x['old'];title=x['title'];s=x['year'];axis=x['axis'];ac=x['action'];bb=x['book'];w=x['width']
   et=x['evidence'];re=x['reason'];vis=x['visual'];th=x['thesis'];r=x['refs']
   toc.append([2,i+' '+title,x['page']])
   body+=f'<div class="entry" id="{i}"><div class="tag flex"><span>{i}　 /　{s}　 ·　{axis}</span><span>{link("#p"+str(85+(int(o[1:])-1)//20),o)}　<b>{ac}</b>　 /　成书 {bb}—{bb+w-1}</span></div><h2>{title}</h2><div class="thesis">{th}</div><div class="sm"><b>史料　</b>{et}</div><div class="sm"><b>裁决　</b>{re}</div><div class="sm"><b>画面　</b>{vis}</div><div class="refs">依据　{refs(r)}</div></div>'
   chap+=['### '+i+'　'+title,f'{s} · {axis} · {ac} · 原 {o} {x["prior"]} · 成书 {bb}—{bb+w-1}','**'+th+'**','史料　'+et,'裁决　'+re,'画面　'+vis,'　'.join(f'[{z}]({src(z)})' for z in r)]
  add('第 '+str(k+1)+' 篇　 /　'+t,body)
Path('topics.md').write_text('\n\n'.join(chap)+'\n')
for j in range(6):
 rows=[]
 for i in range(j*20+1,j*20+21):
  x=A[i];rows.append([x['old'],x['prior'],x['action'],link('#'+x['id'],x['id']),x['title'] if x['prior']!=x['title'] else '题名沿用',x['page']])
 add('新旧对照　 /　0'+str(j+1),h('从 '+rows[0][0]+' 到 '+rows[-1][0])+'<p class="note">浅色行表示替换。点击 V 号进入新题，正文中的 E 号可返回本页。</p>'+tab('旧号 原选题 裁决 新号 修订题名 页',rows,'index')+'<p class="note">换题的材料去向见第 4 页。评审页码与未来成书的面序分列，后者从卷首第 0 面起算。</p>',False,'原序对照 '+rows[0][0])
sources=['# 补充材料与使用边界','访问日期 2027-01-01。R 为本次核读。T 与 C 号沿用原研究，K 数据取自固定提交。']
for j in range(5):
 body=h('补充核读　'+f'R{5*j+1:02} — R{5*j+5:02}')+'<div class="note">核读于 2027 年 1 月 1 日。点击题名访问原件。年份按出版、公告或页面注明的版本。</div>'
 for i in range(5*j,5*j+5):
  t,s,u=R[i];code=f'R{i+1:02}'
  body+=f'<div class="card"><b>{code}　</b>'+link(u,t)+'<br>'+s+'</div>'
  sources+=['## '+code+'　['+t+']('+u+')',s]
 if j==4:body+='<div class="sm">K　'+link(U+'research/practice/koha.md','九版原始发布说明与旧统计')+'　 /　'+link(U+'research/review/koha-transitions.csv','逐年转移表')+'　 /　'+link(U+'research/review/koha-history.csv','历史分层')+'</div>'
 add('补充来源与适用范围',body,False,'补充来源 '+str(j+1))
Path('references.md').write_text('\n\n'.join(sources)+'\n')
final=['一　是否接受十处换题|建议以能不能看见一次真实的交接为准。若只能试读一组，先把 R 语言与 Koha 放在一起。外来者一位改变了组织合作的办法，另一群人年年帮助检查成果。','二　把什么当作全书的证据|建议保留三条主线，同时把独立验证、持续交付、再传给别人分开记录。全书 47 题主写人，38 题主写起点，35 题主写可能。这是编排分工，不是历史重要性的百分比。','三　怎样试读|先让没有编程经验的读者读纸带、打印机和模型蒸馏三个跨页。合上书后，请他们说出谁接了手、带走什么、还缺什么。若只能复述名字，应重写场景。']
add('评审建议',h('请先判断三件事')+blocks(final)+panel('开源让一项成果有机会成为许多人的起点。后来者能走出自己的路，还能把走过的路留给别人，创新的本领才会越传越广。')+b('本轮是选题与机制研究。拟画的场景、比较和读者测试尚待制作或执行。新增核读材料列于第 91—95 页，原年表与实践史按原证据等级使用，未逐项重新考证。')+'<div class="tag">'+link(U+'research/review/README.md','进入研究底稿与复算说明')+'　　 /　　 '+link('#p2','返回目录')+'</div>',False,'评审建议')
md+=['## 评审建议',*final,'## 复算与生成','在 research/review 目录用 Python 3.11 或更高版本，安装 WeasyPrint 70、PyMuPDF 和系统字体 Noto CJK。运行 python build.py /tmp/review.pdf。输入为上版 crosswalk.csv、仓库年表、本目录 txt 与本轮汇总 CSV。旧号按原版，V 在篇内按年份稳定排序。编辑 verdicts.txt 需同步核对文字统计。','[署名频次](koha-repeat.csv) · [年度转换](koha-transitions.csv) · [既往记录分层](koha-history.csv)\n\n复算前请备份汇总文件。运行 python replication.py /tmp/koha-cache，使用 ../practice/koha.py 记录的九份固定发布说明与文件标识。可预置 18.md 到 26.md。程序只输出汇总。all 为完整样本，multiword 限含空格署名。test、patch、both 是当版仅测试、仅补丁、双栏。history 分层只看本版之前的样本。not_observed 不能解释为首次加入。','原件入口见 [固定提交和年度名单](../practice/koha.md)。T 与 C 号沿用 [年表](../../timeline/README.md) 和 [实践史](../practice/README.md)，未逐项重核。本次新增 R 号见 [补充材料](references.md)。']
Path('README.md').write_text('\n\n'.join(md).replace('| 观察 | 仅测试 | 仅补丁 | 两栏 |\n\n|---|---|---|---|','| 观察 | 仅测试 | 仅补丁 | 两栏 |\n|---|---|---|---|').replace('|\n\n|','|\n|')+'\n')
doc=HTML(string='<html lang="zh-CN"><meta charset="utf-8"><title>全球开源科技简史：全书选题独立评审与思想体系优化</title><style>'+Path('layout.css').read_text()+'</style>'+''.join(out)+'</html>').render()
for i,p in enumerate(doc.pages,1):
 for z in p._page_box.descendants():
  if type(z).__name__=='BlockBox':
   if z.element_tag=='main' and z.position_y+z.height>992:print('overflow',i,z.position_y+z.height)
   if z.element_tag=='div' and z.element.get('class')=='entry':
    a,b=z.children[-2:]
    if a.position_y+a.height>b.position_y-4:print('tight',i,z.element.get('id'),a.position_y+a.height-b.position_y)
print(len(doc.pages));assert len(doc.pages)==96
pdf=fitz.open(stream=doc.write_pdf(),filetype='pdf');pdf.set_toc(toc);pdf.save(sys.argv[1],garbage=4,deflate=True)
