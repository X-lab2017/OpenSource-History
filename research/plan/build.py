from pathlib import Path
import json,csv,sys
from html import escape
from weasyprint import HTML
import fitz
def lines(f):return Path(f+'.txt').read_text().strip().splitlines()
d=json.loads(Path('../../timeline/timeline.json').read_text())
T={i+1:x for i,x in enumerate(d['items'])}
P=[x.split('|') for x in lines('periods')]
F={int(k):v for k,v in (x.split('|') for x in lines('features'))}
D=d['disciplines']
S='程序复用 模块化与信息隐藏 依赖网络与可追溯性 同行评审与集成成本 社会信号与测量偏差 任务效率与交付能力 软件权利与报酬 互惠许可与下游自由 定义与许可选择 公共品与替代成本 同行生产与组织边界 动机与贡献收益 权威与程序 基金会与可信承诺 分叉与退出权 黑客伦理与自由软件 知识公地与稀缺性 参与轨迹与维护劳动 用户创新与主动披露 吸收能力与企业边界 集体发明与开放硬件 公共采购与政策评估 公共基础设施与风险分担 制度建设与中国经验 文学化编程与本地化 情境学习与新人留存 开放知识与档案 开放科学与可重复性 透明度、开放性与再训练 模型发布与地方知识'.split()
questions=['换一种实现，哪些约定仍须保持？用接口和依赖图核对。','把修改变成可靠版本费了多少工夫？连同评审和返工一起计时。','下一位收到的权限到哪里为止？核对版本和触发条件。','谁出钱，谁省下重复劳动？先说明没有共享时会怎样做。','意见相左时谁能作主？查看职位、表决、申诉和退出。','谁的劳动很难留下记录？让访谈、署名与行为材料互相校正。','改进首先出现在哪里？沿需求和改动追踪从使用到回馈。','公共投入改变了哪个环节？从预算追到验收和下一轮采购。','下一批人如何学会？从学习材料追到独立操作和再教学。','谁决定什么算有效知识？检查研究材料、训练条件和当地评价权。']
root='https://github.com/X-lab2017/OpenSource-History/blob/main/'
def link(url,label):return f'<a href="{escape(url)}">{label}</a>'
def key(i):return f'E{i:03}'
def get(i):return T[i]['sources'][0]['url']
def entrylink(i):return link('#'+key(i),key(i))
def ts(t):return f'T{t:03}'
L=['更多的人','更高的起点','更多的可能']
Z=[x.split('|') for x in lines('lenses')]
assert len(Z)==120
def trio(x):
 return '　·　'.join(x['views'])
A=[];pg=16;rp=9;groups=[];seen=set()
for n,era in enumerate(d['eras']):
 g=[];groups.append((pg,rp,g));pg+=2;rp+=1
 for raw in lines('entries'):
  nums,sc,body=raw.split(' ',2);tt=list(map(int,nums.split(',')))
  if T[tt[0]]['era']!=n+1:continue
  s,_,c=sc.partition('.');s=int(s);c=int(c or 0);title,h,m=body.split('|');i=len(A)+1
  assert title.startswith('*')==(i in F);w=4 if i in F else 2
  r=dict(id=key(i),era=n+1,title=title.strip('*'),thesis=h,design=m,second=F.get(i,''),T=tt,S=s,C=c,book=pg,width=w,review=rp+len(g)//2)
  code,mark,*views=Z[i-1]
  assert code==key(i) and len(views)==3
  r.update(axis='人起可'.index(mark),views=views)
  A.append(r);g.append(r);pg+=w;seen.update(tt)
 assert len(g)%2==0;rp+=len(g)//2
assert pg==320 and len(A)==len(set(x['thesis'] for x in A))==120 and seen==set(T) and len(F)==24
assert {x['S'] for x in A}==set(range(1,31)) and {x['C'] for x in A}==set(range(33))
with open('crosswalk.csv','w') as f:
 wr=csv.writer(f);wr.writerow(['词条','篇','题名','成书起页','篇幅','评审页','学科','专题','实践对读','年表','样目','主线',*L,'命题','展开','第二跨页'])
 for x in A:
  wr.writerow([x['id'],x['era'],x['title'],x['book'],x['width'],x['review'],D[(x['S']-1)//3],'S%02d'%x['S'],'C%02d'%x['C'] if x['C'] else '', ' '.join(map(ts,x['T'])),' '.join(str(T[t]['anchor']) for t in x['T'] if T[t].get('anchor')),L[x['axis']],*x['views'],x['thesis'],x['design'],x['second']])
out=[]
def page(title,body,ident='',dark=False):
 i=len(out)+1
 out.append(f'<section class="{"dark" if dark else ""}" id="{ident or "p"+str(i)}"><header><span>全球开源科技简史　 /　{title}</span><span>1949 — 2026</span></header><main>{body}</main><footer>{link("#toc","总目")}　{link("#p7","学科")}　{link("#p83","三线")}　{link("#p81","路径")}<span>研究评审稿　 /　 {i:03}</span></footer></section>')
colors=['#66ded2','#ffcf9c','#b4bdfd']
def bands(g):
 return ''.join(f'<i class="line" style="margin:0;background:{c};width:{sum(x["axis"]==k for x in g)*15}px"></i>' for k,c in enumerate(colors))
assert [sum(x['axis']==i for x in A) for i in range(3)]==[47,40,33]
bars=''.join(f'<div class="row flex"><span class="num">0{i+1}　{e["start"]} — {e["end"]}</span><span>{bands(groups[i][2])}　 {len(groups[i][2]):02}</span></div>' for i,e in enumerate(d['eras']))
page('全书规划','<div style="margin-top:32px" class="tag">X-LAB　 /　 OPEN SOURCE HISTORY　　 03</div><h1 style="font-size:56px;margin:15px 0">全球开源科技简史</h1><div style="font-size:28px">学科体系、核心命题与全书选题规划</div><div style="font-size:24px;color:#ffcf9c;margin:22px 0 10px">更多的人　 ·　 更高的起点　 ·　 更多的可能</div><div style="margin:21px 0 6px" class="tag"><span style="color:#66ded2">● 人　47</span>　　 <span style="color:#ffcf9c">● 起点　40</span>　　 <span style="color:#b4bdfd">● 可能　33</span>　　　　　 共 120 题</div>'+bars+'<p style="margin-top:45px">X-lab　 ·　 OpenSource-History　　 /　　 2027.01　　v2.0</p>',dark=True)
body='<h1>从哪里开始读</h1><p>第 3—6 页读三条主线与反例，第 7—8 页查十个学科。<br>下表右侧为本评审稿页码。点击篇名进入选题。</p>'
md=['# 全球开源科技简史：学科体系、核心命题与全书选题规划','2027-01-01 · 研究评审稿 2.0 · [全书对照表](crosswalk.csv) · [原件核读](checks.txt)','按篇查阅，E 是选题，T 是年表，S 是思想专题，C 是实践对读。命题是编者提出的解释，展开方案中含待查工作。']
md+=['**更多的人、更高的起点、更多的可能**','每题选一个主角度，三栏同时追问谁参与、凭什么起步、有什么选择。各栏是观察线索，含潜在机会与受限处境。']
for n,(b,r,g) in enumerate(groups):
 t=P[n][0];body+=f'<div class="row"><div class="flex"><strong>{link("#part"+str(n+1),"0"+str(n+1)+"　"+t)}</strong><b>{r:02} — {r+len(g)//2:02}</b></div><div class="note">{g[0]["id"]} — {g[-1]["id"]}　　 {len(g)} 题　 /　四页专题 {sum(x["width"]==4 for x in g)} 个　　 成书 {b} — {g[-1]["book"]+g[-1]["width"]-1} 页</div></div>'
 md.append(f'- [第 {n+1} 篇　{t}]({n+1:02}.md)')
page('阅读导航',body+'<p class="sm">77—80　重点原件核读　　 81　跨篇阅读　　 82　体例　　<a href="#p83">83—90　三线对照</a></p>','toc')
for j,a in enumerate(lines('argument')):
 t,*ps=a.split('|');md+=['## '+t,*ps];body='<h1>'+(t.replace('每一次创新，','每一次创新，<br>') if j==0 else t)+'</h1>'+''.join(f'<div class="big {"panel" if k==(3 if j==1 else 2) else ""}">{p}</div>' for k,p in enumerate(ps))
 if j==0:
  body+='<div class="row"><b>从三件小事读起</b>　'+link('#E001','留下一段程序')+'　 /　'+link('#E062','补画一条街道')+'　 /　'+link('#E100','评判一句译文')+'</div>'
 if j==1:
  body+='<div class="note">沿一条线读八个时期。每篇各选一题，点击编号跳转。</div>'
  for k,z in enumerate([[2,9,19,36,54,67,100,105],[1,17,30,38,48,68,85,112],[6,12,29,35,61,64,97,113]]):
   assert all(A[v-1]["axis"]==k for v in z)
   body+='<div class="sm"><b>'+L[k]+'　</b>'+'　'.join(entrylink(i) for i in z)+'</div>'
 if j==3:body+=link(root+'research/practice/koha.md','↗ 九版统计和署名匹配方法')
 page('核心命题　0'+str(j+1),body)
md+=['## 学科体系']
for j in (0,5):
 body='<h1>十个学科怎样分工　'+('上' if j==0 else '下')+'</h1><p class="note">每题设一个主视角。点专题号进入思想史，点 E 号看选题示例。</p>'
 for k in range(j,j+5):
  xx=[x for x in A if (x['S']-1)//3==k];tags='　'.join(link(root+f'research/ideas/studies.md#s{z+1:02}',f'S{z+1:02} '+S[z]) for z in range(k*3,k*3+3))
  body+=f'<div class="row"><div class="flex"><strong>{k+1:02}　{D[k]}</strong><span class="sm">{len(xx)} 题　 /　{entrylink(A.index(xx[0])+1)}　{entrylink(A.index(xx[-1])+1)}</span></div><div>{questions[k]}</div><div class="sm">{tags}</div></div>'
  md.append(f'**{D[k]}**　{questions[k]}　'+'、'.join(S[k*3:k*3+3]))
 page('学科体系',body)
def refs(x):
 s=x['S'];c=x['C']
 return [(ts(t),root+f'timeline/chapters/{x["era"]:02}.md#t{t:03}') for t in x['T']]+[(f'S{s:02}',root+f'research/ideas/studies.md#s{s:02}')]+([(f'C{c:02}',root+f'research/practice/cases.md#c{c:02}')] if c else [])
for n,(b,r,g) in enumerate(groups):
 e=d['eras'][n];t,*ps=P[n];m=['# '+t,*['**'+L[k]+'**　'+z for k,z in enumerate(ps)]];assert len(out)+1==r
 body=f'<div style="margin-top:58px" class="tag">第 {n+1} 篇　　　 {e["start"]} — {e["end"]}　　　 /　　　 {len(g)} 题</div><h1 style="font-size:38px">{t}</h1>'+''.join(f'<div class="intro"><b>{L[k]}　</b>{p}</div>' for k,p in enumerate(ps))+'<div class="tag">四页专题　 /　点击进入</div>'
 for x in g:
  if x['width']==4:body+='<div class="row">'+link('#'+x['id'],x['id']+'　'+x['title'])+'</div>'
 page(e['title'],body,'part'+str(n+1),True)
 for j in range(0,len(g),2):
  body=''
  for x in g[j:j+2]:
   a=x['id'];t=x['T'][0];v=T[t];y=x['width'];bb=x['book'];q=x['second'];links=refs(x)
   m+=['## '+a+'　'+x['title'],f'成书 {bb}—{bb+y-1} 页　·　{S[x["S"]-1]}　·　'+' / '.join(f'[{h}]({u})' for h,u in links),f'**{L[x["axis"]]}**　{x["thesis"]}',f'三线对读　{trio(x)}',f'**史料起点**　{v["year"]}　{v["account"]}',f'**展开**　{x["design"]}'+('　**第二跨页**　'+q if q else '')]
   body+=f'''<div class="entry" id="{a}"><div class="flex tag"><span>{a}　 /　 {v["year"]}　 ·　 {S[x["S"]-1]}</span><span>{link("#p"+str(83+n),L[x["axis"]])}　 /　{'四页专题' if y==4 else '双页'}　 {bb} — {bb+y-1}</span></div>
<h2>{x["title"]}</h2><div class="thesis">{x["thesis"]}</div><div class="sm"><b>史料起点　</b>{v["account"]}</div><div class="sm"><b>拟写与查证　</b>{x["design"]}</div>'''+(f'<div class="sm"><b>第二跨页　</b>{q}</div>' if q else '')+'<div class="refs">回查　'+''.join(link(u,h) for h,u in links)+link(get(t),'首条出处 ↗')+'</div></div>'
  page('第 '+str(n+1)+' 篇　'+e['title'],body)
 Path(f'{n+1:02}.md').write_text('\n\n'.join(m))
checks=sorted([s.split('|') for s in lines('checks')],key=lambda q:int(q[0]))
for j in range(0,24,6):
 body='<h1>原件能支持哪一步　'+str(j//6+1)+'</h1><div class="note">首列为联合年表号和事件年，标题链接到原件或存档。前版核读于 2027 年 1 月 1 日。</div>'
 for k,title,desc,*u in checks[j:j+6]:
  t=int(k);body+=f'<div class="card"><b>{ts(t)}　{T[t]["year"]}</b>　 {link(u[0] if u else get(t),title)}<br>{desc}</div>'
 page('重点核读',body)
routes=[('一段知识怎样离开原作者','1 2 12 18 73 112','让人照着做、懂得为何这样做、可以检查哪一步做错了，三种目标需要不同的材料。'),('谁有权改变共同版本','38 47 64 74 85 96','依次找出掌握合入、授权、发布、设施与席位的人。试着让原发起者离场一次。'),('谁在承担共享的代价','10 15 49 83 111 117','把第一次开发、后续支持、避免重建的估值和在岗投入放回各自的账本。'),('地方使用者何时成为作者','35 50 58 68 100 120','从修改界面到参与设定评价标准，逐次追问当地人有没有提出下一道题的权力。'),('中国如何参与共同创新','50 67 82 95 96 97 104 118','沿中文支持、字体、发行、许可、治理、评价与模型再开发，分辨不同组织留下的公共能力。'),('检验个人效率如何走向集体能力','54 57 77 91 114 119','把代码之外的测试、审阅和协商列回统计，再看智能体完成一道题能说明什么。')]
body='<h1>六条跨篇阅读路径</h1>';md+=['## 跨篇阅读']
for t,l,p in routes:
 body+='<div class="row"><strong>'+t+'</strong><div class="sm">'+'　'.join(entrylink(int(a)) for a in l.split())+'</div><div class="sm">'+p+'</div></div>'
 md.append(t+'　'+l+'　'+p)
page('专题索引',body)
p=['计划书面向通识读者。卷首 16 页用于导读、时间轴和概念辨析，八篇各设一个开篇跨页。96 个双页加 24 个四页专题共 288 页，卷末 32 页用于文献、人物、术语与索引。合计 352 页。页码为排版面序，卷首第一面记 0，偶数面在左。','八期沿用联合年表。把同一行动的多个日期并读，把同一原件中的不同制度问题拆读。T054 同时支撑收录准则与公开承诺。以首条记录定年代，其余为延伸或比较，完整对照见仓库。','T 指年表记录，S 指思想史专题，C 指实践史案例。点击编号可回查。右上主线链接至卷末对照表。史料起点摘自联合年表，年份为事件或文献所在年。加粗命题为编者的历史解释或对原著论点的提炼，拟写方案含尚待核查的对照、假想情境与后续调查。','沿用前版 24 份材料的核读记录，深度从摘要到原文不等。其余沿用前期出处等级，尤其 T053、064、073、074、080、089、107、171、178 的原年表含检索摘录。定稿前须核原件、图片权利和具体版本。政策意向、机构自述和会议规模均不作成效证据。']
page('编写说明','<h1>怎样使用这份规划</h1>'+''.join('<p class="big">'+v+'</p>' for v in p)+link(root+'research/plan/README.md','↗ GitHub　 /　 选题底稿与复核入口'))
md+=['## 三线对读索引','[按时期查阅全部 120 题](lenses.md)']
lookup=['# 三条主线对照表','列出每题观察的对象、条件与选择。加粗项为主线。未实现的机会和困难也列在表中，详见各题命题与证据。']
for n,(b,r,g) in enumerate(groups):
 e=d['eras'][n]
 title=f'0{n+1}　{P[n][0]}'
 counts=[sum(x['axis']==k for x in g) for k in range(3)]
 body='<h1 style="font-size:29px;margin:18px 0">'+title+'</h1><p class="sm">从左往右读一题，沿同一列读一段历史。加粗处为本题主线。点击题号回到原页。</p>'
 body+='<table><thead><tr><th>词条</th>'+''.join(f'<th>{z}　{counts[k]}</th>' for k,z in enumerate(L))+'</tr></thead><tbody>'
 lookup+=['## '+title,'| 题号 | 题名 | 更多的人 | 更高的起点 | 更多的可能 |','|---|---|---|---|---|']
 for x in g:
  a=x['id'];vv=x['views'];h=x['axis']
  body+='<tr><td>'+link('#'+a,a)+'</td>'+''.join('<td class="'+('primary' if h==k else '')+'">'+v+'</td>' for k,v in enumerate(vv))+'</tr>'
  lookup.append('| '+' | '.join([a,x['title']]+['**'+v+'**' if k==h else v for k,v in enumerate(vv)])+' |')
 body+='</tbody></table><p class="note">列头数字为本篇主线题数。表中列出值得追查的机会与限制，具体成效请回到史料判断。</p>'
 if len(g)<=14:
  body+='<div class="panel sm"><b>本篇对读</b>　'+lines('pairs')[n]+'</div>'
 page('三线对照　 /　'+str(e['start'])+' — '+str(e['end']),body)
Path('lenses.md').write_text('\n'.join(lookup))
md+=['## 编排与证据边界',*p,'## 构建','在本目录安装 Python 依赖 weasyprint 70、pymupdf，系统提供 Noto CJK 字体。运行 python build.py /tmp/review.pdf。依赖仓库内 timeline/timeline.json。entries.txt 各行依次为 T 编号、S.C、题名（星号代表专题）、命题、拟写。features.txt 为专题第二跨页。lenses.txt 保存主线及三项观察，pairs.txt 为前四篇对读提示。']
Path('README.md').write_text('\n\n'.join(md))
html=HTML(string='<html lang="zh-CN"><meta charset="utf-8"><title>全球开源科技简史 · 学科体系、核心命题与全书选题规划</title><style>'+Path('style.css').read_text()+'</style>'+''.join(out)+'</html>')
rendered=html.render()
for i,p in enumerate(rendered.pages):
 for b in p._page_box.descendants():
  if b.element_tag in ['main','div'] and type(b).__name__=='BlockBox':
   if b.element_tag=='main' and b.height+b.position_y>990:print(i+1,'overflow',b.height+b.position_y)
   if b.element.get('class')=='entry':
    last=b.children[-2];ref=b.children[-1]
    if last.position_y+last.height>ref.position_y-4:print(i+1,'tight',last.position_y+last.height-ref.position_y)
pdf=rendered.write_pdf()
assert len(rendered.pages)==90
doc=fitz.open(stream=pdf,filetype='pdf');assert len(doc)==90
doc.set_toc([[1,'目录',2],[1,'全书命题',3],[1,'学科体系',7]]+sum(([[1,P[i][0],r]]+[[2,x['id']+' '+x['title'],x['review']] for x in g] for i,(b,r,g) in enumerate(groups)),[])+[[1,'原件核读',77],[1,'跨篇阅读',81],[1,'编写说明',82],[1,'三条主线对照',83]]+[[2,P[k][0],83+k] for k in range(8)])
doc.save(sys.argv[1],garbage=4,deflate=True)
print(len(doc),sum(len(p.get_links()) for p in doc))
